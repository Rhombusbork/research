#!/usr/bin/env python3
"""A블록이 쓸 공개 입력을 미리 받아 둔다 — **분석은 하지 않는다.**

훈련 블록(A1~A4)의 판단은 사용자가 한다. 이 스크립트는 내려받는 데 오래 걸리는 것만 미리 받아
`work/data/` 에 둔다: MaveDB 점수표와, 그 유전자들의 AlphaMissense 점수.

  1) MaveDB: 유전자별 score set 목록과 각 score set의 점수 CSV
  2) AlphaMissense: 1.1 GB 전체 파일을 **흘려보내며** 대상 UniProt만 걸러 유전자별 TSV로 쓴다
     (전체 파일은 저장하지 않는다 — Actions 디스크와 git 양쪽을 아끼기 위해)

재개 안전: 이미 있는 출력 파일은 건너뛴다. AlphaMissense는 유전자별 파일이 모두 있으면 받지 않는다.

사용:
  python scripts/prefetch_inputs.py --outdir studies/05_pgx_function_translation/work/data
"""
import argparse, csv, gzip, io, json, os, sys, time, urllib.error, urllib.request

MAVEDB = "https://api.mavedb.org/api/v1"
AM_URL = "https://storage.googleapis.com/dm_alphamissense/AlphaMissense_aa_substitutions.tsv.gz"
# 방향 A가 다루는 유전자 (PROGRAM_pgx_capability.md 표) → UniProt 정준 accession
GENES = {"G6PD": "P11413", "CYP2C9": "P11712", "NUDT15": "Q9NV35",
         "CYP2C19": "P33261", "TPMT": "P51580"}
UA = {"User-Agent": "research-script"}


def log(*a):
    print(time.strftime("%H:%M:%S"), *a, file=sys.stderr, flush=True)


def post(path, payload, tries=4):
    body = json.dumps(payload).encode()
    for i in range(tries):
        try:
            req = urllib.request.Request(MAVEDB + path, data=body,
                                         headers={"Content-Type": "application/json", **UA})
            with urllib.request.urlopen(req, timeout=120) as r:
                return json.loads(r.read())
        except (urllib.error.URLError, urllib.error.HTTPError, TimeoutError) as e:
            if getattr(e, "code", None) in (400, 404):
                return None
            time.sleep(5 * (i + 1))
    return None


def get(url, tries=4):
    for i in range(tries):
        try:
            with urllib.request.urlopen(urllib.request.Request(url, headers=UA), timeout=300) as r:
                return r.read()
        except (urllib.error.URLError, urllib.error.HTTPError, TimeoutError) as e:
            if getattr(e, "code", None) in (400, 404):
                return None
            time.sleep(5 * (i + 1))
    return None


def mavedb(outdir):
    """유전자별 score set 목록 + 점수 CSV. 받은 것의 urn·제목·행 수를 색인에 적는다."""
    index = []
    for gene in GENES:
        res = post("/score-sets/search", {"text": gene}) or {}
        hits = res.get("scoreSets", res if isinstance(res, list) else [])
        log(f"MaveDB {gene}: score set {len(hits)}개")
        for ss in hits:
            urn = ss.get("urn")
            if not urn:
                continue
            # 그 유전자의 표적인 것만 (검색은 본문도 훑어 남의 것까지 준다)
            targets = [t.get("name", "") for t in (ss.get("targetGenes") or [])]
            if gene not in " ".join(targets).upper().split() and not any(gene in (t or "").upper() for t in targets):
                continue
            dest = os.path.join(outdir, "mavedb", f"{urn.replace(':', '_')}.csv")
            os.makedirs(os.path.dirname(dest), exist_ok=True)
            if not (os.path.exists(dest) and os.path.getsize(dest)):
                b = get(f"{MAVEDB}/score-sets/{urn}/scores")
                if b is None:
                    log(f"  {urn}: 점수 받기 실패")
                    continue
                open(dest, "wb").write(b)
            n = sum(1 for _ in open(dest, encoding="utf-8", errors="replace")) - 1
            index.append({"gene": gene, "urn": urn, "title": ss.get("title", ""),
                          "targets": ";".join(targets), "n_rows": n,
                          "doi": ";".join(d.get("identifier", "") for d in (ss.get("doiIdentifiers") or [])),
                          "file": os.path.relpath(dest, outdir)})
            log(f"  {urn}: {n}행 ({ss.get('title','')[:50]})")
    with open(os.path.join(outdir, "mavedb_index.tsv"), "w", newline="") as f:
        w = csv.DictWriter(f, ["gene", "urn", "title", "targets", "n_rows", "doi", "file"], delimiter="\t")
        w.writeheader(); w.writerows(index)
    return index


def alphamissense(outdir):
    """1.1 GB 파일을 흘려보내며 대상 UniProt 행만 유전자별 TSV로 쓴다."""
    dest = {g: os.path.join(outdir, "alphamissense", f"{g}_{acc}.tsv") for g, acc in GENES.items()}
    os.makedirs(os.path.join(outdir, "alphamissense"), exist_ok=True)
    if all(os.path.exists(p) and os.path.getsize(p) for p in dest.values()):
        log("AlphaMissense: 유전자 파일이 모두 있다 — 받지 않는다")
        return
    want = {acc: g for g, acc in GENES.items()}
    fh = {g: open(p, "w", encoding="utf-8") for g, p in dest.items()}
    for g in fh:
        fh[g].write("uniprot_id\tprotein_variant\tam_pathogenicity\tam_class\n")
    n_hit = {g: 0 for g in GENES}
    log("AlphaMissense: 내려받으며 거른다 (1.1 GB, 저장하지 않는다)")
    req = urllib.request.Request(AM_URL, headers=UA)
    with urllib.request.urlopen(req, timeout=600) as r:
        with gzip.open(r, "rt") as gz:
            for i, line in enumerate(gz):
                if line.startswith("#") or line.startswith("uniprot_id"):
                    continue
                acc = line.split("\t", 1)[0]
                g = want.get(acc)
                if g:
                    fh[g].write(line)
                    n_hit[g] += 1
                if i % 20_000_000 == 0 and i:
                    log(f"  {i/1e6:.0f}M행 · 적중 {sum(n_hit.values())}")
    for f in fh.values():
        f.close()
    log("AlphaMissense 적중: " + ", ".join(f"{g} {n}" for g, n in n_hit.items()))
    return n_hit


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--outdir", required=True)
    ap.add_argument("--skip-alphamissense", action="store_true")
    a = ap.parse_args()
    os.makedirs(a.outdir, exist_ok=True)
    idx = mavedb(a.outdir)
    am = None if a.skip_alphamissense else alphamissense(a.outdir)
    json.dump({"fetched": time.strftime("%F %T%z"), "mavedb_api": MAVEDB,
               "alphamissense_url": AM_URL, "genes": GENES,
               "n_score_sets": len(idx), "alphamissense_hits": am},
              open(os.path.join(a.outdir, "prefetch_source.json"), "w"), ensure_ascii=False, indent=1)
    return 0


if __name__ == "__main__":
    sys.exit(main())
