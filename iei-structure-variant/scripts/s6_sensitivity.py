#!/usr/bin/env python3
"""2단계 S6: 민감도 S-a~f와 탐색적 H2·H3.

환경: micromamba `bioinfo-py` (pandas, statsmodels).
규칙: iei_stage2-design.md 4절 "대조와 민감도", 변경 기록(S-f, H2 탐색적 강등).
1차 검정(H1)은 s5_primary_test.py에서 한 번만 돌렸다. 이 스크립트는 그 결과를 바꾸지 않는다.

| | 내용 | 구현 |
|---|---|---|
| S-a | 접촉 문턱 4.0 / 5.0 Å | s3_residue_interfaces.py --cutoff 로 다시 계산한 R을 --s3-alt 로 받는다 |
| S-b | ClinVar 리뷰 별 >= 2 병원성만 | 별 < 2 병원성 잔기는 모집단에서 뺀다(비교군 오염을 막기 위해). 남기는 판도 함께 본다 |
| S-c | 유전자 하나씩 빼고 다시 계산 | 367회. OR 범위와 CI가 1을 포함하는지 |
| S-d | 동종 결합면 포함 | I = iface_protein | iface_na | iface_homo |
| S-e | 인간 구조만 | 1차가 이미 인간 전용(S2 규칙)이다. 오솔로그 방향은 RAG1/RAG2만 가능해 S5에서 보고했다 |
| S-f | IEI 맥락 병원성만 | 맥락 아닌 병원성 잔기를 빼는 판과 남기는 판 |
| S-h | **실험 구조 단독 사슬 RSA로 층화** (사후, 2026-12-13) | `s8_experimental_rsa.py` 산출을 `--exp-rsa`로 받는다 |

탐색적 H2(GOF vs LOF)·H3(IUIS 표)는 BH-FDR 집합에서 뺐다(변경 기록 2026-12-13). H2는 PSEN1 포함·제외를
둘 다 보고하고 같은 방향일 때만 해석한다.

사용:
    ~/micromamba/envs/bioinfo-py/bin/python scripts/s6_sensitivity.py \
        --s5 results/2026-12-13_s5-primary \
        --s1 results/2026-12-13_s1-clinvar-panel \
        --s3 results/2026-12-13_s3-residue-interfaces \
        --s4 results/2026-12-13_s4-monomer-rsa \
        --s3-alt 4.0=results/2026-12-13_s3-residue-interfaces-cutoff40 \
                 5.0=results/2026-12-13_s3-residue-interfaces-cutoff50 \
        --outdir results/2026-12-13_s5-primary
"""
import argparse
import json
import os
import sys

import pandas as pd

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from s5_primary_test import RSA_BURIED, cmh, fmt, strata_tables   # noqa: E402


def run(d, label, out, note, y="is_path", i="iface"):
    try:
        r = cmh(strata_tables(d, y, i=i))
        out[label] = r
        note(f"[{label}]", fmt("", r).lstrip(": "))
        return r
    except Exception as ex:
        out[label] = {"error": f"{type(ex).__name__}: {ex}"}
        note(f"[{label}]", out[label]["error"])
        return None


