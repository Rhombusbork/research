#!/usr/bin/env python3
"""S10 (사후): AF RSA가 없어 빠진 9유전자를 AF DB 조각 모델로 되살려 H1을 다시 본다.

규칙: results/2026-12-14_s10-long-proteins/RULES.md (실행 전 고정).

    rsa   조각 PDB(.pdb.gz) → 정준 번호 RSA 표, S4 표에 붙인 판(--s4-out)
    test  붙인 판으로 S5 build → H1 CMH · 유전자 부트스트랩 · 음성 대조 · 9유전자 몫

사용 (CI: .github/workflows/iei-s10.yml):
    python scripts/s10_long_proteins.py rsa --afdir ci-out/af \
        --fasta results/2026-12-13_s1-clinvar-panel/uniprot_canonical.fasta \
        --s4 results/2026-12-13_s4-monomer-rsa --s4-out ci-out/s4aug \
        --outdir results/2026-12-14_s10-long-proteins
    python scripts/s10_long_proteins.py test --s1 results/2026-12-13_s1-clinvar-panel \
        --s3 results/2026-12-13_s3-residue-interfaces --s4 ci-out/s4aug \
        --outdir results/2026-12-14_s10-long-proteins
"""
import argparse
import csv
import gzip
import json
import os
import re
import shutil
import sys
import tempfile

import numpy as np
import pandas as pd

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from Bio.SeqUtils import seq1                                            # noqa: E402
from map_variants_structure import RSA_BURIED, residues, sasa_rel        # noqa: E402
from s4_monomer_rsa import AA_MATCH_MIN, MAPPING, read_fasta             # noqa: E402

TARGETS = {"Q13315": "ATM", "P51587": "BRCA2", "Q5T890": "ERCC6L2", "Q6V0I7": "FAT4",
           "Q03164": "KMT2A", "O14686": "KMT2D", "P50851": "LRBA", "P78527": "PRKDC",
           "P49792": "RANBP2"}
FRAG_RE = re.compile(r"AF-(\w+)-F(\d+)-model_v\d+\.pdb\.gz$")


def best_shift(pos, aa, seq):
    """정수 이동 s: seq[p+s-1] == aa 를 최대화. 동점이면 |s| 최소."""
    S = np.frombuffer(seq.encode(), dtype=np.uint8)
    A = np.frombuffer("".join(aa).encode(), dtype=np.uint8)
    P = np.asarray(pos)
    best = (-1, 0)
    for s in range(1 - int(P.max()), len(seq) - int(P.min()) + 1):
        idx = P + s - 1
        ok = (idx >= 0) & (idx < len(seq))
        m = int((S[idx[ok]] == A[ok]).sum())
        if m > best[0] or (m == best[0] and abs(s) < abs(best[1])):
            best = (m, s)
    return best[1], best[0] / len(P)


def align_map(aa, seq):
    """전역 정렬로 모델 색인 → 정준 위치(1-based). 같은 아미노산 쌍만. (동일률, {i: pos})"""
    from Bio.Align import PairwiseAligner
    al = PairwiseAligner(mode="global", match_score=1, mismatch_score=-1,
                         open_gap_score=-5, extend_gap_score=-0.5)
    a = al.align("".join(aa), seq)[0]
    pairs = [(i, j) for (s0, e0), (s1, _) in zip(*a.aligned) for i, j in
             zip(range(s0, e0), range(s1, s1 + e0 - s0))]
    same = {i: j + 1 for i, j in pairs if aa[i] == seq[j]}
    return (len(same) / len(pairs) if pairs else 0.0), same


