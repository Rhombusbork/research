#!/usr/bin/env python3
"""2단계 S7: 1차 결과를 처음 보는 사람처럼 검토하기 위한 확인 계산.

전부 **사후**다. H1의 정의나 수치를 바꾸지 않는다. 설계 4절에 없는 분석임을 결과에도 표시한다.

확인 항목
  R1  ClinVar 기록 자체가 결합면에 몰리는가 (설계 6절 3행이 겨눈 편향의 직접 검사)
  R2  노출 층화가 실제로 균형을 맞추는가 (결합면 x 노출 교차표)
  R3  결합면 판정이 항목 1개에만 기댄 잔기의 비중과, 2개 이상만 쓸 때의 OR
  R4  층 기여의 쏠림 (상위 유전자가 a를 얼마나 차지하는가)

사용:
    ~/micromamba/envs/bioinfo-py/bin/python scripts/s7_review_checks.py \
        --s5 results/2026-12-13_s5-primary --s3 results/2026-12-13_s3-residue-interfaces \
        --outdir results/2026-12-13_s5-primary
"""
import argparse
import json
import os
import sys

import pandas as pd

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from s5_primary_test import cmh, fmt, strata_tables   # noqa: E402


def main():
    ap = argparse.ArgumentParser()
    for k in ("s5", "outdir"):
        ap.add_argument(f"--{k}", required=True)
    ap.add_argument("--s3", help="쓰지 않는다. 항목 수는 analysis_residues.tsv에 있다")
    a = ap.parse_args()
    lines, out = [], {}

    def note(label, value, extra=""):
        s = f"{label}: {value}" + (f"  ({extra})" if extra else "")
        print(s, flush=True); lines.append(s)

    d = pd.read_csv(os.path.join(a.s5, "analysis_residues.tsv"), sep="\t")
    base = json.load(open(os.path.join(a.s5, "h1_results.json")))
    note("기준 1차 H1", fmt("", base["h1"]).lstrip(": "))

    # --- R1: ClinVar 기록 자체가 결합면에 몰리는가 ---
    # Y=0에는 ClinVar 기록이 아예 없는 잔기가 대부분이다. 기록 유무가 결합면과 엮이면
    # 병원성 농축의 일부가 주석 밀도일 수 있다. 설계 6절 3행이 겨눈 편향을 직접 재는 것이다.
    d["has_record"] = ((d.is_path == 1) | (d.is_benign_only == 1)).astype(int)
    out["R1_any_clinvar_record"] = cmh(strata_tables(d, "has_record"))
    note("[R1] ClinVar 기록 있음 vs 없음", fmt("", out["R1_any_clinvar_record"]).lstrip(": "))
    note("  해석 기준", "OR > 1이면 결합면에 주석이 더 몰린다는 뜻이고, "
                        "병원성 농축의 일부가 주석 밀도일 수 있다")

    # --- R2: 노출 층화가 균형을 맞추는가 ---
    ct = pd.crosstab(d.iface, d.exposed)
    note("[R2] 결합면 x 노출 교차표", ct.to_dict())
    for i_ in (0, 1):
        n = int((d.iface == i_).sum())
        e = int(((d.iface == i_) & (d.exposed == 1)).sum())
        note(f"  결합면={i_}", f"{n}잔기 중 노출 {e} ({e / n:.3f})")
    out["R2_crosstab"] = {str(k): v for k, v in ct.to_dict().items()}

    # --- R3: 항목 1개에만 기댄 결합면 판정 ---
    # 항목 수는 analysis_residues.tsv에 이미 실려 있다 (S3에서 넘어온 열)
    d2 = d.copy()
    d2["n_if"] = (d2.n_entries_iface_protein.fillna(0) + d2.n_entries_iface_na.fillna(0))
    one = int(((d2.iface == 1) & (d2.n_if == 1)).sum())
    note("[R3] 결합면 잔기 중 항목 1개에만 근거", f"{one}/{int((d2.iface == 1).sum())}"
         f" ({one / max(1, int((d2.iface == 1).sum())):.3f})")
    d2["iface_2plus"] = ((d2.iface == 1) & (d2.n_if >= 2)).astype(int)
    out["R3_iface_2plus"] = cmh(strata_tables(d2, "is_path", i="iface_2plus"))
    note("  항목 2개 이상만 결합면으로 셀 때", fmt("", out["R3_iface_2plus"]).lstrip(": "))

    # --- R4: 기여의 쏠림 ---
    t = strata_tables(d, "is_path")
    g = t.groupby("gene")[["a", "b", "c", "d"]].sum().sort_values("a", ascending=False)
    tot = int(g.a.sum())
    top = g.head(10)
    note("[R4] 결합면∧병원성(a) 합", tot)
    note("  상위 10유전자가 차지하는 비중",
         f"{int(top.a.sum())}/{tot} ({top.a.sum() / tot:.3f})")
    note("  상위 10유전자", ", ".join(f"{i}({int(r.a)})" for i, r in top.iterrows()))
    out["R4_top_genes"] = {i: int(r.a) for i, r in top.iterrows()}
    out["R4_total_a"] = tot

    r5_coverage(d, note, out)
    r6_exposure_interaction(base, out, note)

    json.dump(out, open(os.path.join(a.outdir, "s7_review_checks.json"), "w"),
              indent=1, ensure_ascii=False, default=str)
    open(os.path.join(a.outdir, "s7_review_log.txt"), "w").write("\n".join(lines) + "\n")
    print(f"저장: {a.outdir}/s7_review_checks.json, s7_review_log.txt")