def main():
    ap = argparse.ArgumentParser()
    for k in ("s5", "s1", "s3", "s4", "outdir"):
        ap.add_argument(f"--{k}", required=True)
    ap.add_argument("--s3-alt", nargs="*", default=[], help="문턱=폴더 (S-a)")
    ap.add_argument("--exp-rsa", help="s8_experimental_rsa.py 출력 폴더 (S-h, 사후)")
    a = ap.parse_args()
    lines, out = [], {}

    def note(label, value, extra=""):
        s = f"{label}: {value}" + (f"  ({extra})" if extra else "")
        print(s, flush=True); lines.append(s)

    d = pd.read_csv(os.path.join(a.s5, "analysis_residues.tsv"), sep="\t")
    base = json.load(open(os.path.join(a.s5, "h1_results.json")))["h1"]
    note("기준 (1차 H1)", fmt("", base).lstrip(": "))
    note("분석 모집단", f"{len(d)}잔기 {d.gene.nunique()}유전자",
         f"병원성 {int(d.is_path.sum())}, 결합면 {int(d.iface.sum())}")

    # ---------------- S-a: 접촉 문턱 ----------------
    r4 = pd.read_csv(os.path.join(a.s4, "monomer_residues.tsv"), sep="\t")[
        ["gene", "uniprot", "pos", "rsa"]]
    r1 = pd.read_csv(os.path.join(a.s1, "iei_residues.tsv"), sep="\t")[
        ["gene", "uniprot", "pos", "is_path"]]
    for spec in a.s3_alt:
        cut, folder = spec.split("=", 1)
        f = os.path.join(folder, "residue_interfaces.tsv")
        if not os.path.exists(f):
            note(f"[S-a {cut} Å]", f"파일 없음: {f}"); continue
        alt = pd.read_csv(f, sep="\t").merge(r4, on=["gene", "uniprot", "pos"], how="inner")
        alt = alt.merge(r1, on=["gene", "uniprot", "pos"], how="left")
        alt["is_path"] = alt.is_path.fillna(0).astype(int)
        alt["iface"] = ((alt.iface_protein == 1) | (alt.iface_na == 1)).astype(int)
        alt["exposed"] = (alt.rsa >= RSA_BURIED).astype(int)
        note(f"  S-a {cut} Å 모집단", f"{len(alt)}잔기",
             f"결합면 {int(alt.iface.sum())} (1차 4.5 Å은 {int(d.iface.sum())})")
        run(alt, f"S-a_cutoff_{cut}", out, note)

    # ---------------- S-b: 리뷰 별 >= 2 ----------------
    lo = (d.is_path == 1) & (d.max_stars_path < 2)
    note("  S-b 제외되는 병원성 잔기(별<2)", int(lo.sum()),
         f"남는 병원성 {int(((d.is_path == 1) & (d.max_stars_path >= 2)).sum())}")
    run(d[~lo], "S-b_stars2_drop_lowstar", out, note)
    db = d.copy(); db.loc[lo, "is_path"] = 0
    run(db, "S-b_stars2_keep_as_Y0", out, note)

    # ---------------- S-c: 유전자 하나씩 빼기 ----------------
    # 층이 유전자 안에 중첩돼 있으므로, 유전자를 빼는 것은 그 유전자의 층 행을 빼는 것과 같다.
    # 145,195행을 367번 다시 집계하지 않고 층 표에서 뺀다 (결과는 동일).
    t_all = strata_tables(d, "is_path")
    rows = []
    for g in sorted(d.gene.unique()):
        try:
            r = cmh(t_all[t_all.gene != g])
            rows.append({"dropped_gene": g, "OR_MH": r["OR_MH"], "ci_low": r["ci_low"],
                         "ci_high": r["ci_high"], "cmh_p": r["cmh_p"], "a": r["a"]})
        except Exception as ex:
            rows.append({"dropped_gene": g, "OR_MH": float("nan"), "ci_low": float("nan"),
                         "ci_high": float("nan"), "cmh_p": float("nan"), "a": -1,
                         "error": f"{type(ex).__name__}"})
    loo = pd.DataFrame(rows).sort_values("OR_MH")
    loo.to_csv(os.path.join(a.outdir, "s6_leave_one_gene_out.tsv"), sep="\t", index=False)
    ok = loo.dropna(subset=["OR_MH"])
    out["S-c_leave_one_out"] = {
        "n_genes": int(len(ok)), "OR_min": float(ok.OR_MH.min()), "OR_max": float(ok.OR_MH.max()),
        "n_ci_includes_1": int(((ok.ci_low <= 1) & (ok.ci_high >= 1)).sum()),
        "most_influential": ok.head(3)[["dropped_gene", "OR_MH", "ci_low", "ci_high"]].to_dict("records"),
        "least_influential_end": ok.tail(3)[["dropped_gene", "OR_MH", "ci_low", "ci_high"]].to_dict("records")}
    s = out["S-c_leave_one_out"]
    note("[S-c] 유전자 하나씩 제외",
         f"OR 범위 {s['OR_min']:.3f}–{s['OR_max']:.3f} ({s['n_genes']}회) · "
         f"CI가 1을 포함한 횟수 {s['n_ci_includes_1']}")
    note("  OR을 가장 낮추는 제외", ", ".join(
        f"{x['dropped_gene']} → {x['OR_MH']:.3f} [{x['ci_low']:.3f}-{x['ci_high']:.3f}]"
        for x in s["most_influential"]))
    note("  OR을 가장 올리는 제외", ", ".join(
        f"{x['dropped_gene']} → {x['OR_MH']:.3f} [{x['ci_low']:.3f}-{x['ci_high']:.3f}]"
        for x in s["least_influential_end"]))

    # ---------------- S-d: 동종 결합면 포함 ----------------
    dd = d.copy()
    dd["iface_with_homo"] = ((dd.iface_protein == 1) | (dd.iface_na == 1)
                             | (dd.iface_homo == 1)).astype(int)
    note("  S-d 결합면 수", f"{int(dd.iface_with_homo.sum())} (1차 {int(d.iface.sum())})")
    run(dd, "S-d_include_homo", out, note, i="iface_with_homo")

    # ---------------- S-e ----------------
    note("[S-e] 인간 구조만", "1차 분석이 이미 인간 전용이다 (S2 규칙, 커밋 23335d2). "
         "오솔로그 방향은 인간 구조가 없는 RAG1/RAG2에서만 가능해 S5에서 보고했다")
    out["S-e_human_only"] = {"note": "1차가 인간 전용. 오솔로그 대조는 S5의 pos_control 참조"}

    # ---------------- S-f: IEI 맥락만 ----------------
    nf = (d.is_path == 1) & (d.iei_context_path == 0)
    note("  S-f 제외되는 병원성 잔기(IEI 맥락 아님)", int(nf.sum()),
         f"남는 병원성 {int(((d.is_path == 1) & (d.iei_context_path == 1)).sum())}")
    run(d[~nf], "S-f_iei_context_drop_other", out, note)
    df_ = d.copy(); df_.loc[nf, "is_path"] = 0
    run(df_, "S-f_iei_context_keep_as_Y0", out, note)

    # ---------------- S-h (사후): 실험 구조 단독 사슬 RSA로 층화 ----------------
    # 1차는 AF 단량체 RSA를 썼다. 설계 7절 3번의 한계(복합체에서 묻히는 잔기를 노출로 센다)가
    # R6("결합면 효과는 노출 잔기에만")을 정의상 만들어 냈는지 보는 것이 목적이다.
    # 복합체 RSA로 층화하지 않는다 — 결합면 잔기가 정의상 묻힘 층으로 밀려 순환이 된다.
    if a.exp_rsa:
        import numpy as np
        er = pd.read_csv(os.path.join(a.exp_rsa, "experimental_rsa.tsv"), sep="\t")
        m = d.merge(er, on=["gene", "uniprot", "pos"], how="inner")
        note("[S-h] 실험 RSA가 붙은 잔기", f"{len(m)} / {len(d)}",
             f"{m.gene.nunique()}유전자")
        note("  AF RSA 대 실험 단독사슬 RSA 상관(Spearman)",
             f"{m.rsa.corr(m.rsa_isolated_median, method='spearman'):.3f}")
        ct = pd.crosstab(m.exposed, (m.rsa_isolated_median >= RSA_BURIED).astype(int))
        note("  묻힘/노출 분류 일치표 (행=AF, 열=실험)", ct.to_dict())
        agree = float((m.exposed == (m.rsa_isolated_median >= RSA_BURIED).astype(int)).mean())
        note("  분류 일치율", f"{agree:.3f}")
        note("  복합체화로 가려지는 정도(중앙값 RSA 감소)",
             f"결합면 {m.loc[m.iface == 1, 'rsa_drop_median'].median():.4f} / "
             f"비결합면 {m.loc[m.iface == 0, 'rsa_drop_median'].median():.4f}")
        m2 = m.assign(exposed=(m.rsa_isolated_median >= RSA_BURIED).astype(int))
        run(m2, "S-h_experimental_isolated_rsa", out, note)
        # 같은 모집단에서 AF RSA를 쓴 값 (비교 기준: 모집단이 달라진 효과를 분리)
        run(m, "S-h_same_population_af_rsa", out, note)
        # R6과 같은 층별 분해
        import math
        for b_, nm in ((1, "노출"), (0, "묻힘")):
            t_ = strata_tables(m2, "is_path")
            try:
                rr = cmh(t_[t_.exposed == b_])
                out[f"S-h_exposed{b_}"] = rr
                note(f"  [S-h] {nm} 층만", fmt("", rr).lstrip(": "))
            except Exception as ex:
                note(f"  [S-h] {nm} 층만", f"{type(ex).__name__}: {ex}")
        e_, b2_ = out.get("S-h_exposed1"), out.get("S-h_exposed0")
        if e_ and b2_ and "OR_MH" in e_ and "OR_MH" in b2_:
            from scipy.stats import norm
            dd = math.log(e_["OR_MH"]) - math.log(b2_["OR_MH"])
            se = (e_["logOR_se"] ** 2 + b2_["logOR_se"] ** 2) ** 0.5
            out["S-h_interaction"] = {"ratio_of_ORs": math.exp(dd),
                                      "ci_low": math.exp(dd - 1.959964 * se),
                                      "ci_high": math.exp(dd + 1.959964 * se),
                                      "p": float(2 * norm.sf(abs(dd / se)))}
            r_ = out["S-h_interaction"]
            note("  [S-h] 노출/묻힘 OR 비 (R6 재검정)",
                 f"{r_['ratio_of_ORs']:.3f} [{r_['ci_low']:.3f}-{r_['ci_high']:.3f}] p {r_['p']:.3g}")

    # ---------------- 탐색적 H2 / H3 ----------------
    note("--- 탐색적 (BH-FDR 집합에서 뺀 분석. 확증이 아니다) ---", "")
    out["exploratory"] = {}
    for mech in ("GOF", "LOF"):
        sub = d[(d.is_path == 0) | (d.mech == mech)]
        note(f"  H2 {mech} 병원성 잔기", int((sub.mech == mech).sum()))
        r = run(sub, f"H2_{mech}", out["exploratory"], note)
    dp = d[d.gene != "PSEN1"]
    for mech in ("GOF", "LOF"):
        sub = dp[(dp.is_path == 0) | (dp.mech == mech)]
        run(sub, f"H2_{mech}_no_PSEN1", out["exploratory"], note)
    # H3: IUIS 표(범주)별로 같은 층화 OR. 설계는 상호작용 항을 적었으나 확인 모형이 수렴하지
    # 않으므로, 탐색적 분석답게 범주별 OR을 따로 낸다. 범주 사이 차이는 검정하지 않는다.
    iu = pd.read_csv(os.path.join(os.path.dirname(os.path.dirname(
        os.path.abspath(__file__))), "data", "iuis_2024_genes.csv"))
    # IUIS csv의 유전자 이름은 IUIS 기호(ADAR1, TMEM173 등)다. HGNC 기호로 옮겨 붙인다
    # (S4에서 고친 것과 같은 문제다).
    gm = pd.read_csv(os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))),
                                  "results", "2026-12-13_gene-mapping-audit",
                                  "gene_mapping.tsv"), sep="\t")
    i2h = {r.iuis_symbol: r.hgnc_symbol for r in gm.itertuples() if isinstance(r.hgnc_symbol, str)}
    cat = {i2h.get(g, g): c for g, c in zip(iu.gene, iu.iuis_category)}
    d3 = d.copy(); d3["cat"] = d3.gene.map(cat)
    note("  H3 범주를 못 붙인 유전자", int(d3.cat.isna().sum() and d3[d3.cat.isna()].gene.nunique()),
         f"잔기 {int(d3.cat.isna().sum())}")
    for c in sorted(d3.cat.dropna().unique()):
        sub = d3[d3.cat == c]
        run(sub, f"H3_{c[:40]}", out["exploratory"], note)

    json.dump(out, open(os.path.join(a.outdir, "s6_results.json"), "w"), indent=1,
              ensure_ascii=False, default=str)
    open(os.path.join(a.outdir, "s6_run_log.txt"), "w").write("\n".join(lines) + "\n")
    print(f"저장: {a.outdir}/s6_results.json, s6_leave_one_gene_out.tsv, s6_run_log.txt")


if __name__ == "__main__":
    sys.exit(main())