def cmd_rsa(a):
    os.makedirs(a.outdir, exist_ok=True)
    seqs = read_fasta(a.fasta)
    acc2hgnc = {r["uniprot_hgnc"]: r["hgnc_symbol"]
                for r in csv.DictReader(open(MAPPING, encoding="utf-8"), delimiter="\t")
                if r["uniprot_hgnc"] and r["hgnc_symbol"]}
    files = sorted(f for f in os.listdir(a.afdir) if FRAG_RE.search(f))
    flog, cand = [], {}                 # cand[(acc, pos)] = (centrality, -frag, row)
    tmp = tempfile.mkdtemp()
    for fn in files:
        acc, k = FRAG_RE.search(fn).group(1), int(FRAG_RE.search(fn).group(2))
        if acc not in TARGETS:
            continue
        seq = seqs.get(acc, "")
        pdb = os.path.join(tmp, fn[:-3])
        with gzip.open(os.path.join(a.afdir, fn), "rb") as fi, open(pdb, "wb") as fo:
            shutil.copyfileobj(fi, fo)
        res = residues(pdb)
        rsa = sasa_rel(pdb)
        ps = sorted(res)
        aa = [seq1(res[p].get_resname()) for p in ps]
        s, frac = best_shift(ps, aa, seq)
        method, mapping = "shift", None
        if frac >= AA_MATCH_MIN:
            mapping = {i: p + s for i, p in enumerate(ps)
                       if 0 < p + s <= len(seq) and seq[p + s - 1] == aa[i]}
        else:
            ident, same = align_map(aa, seq)
            if ident >= AA_MATCH_MIN:
                method, mapping, frac = "align", same, ident
        n = len(ps)
        flog.append({"file": fn, "uniprot": acc, "gene": TARGETS[acc], "fragment": k,
                     "n_model_res": n, "unp_len": len(seq), "shift": s if method == "shift" else "",
                     "match_frac": round(frac, 4), "method": method if mapping else "rejected",
                     "n_mapped": len(mapping) if mapping else 0})
        if not mapping:
            continue
        for i, up in mapping.items():
            v = rsa.get(ps[i])
            if v is None:
                continue
            row = {"gene": acc2hgnc.get(acc, TARGETS[acc]), "uniprot": acc, "pos": up, "aa": aa[i],
                   "plddt": round(float(res[ps[i]]["CA"].get_bfactor()), 2),
                   "rsa": round(float(v), 4), "buried": int(float(v) < RSA_BURIED),
                   "fragment": k, "map_method": method}
            key = (min(i, n - 1 - i), -k)          # 가장 가운데 놓인 조각, 동점이면 작은 번호
            if (acc, up) not in cand or key > cand[(acc, up)][0]:
                cand[(acc, up)] = (key, row)
        os.remove(pdb)
    shutil.rmtree(tmp, ignore_errors=True)

    rows = [v[1] for _, v in sorted(cand.items())]
    new = pd.DataFrame(rows)
    pd.DataFrame(flog).to_csv(os.path.join(a.outdir, "fragment_log.tsv"), sep="\t", index=False)
    new.to_csv(os.path.join(a.outdir, "long_residues.tsv"), sep="\t", index=False)

    old = pd.read_csv(os.path.join(a.s4, "monomer_residues.tsv"), sep="\t")
    clash = new.merge(old[["gene", "pos"]], on=["gene", "pos"])
    assert clash.empty, f"S4 표에 이미 있는 잔기 {len(clash)}"
    os.makedirs(a.s4_out, exist_ok=True)
    pd.concat([old, new[old.columns]], ignore_index=True).to_csv(
        os.path.join(a.s4_out, "monomer_residues.tsv"), sep="\t", index=False)

    got = {r["uniprot"] for r in flog}
    print(f"[S10] 조각 {len(flog)}개 · 받은 유전자 {len(got)}/{len(TARGETS)}"
          + (f" · 없음: {', '.join(TARGETS[x] for x in TARGETS if x not in got)}" if len(got) < len(TARGETS) else ""))
    for r in flog:
        print(f"  {r['gene']} F{r['fragment']}: 모델 {r['n_model_res']} · {r['method']} "
              f"일치 {r['match_frac']} · 매핑 {r['n_mapped']}")
    print(f"[S10] 정준 번호 잔기 {len(new)} ({new.gene.nunique() if len(new) else 0} 유전자) → {a.s4_out}")


