#!/usr/bin/env python3
"""IUIS 유전자 기호 → HGNC 현행 기호·UniProt을 확정하고, 기존 UniProt 캐시를 점검한다. 표준 라이브러리만.

배경 (2026-12-12 검토에서 발견)
- fetch_structures.py는 UniProt 검색 `gene_exact:<기호>`의 첫 결과를 썼다. 이 방식은 엉뚱한
  항목을 돌려주는 경우가 있다(WAS → A0A0C5B5G6 MT-RNR1/MOTS-c, TAZ → Q9GZV5 WWTR1).
- IUIS 표는 옛 기호를 쓰기도 한다(ADAR1, TMEM173, TAZ …). ClinVar를 옛 기호로 조회하면 0건이 나온다.

방법
- HGNC REST: fetch/symbol → 없으면 fetch/prev_symbol → 없으면 fetch/alias_symbol.
  결과가 정확히 1개일 때만 채택한다. 여러 개면 'ambiguous'로 남긴다.
- HGNC의 uniprot_ids가 1개면 그것을 정답 accession으로 쓴다. 기존 캐시와 비교한다.

산출
  <outdir>/gene_mapping.tsv         IUIS 기호, 해결 경로, HGNC 기호, locus_group, UniProt(HGNC), 캐시값, 판정
  <outdir>/uniprot_cache_before.json 수정 전 캐시 사본
  --apply 이면 data/uniprot_cache.json을 HGNC 기준으로 고친다(키는 IUIS 기호 유지).

사용:
    python3 audit_gene_mapping.py --outdir results/<날짜>_gene-mapping-audit [--apply]
"""
import argparse
import csv
import json
import os
import shutil
import time
import urllib.parse
import urllib.request

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
GENES_CSV = os.path.join(ROOT, "data", "iuis_2024_genes.csv")
CACHE = os.path.join(ROOT, "data", "uniprot_cache.json")
UA = "iei-structure-study/0.1 (academic research)"


def hgnc(kind, sym):
    u = f"https://rest.genenames.org/fetch/{kind}/{urllib.parse.quote(sym)}"
    for a in range(5):
        try:
            req = urllib.request.Request(u, headers={"User-Agent": UA, "Accept": "application/json"})
            with urllib.request.urlopen(req, timeout=60) as r:
                return json.loads(r.read())["response"]["docs"]
        except Exception:
            time.sleep(2 * 2 ** a)
    raise RuntimeError(u)


def resolve(sym):
    for kind in ("symbol", "prev_symbol", "alias_symbol"):
        docs = hgnc(kind, sym)
        time.sleep(0.12)                      # HGNC 권장: 초당 10회 이하
        if len(docs) == 1:
            return kind, docs[0]
        if len(docs) > 1:
            return f"{kind}_ambiguous", {"symbol": "|".join(d["symbol"] for d in docs)}
    return "not_found", {}


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--outdir", required=True)
    ap.add_argument("--apply", action="store_true")
    a = ap.parse_args()
    os.makedirs(a.outdir, exist_ok=True)
    genes = sorted({r["gene"] for r in csv.DictReader(open(GENES_CSV, encoding="utf-8"))
                    if r["is_gene"] == "1"})
    cache = json.load(open(CACHE, encoding="utf-8"))
    before = os.path.join(a.outdir, "uniprot_cache_before.json")
    if not os.path.exists(before):
        shutil.copy(CACHE, before)

    rows, counts = [], {}
    for g in genes:
        how, d = resolve(g)
        ups = d.get("uniprot_ids") or []
        hg_acc = ups[0] if len(ups) == 1 else ""
        old = cache.get(g) or ""
        if how == "not_found":
            verdict = "unresolved"
        elif "ambiguous" in how:
            verdict = "ambiguous"
        elif not hg_acc and d.get("locus_group") != "protein-coding gene":
            verdict = "non_coding"        # IG/TR 유전자군은 UniProt이 있으면 아래에서 판정
        elif not hg_acc:
            verdict = "no_single_uniprot"
        elif old == hg_acc:
            verdict = "ok"
        elif not old:
            verdict = "was_missing"
        else:
            verdict = "WRONG"
        counts[verdict] = counts.get(verdict, 0) + 1
        rows.append({"iuis_symbol": g, "resolved_via": how, "hgnc_symbol": d.get("symbol", ""),
                     "locus_group": d.get("locus_group", ""), "uniprot_hgnc": hg_acc,
                     "uniprot_cached": old, "verdict": verdict})

    out = os.path.join(a.outdir, "gene_mapping.tsv")
    with open(out, "w", newline="") as f:
        w = csv.DictWriter(f, fieldnames=list(rows[0].keys()), delimiter="\t")
        w.writeheader(); w.writerows(rows)
    print(f"유전자 {len(genes)} · 판정 {counts}")
    print("해결 경로:", {k: sum(r['resolved_via'] == k for r in rows)
                     for k in sorted({r['resolved_via'] for r in rows})})
    for v in ("WRONG", "was_missing", "no_single_uniprot", "ambiguous", "unresolved", "non_coding"):
        sel = [r for r in rows if r["verdict"] == v]
        if sel:
            print(f"[{v}] " + ", ".join(f"{r['iuis_symbol']}→{r['hgnc_symbol'] or '-'}"
                                        f"({r['uniprot_cached'] or '-'}→{r['uniprot_hgnc'] or '-'})"
                                        for r in sel))
    renamed = [r for r in rows if r["hgnc_symbol"] and r["hgnc_symbol"] != r["iuis_symbol"]
               and "ambiguous" not in r["resolved_via"]]
    print(f"IUIS 기호 ≠ HGNC 현행 기호: {len(renamed)} · " +
          ", ".join(f"{r['iuis_symbol']}→{r['hgnc_symbol']}" for r in renamed))
    print(f"저장: {out}")

    if a.apply:
        new = dict(cache)
        for r in rows:
            if r["verdict"] in ("WRONG", "was_missing"):
                new[r["iuis_symbol"]] = r["uniprot_hgnc"]
            elif r["verdict"] in ("unresolved", "non_coding", "ambiguous", "no_single_uniprot"):
                new[r["iuis_symbol"]] = None
        json.dump(new, open(CACHE, "w", encoding="utf-8"), indent=1, ensure_ascii=False)
        print(f"적용: {CACHE} 갱신 (수정 전 사본: {before})")


if __name__ == "__main__":
    main()