# ---------------- R5 (2026-12-13 추가): 구조 커버리지 축 ----------------
# Gress 2017(doi:10.1038/oncsis.2017.79)은 단백질당 구조 템플릿 수를 맞추면 PPI 결합면 농축이
# 유의하지 않았다고 보고한다. 우리 1차 검정은 층이 유전자 안에 있으므로 **유전자 단위** 템플릿 수 차이는
# 이미 흡수된다. 흡수되지 않는 것은 **같은 유전자 안에서 잔기마다 관측 항목 수가 다른 것**이다
# (항목이 많이 덮은 잔기는 결합면으로 관측될 기회가 크다). 그 축을 층에 더해 다시 본다.
def r5_coverage(d, note, out):
    import numpy as np
    q = d.groupby("gene").n_entries_covered.transform(
        lambda x: pd.qcut(x.rank(method="first"), min(3, x.nunique()),
                          labels=False, duplicates="drop") if x.nunique() > 1 else 0)
    d = d.assign(cov_tertile=np.nan_to_num(q, nan=0).astype(int))
    note("[R5] 잔기별 관측 항목 수",
         f"중앙값 {int(d.n_entries_covered.median())}, 1사분위 {int(d.n_entries_covered.quantile(.25))}, "
         f"3사분위 {int(d.n_entries_covered.quantile(.75))}, 최대 {int(d.n_entries_covered.max())}")
    note("  결합면 잔기의 항목 수 중앙값", int(d.loc[d.iface == 1, "n_entries_covered"].median()))
    note("  비결합면 잔기의 항목 수 중앙값", int(d.loc[d.iface == 0, "n_entries_covered"].median()))
    r = cmh(strata_tables(d, "is_path", by=("gene", "exposed", "cov_tertile")))
    out["R5_coverage_stratified"] = r
    note("  유전자 x 노출 x 커버리지3분위로 층화", fmt("", r).lstrip(": "))


# ---------------- R6 (2026-12-13 추가): 노출 층과 묻힘 층의 효과가 다른가 ----------------
# 1차 검정은 노출을 층으로 "맞추기"만 하고, 층 사이 효과 차이는 검정하지 않았다.
# "결합면 효과가 노출 잔기에만 있다"는 서술을 쓰려면 그 차이를 재야 한다. 사후다.
def r6_exposure_interaction(base, out, note):
    import numpy as np
    from scipy.stats import norm
    e, b = base["h1_exposed1"], base["h1_exposed0"]   # S5의 1차 산출에서 읽는다
    d_ = np.log(e["OR_MH"]) - np.log(b["OR_MH"])
    se = (e["logOR_se"] ** 2 + b["logOR_se"] ** 2) ** 0.5
    z = d_ / se
    pz = 2 * norm.sf(abs(z))
    out["R6_exposure_interaction"] = {
        "OR_exposed": e["OR_MH"], "OR_buried": b["OR_MH"],
        "ratio_of_ORs": float(np.exp(d_)),
        "ci_low": float(np.exp(d_ - 1.959964 * se)), "ci_high": float(np.exp(d_ + 1.959964 * se)),
        "z": float(z), "p": float(pz)}
    r = out["R6_exposure_interaction"]
    note("[R6] 노출 층 대 묻힘 층의 OR 비",
         f"{r['ratio_of_ORs']:.3f} [{r['ci_low']:.3f}-{r['ci_high']:.3f}] · z {r['z']:.2f} · p {r['p']:.3g}",
         f"노출 {r['OR_exposed']:.3f} 대 묻힘 {r['OR_buried']:.3f}")


if __name__ == "__main__":
    sys.exit(main())
