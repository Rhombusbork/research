#!/usr/bin/env python3
"""S9-a: gnomAD v4 exomes의 미스센스를 IEI 분석 잔기(R ∩ RSA)에 붙인다.

규칙은 results/2026-12-14_s9-gnomad/RULES.md 에 받기 전에 고정했다.
재개 안전: 끝난 유전자는 gnomad_variants.tsv 에 있는 것으로 보고 건너뛴다. 체크포인트마다 커밋·푸시한다
(--push). 마감(--deadline-min)에 닿으면 미완료로 끝내고 종료 코드 3을 준다 — 워크플로가 자기를 다시 부른다.

사용:
  python scripts/s9_gnomad_fetch.py --s5 results/2026-12-13_s5-primary \
      --s1 results/2026-12-13_s1-clinvar-panel --outdir results/2026-12-14_s9-gnomad
"""
import argparse, json, os, re, subprocess, sys, time, urllib.error, urllib.request

import pandas as pd

API = "https://gnomad.broadinstitute.org/api"
AA3 = {"Ala": "A", "Arg": "R", "Asn": "N", "Asp": "D", "Cys": "C", "Gln": "Q", "Glu": "E", "Gly": "G",
       "His": "H", "Ile": "I", "Leu": "L", "Lys": "K", "Met": "M", "Phe": "F", "Pro": "P", "Ser": "S",
       "Thr": "T", "Trp": "W", "Tyr": "Y", "Val": "V"}
HGVSP = re.compile(r"^p\.([A-Z][a-z]{2})(\d+)([A-Z][a-z]{2})$")
QUERY = """query Gene($symbol: String!) {
  gene(gene_symbol: $symbol, reference_genome: GRCh38) {
    gene_id
    variants(dataset: gnomad_r4) {
      hgvsp
      consequence
      transcript_id
      exome { ac an filters }
    }
  }
}"""
CKPT_SEC = int(os.environ.get("CHECKPOINT_SEC", "300"))


def log(*a):
    print(time.strftime("%H:%M:%S"), *a, file=sys.stderr, flush=True)


def gql(symbol, tries=5):
    body = json.dumps({"query": QUERY, "variables": {"symbol": symbol}}).encode()
    for i in range(tries):
        req = urllib.request.Request(API, data=body,
                                     headers={"Content-Type": "application/json",
                                              "User-Agent": "research-script"})
        try:
            with urllib.request.urlopen(req, timeout=120) as r:
                d = json.loads(r.read())
            if d.get("errors") and not (d.get("data") or {}).get("gene"):
                return None, "; ".join(e.get("message", "")[:80] for e in d["errors"])
            return (d.get("data") or {}).get("gene"), ""
        except (urllib.error.URLError, urllib.error.HTTPError, TimeoutError, json.JSONDecodeError) as e:
            code = getattr(e, "code", None)
            if code in (400, 404):
                return None, f"HTTP {code}"
            time.sleep(min(60, 5 * (i + 1) ** 2))
    return None, "재시도 소진"


def fasta(path):
    seqs, acc, buf = {}, None, []
    for line in open(path):
        if line.startswith(">"):
            if acc:
                seqs[acc] = "".join(buf)
            acc, buf = line.split("|")[1] if "|" in line else line[1:].strip(), []
        else:
            buf.append(line.strip())
    if acc:
        seqs[acc] = "".join(buf)
    return seqs


