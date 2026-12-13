#!/usr/bin/env python3
"""2단계 S0: IEI P/LP 미스센스의 GOF/LOF 표기를 GLOF로 붙일 수 있는지, 미리 정한 기준으로 판정한다.

환경: micromamba `bioinfo-py` (pandas, pyarrow).
기준: iei_stage2-design.md "S0 진행·중지 기준" (커밋 f14a36c, 데이터를 보기 전에 고정)
  S0-a  GLOF 공개·라이선스            (Hugging Face 메타데이터로 확인: 비공개 아님, CC-BY-4.0)
  S0-b  IUIS 단일 방향 명시 유전자에서 GLOF 다수 표기가 같은 방향인 유전자 비율 ≥ 80%
  S0-c  465 IEI 유전자에서 GOF 잔기 ≥ 100 (≥ 10 유전자) 그리고 LOF 잔기 ≥ 100 (≥ 10 유전자)
추가 점검(기준 밖, 해석용): GLOF 표기가 유전자 단위 일괄인지 — 유전자 안에서 두 방향이 공존하는 비율.

입력
  data/glof/glof_dataset.parquet  (Hugging Face victormaricato/glof, SHA256SUMS 참조)
  results/2026-12-13_gene-mapping-audit/gene_mapping.tsv (S0 파서 보정 후 재점검)
  data/iuis_2024_genes.csv
사용:
    ~/micromamba/envs/bioinfo-py/bin/python scripts/s0_mechanism_labels.py --outdir results/<날짜>_s0-mechanism-labels
"""
import argparse
import csv
import importlib.util
import os

import pandas as pd

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
GLOF = os.path.join(ROOT, "data", "glof", "glof_dataset.parquet")
MAPPING = os.path.join(ROOT, "results", "2026-12-13_gene-mapping-audit", "gene_mapping.tsv")   # S0 파서 보정 후 재점검
GENES_CSV = os.path.join(ROOT, "data", "iuis_2024_genes.csv")

GLOF_FILES = {   # Hugging Face victormaricato/glof (CC-BY-4.0), 2026-12-13 받음
    "glof_dataset.parquet": "02a626dbf5ef30f70fb2319e6d48e12c70f29214b2929bf416f7014e5d439deb",
    "README.md": "eca7c7a62866847443880fc262ed031e6467370b857dbe58d565a9ad7ca97a24",
}


def ensure_glof():
    """없으면 받고, SHA-256이 기록과 같은지 확인한다 (데이터 버전 고정)."""
    import hashlib
    import urllib.request
    d = os.path.dirname(GLOF)
    os.makedirs(d, exist_ok=True)
    for f, sha in GLOF_FILES.items():
        p = os.path.join(d, f)
        if not os.path.exists(p):
            u = f"https://huggingface.co/datasets/victormaricato/glof/resolve/main/{f}"
            urllib.request.urlretrieve(u, p)
        got = hashlib.sha256(open(p, "rb").read()).hexdigest()
        assert got == sha, f"{f}: SHA-256 불일치 (데이터가 바뀜) {got}"


# IUIS 표기 규칙은 실행 가능성 분석과 같은 함수를 쓴다
spec = importlib.util.spec_from_file_location("df", os.path.join(HERE, "differentiation_feasibility.py"))
dfm = importlib.util.module_from_spec(spec)
spec.loader.exec_module(dfm)