def cmd_test(a):
    from s5_primary_test import build, cmh, fmt, strata_tables
    from s7_close import SEED, gene_boot, pct
    os.makedirs(a.outdir, exist_ok=True)
    lines = []

    def note(label, value, extra=""):
        s = f"{label}: {value}" + (f"  ({extra})" if extra else "")
        print(s, flush=True); lines.append(s)

    nine = set(TARGETS.values())
    d = build(a.s1, a.s3, a.s4, note)
    out = {}

    def run(dd, key, label, boot=True):
        t = strata_tables(dd, "is_path" if key != "neg_control" else "is_benign_only")
        r = cmh(t)
        if boot:
            or_all, _, ng = gene_boot(t, np.random.default_rng(SEED))
            lo, hi, nb = pct(or_all)
            r["gene_bootstrap"] = {"n_boot": nb, "n_genes": ng, "ci_low": lo, "ci_high": hi,
                                   "p_le_1": float((or_all[np.isfinite(or_all)] <= 1).mean())}
        out[key] = r
        b = r.get("gene_bootstrap")
        note(label, fmt("", r).lstrip(": ") +
             (f" · 부트스트랩 [{b['ci_low']:.3f}-{b['ci_high']:.3f}] OR≤1 {b['p_le_1']:.4f}" if b else ""))

    run(d[~d.gene.isin(nine)], "h1_without_nine", "[검사] 9유전자 없이 (1.391을 재현해야 한다)", boot=False)
    run(d, "h1_with_nine", "[S10] H1 + 9유전자")
    run(d, "neg_control", "[S10] 음성 대조 + 9유전자", boot=False)

    r3 = pd.read_csv(os.path.join(a.s3, "residue_interfaces.tsv"), sep="\t")
    per = []
    for g in sorted(nine):
        sub = d[d.gene == g]
        nr = int((r3.gene == g).sum())
        per.append({"gene": g, "n_R": nr, "n_analysis": int(len(sub)),
                    "frac_R_covered": round(len(sub) / nr, 4) if nr else None,
                    "n_path": int(sub.is_path.sum()), "n_iface": int(sub.iface.sum()),
                    "n_path_iface": int(((sub.is_path == 1) & (sub.iface == 1)).sum()),
                    "frac_exposed": round(float(sub.exposed.mean()), 4) if len(sub) else None})
    out["nine_genes"] = per
    tot_r = sum(p["n_R"] for p in per)
    tot_a = sum(p["n_analysis"] for p in per)
    note("[S10] 9유전자 R 잔기 / 분석에 들어간 잔기", f"{tot_r} / {tot_a}",
         f"{tot_a / tot_r:.3f}" if tot_r else "")
    for p in per:
        note(f"  {p['gene']}", f"R {p['n_R']} → {p['n_analysis']}",
             f"병원성 {p['n_path']}, 결합면 {p['n_iface']}, 병원성∩결합면 {p['n_path_iface']}, 노출 {p['frac_exposed']}")
    json.dump(out, open(os.path.join(a.outdir, "s10_results.json"), "w"), ensure_ascii=False, indent=1)
    open(os.path.join(a.outdir, "s10_run_log.txt"), "w").write("\n".join(lines) + "\n")


def main():
    ap = argparse.ArgumentParser()
    sp = ap.add_subparsers(dest="cmd", required=True)
    r = sp.add_parser("rsa")
    for k in ("afdir", "fasta", "s4", "s4-out", "outdir"):
        r.add_argument(f"--{k}", required=True)
    t = sp.add_parser("test")
    for k in ("s1", "s3", "s4", "outdir"):
        t.add_argument(f"--{k}", required=True)
    a = ap.parse_args()
    cmd_rsa(a) if a.cmd == "rsa" else cmd_test(a)


if __name__ == "__main__":
    main()