def git_push(paths, msg):
    subprocess.run(["git", "add", "--"] + paths, check=False)
    if subprocess.run(["git", "diff", "--cached", "--quiet", "--"] + paths).returncode == 0:
        return
    subprocess.run(["git", "commit", "-q", "-m", msg, "--"] + paths, check=False)
    br = subprocess.run(["git", "rev-parse", "--abbrev-ref", "HEAD"],
                        capture_output=True, text=True).stdout.strip()
    for i in range(3):
        if (subprocess.run(["git", "pull", "-q", "--rebase", "origin", br]).returncode == 0
                and subprocess.run(["git", "push", "-q", "origin", f"HEAD:{br}"]).returncode == 0):
            return
        time.sleep(5 * (i + 1))
    log("push 실패")


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--s5", required=True)
    ap.add_argument("--s1", required=True)
    ap.add_argument("--outdir", required=True)
    ap.add_argument("--push", action="store_true")
    ap.add_argument("--deadline-min", type=float, default=float(os.environ.get("DEADLINE_MIN", "320")))
    a = ap.parse_args()
    t0 = time.time()
    deadline = t0 + a.deadline_min * 60
    out = a.outdir
    os.makedirs(out, exist_ok=True)
    vpath = os.path.join(out, "gnomad_variants.tsv")
    spath = os.path.join(out, "gnomad_source.json")
    rel = [p for p in (vpath, spath, os.path.join(out, "gnomad_gene_summary.tsv")) if True]

    res = pd.read_csv(os.path.join(a.s5, "analysis_residues.tsv"), sep="\t")
    genes = sorted(res.gene.astype(str).unique())
    seqs = fasta(os.path.join(a.s1, "uniprot_canonical.fasta"))
    acc_of = dict(zip(res.gene.astype(str), res.uniprot.astype(str)))

    done = set()
    if os.path.exists(vpath):
        done = set(pd.read_csv(vpath, sep="\t", usecols=["gene"]).gene.astype(str).unique())
    state = json.load(open(spath)) if os.path.exists(spath) else {
        "api": API, "dataset": "gnomad_r4", "started": time.strftime("%F %T%z"), "genes": {}}
    done |= {g for g, v in state["genes"].items() if v.get("n_kept") == 0 and "error" not in v}
    log(f"유전자 {len(genes)}개 중 {len(done)}개는 이미 끝남")

    cols = ["gene", "uniprot", "transcript_id", "pos", "ref_aa", "alt_aa", "ac", "an", "af"]
    if not os.path.exists(vpath):
        pd.DataFrame(columns=cols).to_csv(vpath, sep="\t", index=False)
    last_ckpt = time.time()

    for i, g in enumerate(genes):
        if g in done:
            continue
        if time.time() > deadline:
            log("마감 도달 — 미완료로 끝낸다")
            json.dump(state, open(spath, "w"), ensure_ascii=False, indent=1)
            if a.push:
                git_push([p for p in rel if os.path.exists(p)], f"ckpt(iei/s9): gnomAD {len(done)}/{len(genes)} [unfinished]")
            return 3
        time.sleep(2)                      # gnomAD API 예의상 간격
        node, err = gql(g)
        if node is None:
            state["genes"][g] = {"error": err}
            log(f"[{i+1}/{len(genes)}] {g}: {err}")
            continue
        acc = acc_of.get(g, "")
        seq = seqs.get(acc, "")
        raw = []
        for v in node.get("variants") or []:
            if v.get("consequence") != "missense_variant":
                continue
            ex = v.get("exome") or {}
            if not ex or ex.get("filters"):            # RULES §2-2 PASS 만
                continue
            m = HGVSP.match((v.get("hgvsp") or "").strip())
            an = ex.get("an") or 0
            if not m or not an:
                continue
            ref, pos, alt = AA3.get(m.group(1)), int(m.group(2)), AA3.get(m.group(3))
            if not ref or not alt:
                continue
            raw.append({"transcript_id": v.get("transcript_id") or "", "pos": pos, "ref_aa": ref,
                        "alt_aa": alt, "ac": int(ex.get("ac") or 0), "an": int(an)})
        kept, dropped = [], 0
        if raw and seq:
            df = pd.DataFrame(raw)
            # RULES §2-4: 전사체별 오프셋 — 참조 일치 수를 최대화하는 정수 이동, 동점이면 0에 가까운 쪽
            for tx, d in df.groupby("transcript_id"):
                best, best_n = 0, -1
                for off in range(-30, 31):
                    n = sum(1 for p, r in zip(d.pos, d.ref_aa)
                            if 1 <= p + off <= len(seq) and seq[p + off - 1] == r)
                    if n > best_n or (n == best_n and abs(off) < abs(best)):
                        best, best_n = off, n
                d = d.assign(pos=d.pos + best)
                ok = [1 <= p <= len(seq) and seq[p - 1] == r for p, r in zip(d.pos, d.ref_aa)]
                dropped += int(len(d) - sum(ok))
                kept.append(d[pd.Series(ok, index=d.index)].assign(offset=best))
        if kept:
            k = pd.concat(kept, ignore_index=True)
            k["gene"], k["uniprot"] = g, acc
            k["af"] = k.ac / k.an
            k[cols].to_csv(vpath, sep="\t", index=False, header=False, mode="a")
            n_kept = len(k)
        else:
            n_kept = 0
        state["genes"][g] = {"gene_id": node.get("gene_id"), "n_raw": len(raw),
                             "n_kept": n_kept, "n_dropped": dropped, "uniprot": acc,
                             "seq_len": len(seq)}
        done.add(g)
        log(f"[{i+1}/{len(genes)}] {g}: 미스센스 {len(raw)} → 매핑 {n_kept} (버림 {dropped})")
        if time.time() - last_ckpt >= CKPT_SEC:
            json.dump(state, open(spath, "w"), ensure_ascii=False, indent=1)
            if a.push:
                git_push([p for p in rel if os.path.exists(p)],
                         f"ckpt(iei/s9): gnomAD {len(done)}/{len(genes)}")
            last_ckpt = time.time()

    # 유전자 요약
    gs = pd.DataFrame([dict(gene=g, **v) for g, v in sorted(state["genes"].items())])
    gs.to_csv(os.path.join(out, "gnomad_gene_summary.tsv"), sep="\t", index=False)
    n_raw, n_kept, n_drop = (int(gs.get(c, pd.Series(dtype=float)).fillna(0).sum())
                             for c in ("n_raw", "n_kept", "n_dropped"))
    state["totals"] = {"genes": len(genes), "n_raw": n_raw, "n_kept": n_kept, "n_dropped": n_drop,
                       "finished": time.strftime("%F %T%z")}
    json.dump(state, open(spath, "w"), ensure_ascii=False, indent=1)
    log(f"끝: 유전자 {len(genes)} · 미스센스 {n_raw} → 매핑 {n_kept} · 버림 {n_drop}")
    if n_raw and n_drop > 0.2 * n_kept:
        log("경고: 버린 변이가 매핑된 것의 20%를 넘는다 (RULES §5) — 결론을 쓰기 전에 매핑을 고쳐야 한다")
    if a.push:
        git_push([p for p in rel if os.path.exists(p)], f"iei S9: gnomAD missense mapped for {len(genes)} genes")
    return 0


if __name__ == "__main__":
    sys.exit(main())