def main():
    import argparse as _a
    ap = _a.ArgumentParser()
    ap.add_argument("--outdir", required=True)
    a = ap.parse_args()
    os.makedirs(a.outdir, exist_ok=True)

    ensure_glof()
    g = pd.read_parquet(GLOF)
    print(f"GLOF: 변이 {len(g)} · 유전자 {g.GENE_SYMBOL.nunique()} · 표기 {g.LABEL.value_counts().to_dict()}")
    print(f"열: {list(g.columns)}")

    mp = pd.read_csv(MAPPING, sep="\t")
    mp = mp[mp.uniprot_hgnc.notna()]
    iei = dict(zip(mp.hgnc_symbol, mp.iuis_symbol))            # HGNC → IUIS 기호
    print(f"IEI 유전자(HGNC 확정) {len(iei)}")

    # IUIS 표기 (유전자 단위)
    labs = {}
    for r in csv.DictReader(open(GENES_CSV, encoding="utf-8")):
        if r["is_gene"] == "1":
            labs.setdefault(r["gene"], set()).add(dfm.mech_label(r))

    def iuis_dir(iuis_sym):
        L = labs.get(iuis_sym, set())
        has_gof = any("GOF" in x for x in L)
        has_lof_explicit = any(x in ("LOF", "GOF+LOF") for x in L)
        # GOF만 명시: 모든 행이 GOF (표기 없는 행이 섞이면 제외 — WAS처럼 고전형 LOF 행이 표기 없이 있을 수 있음)
        # 2026-12-13 검토 지적으로 수정. 수정 전에는 {GOF, unlabelled}를 허용해 WAS를 GOF로 오분류했다
        if L and L == {"GOF"}:
            return "GOF"
        if has_lof_explicit and not has_gof:
            return "LOF"
        return None

    gi = g[g.GENE_SYMBOL.isin(iei)].copy()
    gp = gi[gi.LABEL.isin(["GOF", "LOF"])]
    print(f"GLOF 중 IEI 유전자: 변이 {len(gi)} · 병원성(GOF/LOF) {len(gp)} · 유전자 {gp.GENE_SYMBOL.nunique()}")

    # 유전자 단위 일괄 표기 점검
    per_gene = gp.groupby("GENE_SYMBOL").LABEL.agg(lambda s: tuple(sorted(set(s))))
    both = per_gene[per_gene.apply(len) == 2]
    allg = g[g.LABEL.isin(["GOF", "LOF"])].groupby("GENE_SYMBOL").LABEL.nunique()
    print(f"[일괄 표기 점검] GLOF 전체: 병원성 표기 유전자 {len(allg)} 중 두 방향 공존 {int((allg == 2).sum())}")
    print(f"[일괄 표기 점검] IEI 유전자: 병원성 표기 유전자 {len(per_gene)} 중 두 방향 공존 {len(both)}: "
          f"{sorted(both.index)}")

    # S0-b
    rows_b = []
    for hg, iu in iei.items():
        d = iuis_dir(iu)
        if d is None:
            continue
        sub = gp[gp.GENE_SYMBOL == hg].LABEL.value_counts()
        if sub.empty:
            rows_b.append({"gene": hg, "iuis": d, "glof_gof": 0, "glof_lof": 0, "glof_major": "", "agree": ""})
            continue
        ng, nl = int(sub.get("GOF", 0)), int(sub.get("LOF", 0))
        major = "GOF" if ng > nl else "LOF" if nl > ng else "tie"
        rows_b.append({"gene": hg, "iuis": d, "glof_gof": ng, "glof_lof": nl, "glof_major": major,
                       "agree": int(major == d)})
    rb = pd.DataFrame(rows_b)
    ev = rb[rb.agree != ""]
    for d in ("GOF", "LOF"):
        e = ev[ev.iuis == d]
        print(f"[S0-b] IUIS {d}만 명시: 유전자 {int((rb.iuis == d).sum())} · GLOF 표기 있음 {len(e)} · "
              f"일치 {int(e.agree.sum())}")
    frac = ev.agree.astype(int).mean() if len(ev) else float("nan")
    print(f"[S0-b] 일치 비율 {int(ev.agree.astype(int).sum())}/{len(ev)} = {frac:.3f} → "
          f"{'통과' if frac >= 0.80 else '미달'} (기준 ≥ 0.80)")
    print("[S0-b] 불일치: " + ", ".join(f"{r.gene}(IUIS {r.iuis}, GLOF G{r.glof_gof}/L{r.glof_lof})"
                                       for r in ev[ev.agree == 0].itertuples()))
    rb.to_csv(os.path.join(a.outdir, "s0b_iuis_vs_glof.tsv"), sep="\t", index=False)

    # S0-c: 잔기 단위
    res = gp.groupby(["GENE_SYMBOL", "AA_POSITION"]).LABEL.agg(lambda s: "|".join(sorted(set(s)))).reset_index()
    out = {}
    for lab in ("GOF", "LOF"):
        r = res[res.LABEL == lab]
        out[lab] = (len(r), r.GENE_SYMBOL.nunique())
    mixed = res[res.LABEL == "GOF|LOF"]
    print(f"[S0-c] IEI 잔기: GOF {out['GOF'][0]} ({out['GOF'][1]} 유전자) · LOF {out['LOF'][0]} "
          f"({out['LOF'][1]} 유전자) · 두 방향 잔기 {len(mixed)} (제외)")
    ok_c = all(out[l][0] >= 100 and out[l][1] >= 10 for l in ("GOF", "LOF"))
    print(f"[S0-c] → {'통과' if ok_c else '미달 → H2 중지'} (기준: 각 ≥ 100 잔기, ≥ 10 유전자)")
    gof_genes = res[res.LABEL == "GOF"].GENE_SYMBOL.value_counts()
    print("[S0-c] GOF 잔기 상위 유전자: " + ", ".join(f"{k} {v}" for k, v in gof_genes.head(15).items()))
    print(f"[S0-c] GOF 잔기 중 상위 1개·3개 유전자 비율: {gof_genes.iloc[0] / gof_genes.sum():.3f}, "
          f"{gof_genes.head(3).sum() / gof_genes.sum():.3f}" if len(gof_genes) else "")
    # [사후 민감도, 2026-12-13] IUIS가 방향을 명시했는데 GLOF 다수 표기가 반대인 유전자는 표기를 쓰지 않는다
    conflict = set(ev[ev.agree == 0].gene)
    res["iuis_conflict_gene"] = res.GENE_SYMBOL.isin(conflict).astype(int)
    # 규칙 (1): IUIS가 명시한 방향과 반대인 표기만 지운다 (같은 방향 표기는 남김)
    opp = {"GOF": "LOF", "LOF": "GOF"}
    idir = {hg: iuis_dir(iu) for hg, iu in iei.items()}
    res["drop_rule1"] = [int(idir.get(gs) is not None and lab == opp[idir[gs]])
                         for gs, lab in zip(res.GENE_SYMBOL, res.LABEL)]
    rk = res[res.drop_rule1 == 0]
    for lab in ("GOF", "LOF"):
        r = rk[rk.LABEL == lab]
        print(f"[S0-c 사후] 규칙(1) IUIS 반대 방향 표기 제거: {lab} {len(r)} 잔기 ({r.GENE_SYMBOL.nunique()} 유전자)")
    gg = rk[rk.LABEL == "GOF"].GENE_SYMBOL.value_counts()
    print(f"[S0-c 사후] GOF 상위: " + ", ".join(f"{k} {v}" for k, v in gg.head(10).items()) +
          f" · 상위 3개 비율 {gg.head(3).sum() / gg.sum():.3f}")
    # IUIS 방향 표기가 없는(미명시) 유전자에서 GLOF가 GOF를 준 경우 — 맥락 확인 대상
    nodir = [hg for hg, iu in iei.items() if iuis_dir(iu) is None]
    gn = res[(res.LABEL == "GOF") & res.GENE_SYMBOL.isin(nodir)].GENE_SYMBOL.value_counts()
    print(f"[점검] IUIS 단일 방향 미명시(양방향 포함) 유전자에서 GLOF GOF 잔기: {int(gn.sum())} ({len(gn)} 유전자): " +
          ", ".join(f"{k} {v}" for k, v in gn.items()))
    # [사후 민감도, 2026-12-13] GOF 표기가 IEI가 아닌 질환 맥락에서 왔다고 의심되는 유전자 제외
    #   PSEN1(알츠하이머), ACTB(Baraitser–Winter), TGFBR1/TGFBR2/TGFB1(Loeys–Dietz·Camurati–Engelmann) — 기억상, 미확인
    SUSPECT = {"PSEN1", "ACTB", "TGFBR1", "TGFBR2", "TGFB1"}
    rs = res[~res.GENE_SYMBOL.isin(SUSPECT)]
    for lab in ("GOF", "LOF"):
        r = rs[rs.LABEL == lab]
        print(f"[S0-c 사후2] 비IEI 맥락 의심 {len(SUSPECT)}개 제외: {lab} {len(r)} 잔기 ({r.GENE_SYMBOL.nunique()} 유전자)")
    rsg = rs[rs.LABEL == "GOF"].GENE_SYMBOL.value_counts()
    print("[S0-c 사후2] GOF 상위: " + ", ".join(f"{k} {v}" for k, v in rsg.head(10).items()) +
          f" · 상위 3개 비율 {rsg.head(3).sum() / rsg.sum():.3f}")

    # [검토 지적] GLOF AA_POSITION이 UniProt 정준 번호와 같은가: AlphaFold 구조 잔기와 PROTEIN_REF 비교
    import glob
    from Bio.PDB import PDBParser
    from Bio.SeqUtils import seq1
    acc = dict(zip(mp.hgnc_symbol, mp.uniprot_hgnc))
    seqs = {}
    for hs in gp.GENE_SYMBOL.unique():
        f = glob.glob(os.path.join(ROOT, "data", "structures", f"{iei[hs]}_{acc[hs]}.pdb"))
        if f:
            ch = PDBParser(QUIET=True).get_structure("m", f[0])[0]["A"]
            seqs[hs] = {r.id[1]: seq1(r.get_resname()) for r in ch if r.id[0] == " "}
    def chk(row):
        sq = seqs.get(row.GENE_SYMBOL)
        if sq is None:
            return "no_structure"
        aa = sq.get(int(row.AA_POSITION))
        return "out_of_range" if aa is None else ("match" if aa == row.PROTEIN_REF else "mismatch")
    gp = gp.assign(pos_check=gp.apply(chk, axis=1))
    print("[위치 점검] GLOF 병원성 변이 WT vs AlphaFold: " + str(gp.pos_check.value_counts().to_dict()))
    bad = gp[gp.pos_check != "match"].groupby("GENE_SYMBOL").pos_check.count()
    tot = gp.groupby("GENE_SYMBOL").pos_check.count()
    worst = (bad / tot).dropna().sort_values(ascending=False)
    print("[위치 점검] 불일치·범위밖 비율 높은 유전자: " +
          ", ".join(f"{k} {int(bad[k])}/{int(tot[k])}" for k in worst.index[:10]))
    gp[["GENE_SYMBOL", "AA_POSITION", "PROTEIN_REF", "PROTEIN_ALT", "LABEL", "VARIANTKEY", "pos_check"]].to_csv(
        os.path.join(a.outdir, "glof_position_check.tsv"), sep="\t", index=False)

    # 유전자별 요약 (S1에서 ClinVar 질환명과 결합할 때 쓴다)
    summ = gp.groupby("GENE_SYMBOL").LABEL.value_counts().unstack(fill_value=0).reset_index()
    summ["iuis_dir"] = summ.GENE_SYMBOL.map(lambda h: iuis_dir(iei[h]) or "")
    summ["iuis_conflict"] = summ.GENE_SYMBOL.isin(conflict).astype(int)
    summ.to_csv(os.path.join(a.outdir, "iei_gene_label_summary.tsv"), sep="\t", index=False)
    res.to_csv(os.path.join(a.outdir, "iei_residue_labels_glof.tsv"), sep="\t", index=False)
    print(f"저장: {a.outdir}/s0b_iuis_vs_glof.tsv, iei_residue_labels_glof.tsv")


if __name__ == "__main__":
    main()
