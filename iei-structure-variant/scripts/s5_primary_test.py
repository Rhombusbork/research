#!/usr/bin/env python3
"""2단계 S5: 1차 검정 H1 — 구조 영역 안에서 노출도를 맞추면 병원성 잔기가 결합면에 농축되는가.

환경: micromamba `bioinfo-py` (pandas, statsmodels 0.15.0, scipy).
규칙: iei_stage2-design.md 4절 "통계", 6절 "미리 정해 둔 판정". 설계는 고정이다.

입력
  S1 results/<날짜>_s1-clinvar-panel/iei_residues.tsv     잔기별 병원성/양성 (Y)
  S3 results/<날짜>_s3-residue-interfaces/residue_interfaces.tsv  구조 영역 R + 결합면 (I)
  S4 results/<날짜>_s4-monomer-rsa/monomer_residues.tsv   단량체 RSA (B)

분석 모집단 = R ∩ S4(RSA가 있는 잔기). R 안에 있지만 RSA가 없는 잔기는 제외하고 센다.
  Y = 1  그 잔기에 ClinVar P/LP 레코드가 하나라도 있다 (S1 is_path)
  Y = 0  구조 영역 안의 그 밖의 모든 잔기 (설계 변경 기록 2026-12-13)
  I = 1  iface_protein 또는 iface_na (동종 결합면 제외)
  B = 1  노출 (RSA >= 0.25)

1차 검정: 층 = 유전자 x 노출. Cochran-Mantel-Haenszel 공통 OR, RBG 95% CI, 양측 a=0.05.
확인 모형: logit P(Y=1) = b0 + b1 I + b2 B + u_gene.
대조: 음성(양성만 있는 잔기), 양성(RAG1/RAG2 방향).

사용:
    ~/micromamba/envs/bioinfo-py/bin/python scripts/s5_primary_test.py \
        --s1 results/2026-12-13_s1-clinvar-panel \
        --s3 results/2026-12-13_s3-residue-interfaces \
        --s4 results/2026-12-13_s4-monomer-rsa \
        --outdir results/2026-12-13_s5-primary
"""
import argparse
import json
import os
import sys

import numpy as np
import pandas as pd
from statsmodels.stats.contingency_tables import StratifiedTable

RSA_BURIED = 0.25          # S4와 같은 문턱 (설계 3절)


# ---------------- 입력 ----------------
def build(s1, s3, s4, note):
    r3 = pd.read_csv(os.path.join(s3, "residue_interfaces.tsv"), sep="\t")
    r4 = pd.read_csv(os.path.join(s4, "monomer_residues.tsv"), sep="\t")
    r1 = pd.read_csv(os.path.join(s1, "iei_residues.tsv"), sep="\t")
    note("S3 구조 영역 R 잔기", len(r3), f"{r3.gene.nunique()} 유전자")
    note("S4 RSA 잔기", len(r4), f"{r4.gene.nunique()} 유전자")
    note("S1 ClinVar 잔기", len(r1), f"병원성 {int(r1.is_path.sum())}, 양성만 {int(r1.is_benign_only.sum())}")

    d = r3.merge(r4[["gene", "uniprot", "pos", "aa", "plddt", "rsa", "buried"]],
                 on=["gene", "uniprot", "pos"], how="left")
    lost = d.rsa.isna()
    note("R 중 RSA 없음(제외)", int(lost.sum()),
         f"{d.loc[lost, 'gene'].nunique()} 유전자: " +
         ", ".join(d.loc[lost].gene.value_counts().head(6).index.astype(str)))
    d = d[~lost].copy()

    d = d.merge(r1[["gene", "uniprot", "pos", "ref", "is_path", "is_benign_only",
                    "iei_context_path", "max_stars_path", "mech", "n_path", "n_benign"]],
                on=["gene", "uniprot", "pos"], how="left")
    # 검사: S1 참조 잔기와 S4 AF 잔기가 같은가 (번호 밀림 탐지)
    both = d.ref.notna()
    mm = int((d.loc[both, "ref"] != d.loc[both, "aa"]).sum())
    note("S1 ref vs S4 aa 불일치", mm, "0이어야 한다 (번호 체계 검사)")

    for c in ("is_path", "is_benign_only", "iei_context_path"):
        d[c] = d[c].fillna(0).astype(int)
    d["max_stars_path"] = d.max_stars_path.fillna(-1).astype(int)
    d["mech"] = d.mech.fillna("")
    d["iface"] = ((d.iface_protein == 1) | (d.iface_na == 1)).astype(int)
    d["exposed"] = (d.rsa >= RSA_BURIED).astype(int)
    note("분석 모집단 (R ∩ RSA)", len(d), f"{d.gene.nunique()} 유전자")
    note("  결합면 I=1", int(d.iface.sum()),
         f"단백질 {int((d.iface_protein == 1).sum())}, 핵산 {int((d.iface_na == 1).sum())}, "
         f"동종 {int((d.iface_homo == 1).sum())}")
    note("  노출 B=1", int(d.exposed.sum()), f"묻힘 {int((d.exposed == 0).sum())}")
    note("  병원성 Y=1", int(d.is_path.sum()), f"{d.loc[d.is_path == 1, 'gene'].nunique()} 유전자")
    note("  양성만 잔기", int(d.is_benign_only.sum()))
    return d


# ---------------- CMH ----------------
def strata_tables(d, y, i="iface", by=("gene", "exposed")):
    rows = []
    for key, g in d.groupby(list(by), sort=True, observed=True):
        a = int(((g[i] == 1) & (g[y] == 1)).sum())
        b = int(((g[i] == 1) & (g[y] == 0)).sum())
        c = int(((g[i] == 0) & (g[y] == 1)).sum())
        e = int(((g[i] == 0) & (g[y] == 0)).sum())
        rows.append(dict(zip(by, key if isinstance(key, tuple) else (key,)),
                         a=a, b=b, c=c, d=e, n=a + b + c + e))
    return pd.DataFrame(rows)


def cmh(tab):
    """tab: a,b,c,d 열을 가진 층별 표. 설계 4절의 CMH 공통 OR."""
    use = tab[tab.n > 0]
    # 분자·분모에 모두 0을 주는 층(결합면이 없거나 Y가 없는 층)은 추정에 기여하지 않는다
    contrib = use[((use.a + use.b) > 0) & ((use.c + use.d) > 0)
                  & ((use.a + use.c) > 0) & ((use.b + use.d) > 0)]
    if contrib.empty:
        raise ValueError("기여하는 층이 없다 (네 변 중 하나가 모두 0)")
    arr = np.array([[[r.a, r.b], [r.c, r.d]] for r in contrib.itertuples()]).transpose(1, 2, 0)
    st = StratifiedTable(arr)
    lo, hi = st.oddsratio_pooled_confint()
    out = {
        "n_strata_total": int(len(use)), "n_strata_contributing": int(len(contrib)),
        "a": int(contrib.a.sum()), "b": int(contrib.b.sum()),
        "c": int(contrib.c.sum()), "d": int(contrib.d.sum()),
        "OR_MH": float(st.oddsratio_pooled), "ci_low": float(lo), "ci_high": float(hi),
        "logOR_se": float(st.logodds_pooled_se),
    }
    t = st.test_null_odds(correction=True)          # CMH 검정 (연속성 보정)
    out["cmh_stat"], out["cmh_p"] = float(t.statistic), float(t.pvalue)
    try:
        bd = st.test_equal_odds(adjust=False)       # Breslow-Day 이질성
        out["breslow_day_stat"], out["breslow_day_p"] = float(bd.statistic), float(bd.pvalue)
    except Exception as ex:
        out["breslow_day_stat"], out["breslow_day_p"] = float("nan"), float("nan")
        out["breslow_day_error"] = f"{type(ex).__name__}: {ex}"
    # 보정하지 않은 단순(합산) OR — 층화의 효과를 보기 위한 참고값
    A, B, C, D = out["a"], out["b"], out["c"], out["d"]
    out["OR_crude"] = float((A * D) / (B * C)) if B * C else float("nan")
    return out


def fmt(name, r):
    return (f"{name}: OR_MH {r['OR_MH']:.3f} [95% CI {r['ci_low']:.3f}-{r['ci_high']:.3f}] "
            f"CMH p {r['cmh_p']:.3g} · 단순 OR {r['OR_crude']:.3f} · "
            f"a/b/c/d {r['a']}/{r['b']}/{r['c']}/{r['d']} · "
            f"층 {r['n_strata_contributing']}/{r['n_strata_total']} · "
            f"Breslow-Day p {r['breslow_day_p']:.3g}")


# ---------------- 확인 모형 ----------------
def mixed_model(d, out, note):
    """설계 4절의 확인 모형. 수렴 경고를 삼키지 않고 기록한다 — 수렴하지 않은 적합의 CI는
    그대로 읽을 수 없기 때문이다. 유전자 고정효과 판도 항상 함께 적합해 둘을 비교한다."""
    import warnings

    import statsmodels.formula.api as smf
    from statsmodels.genmod.bayes_mixed_glm import BinomialBayesMixedGLM
    dd = d[["is_path", "iface", "exposed", "gene"]].copy()

    def ci(b, se):
        return float(np.exp(b - 1.959964 * se)), float(np.exp(b + 1.959964 * se))

    out["mixed"] = {}
    with warnings.catch_warnings(record=True) as w:
        warnings.simplefilter("always")
        try:
            m = BinomialBayesMixedGLM.from_formula(
                "is_path ~ iface + exposed", {"g": "0 + C(gene)"}, dd).fit_vb(verbose=False)
            k = list(m.model.exog_names).index("iface")
            b_, se = float(m.fe_mean[k]), float(m.fe_sd[k])
            lo, hi = ci(b_, se)
            out["mixed"]["random_intercept"] = {
                "engine": "BinomialBayesMixedGLM.fit_vb", "beta_iface": b_, "se": se,
                "exp_beta": float(np.exp(b_)), "ci_low": lo, "ci_high": hi,
                "warnings": [str(x.message) for x in w]}
        except Exception as ex:
            out["mixed"]["random_intercept"] = {"error": f"{type(ex).__name__}: {ex}"}
    with warnings.catch_warnings(record=True) as w:
        warnings.simplefilter("always")
        try:
            f = smf.logit("is_path ~ iface + exposed + C(gene)", data=dd).fit(disp=False)
            b_, se = float(f.params["iface"]), float(f.bse["iface"])
            lo, hi = ci(b_, se)
            out["mixed"]["gene_fixed_effects"] = {
                "engine": "logit + C(gene)", "beta_iface": b_, "se": se,
                "exp_beta": float(np.exp(b_)), "ci_low": lo, "ci_high": hi,
                "p": float(f.pvalues["iface"]), "converged": bool(f.mle_retvals["converged"]),
                "warnings": [str(x.message) for x in w]}
        except Exception as ex:
            out["mixed"]["gene_fixed_effects"] = {"error": f"{type(ex).__name__}: {ex}"}
    for k_, r in out["mixed"].items():
        if "error" in r:
            note(f"확인 모형 [{k_}]", r["error"]); continue
        wn = r.get("warnings", [])
        note(f"확인 모형 [{k_}] exp(b1)", f"{r['exp_beta']:.3f}",
             f"[{r['ci_low']:.3f}-{r['ci_high']:.3f}]" +
             (f" · 경고: {'; '.join(wn)}" if wn else " · 경고 없음"))


# ---------------- main ----------------
def main():
    ap = argparse.ArgumentParser()
    for k in ("s1", "s3", "s4", "outdir"):
        ap.add_argument(f"--{k}", required=True)
    ap.add_argument("--rag", help="1단계 residue_contacts.tsv (양성 대조, 오솔로그 기반)")
    a = ap.parse_args()
    a_s1, a_s4, a_rag = a.s1, a.s4, a.rag
    os.makedirs(a.outdir, exist_ok=True)
    lines = []

    def note(label, value, extra=""):
        s = f"{label}: {value}" + (f"  ({extra})" if extra else "")
        print(s, flush=True); lines.append(s)

    d = build(a.s1, a.s3, a.s4, note)
    d.to_csv(os.path.join(a.outdir, "analysis_residues.tsv"), sep="\t", index=False)
    out = {}

    # --- 1차 검정 H1 (한 번만) ---
    t = strata_tables(d, "is_path")
    t.to_csv(os.path.join(a.outdir, "h1_strata.tsv"), sep="\t", index=False)
    out["h1"] = cmh(t)
    note("[1차 H1]", fmt("병원성 vs 그 밖", out["h1"]))

    # 층별 참고: 노출 층·묻힘 층을 따로 (층화 안에서 어디가 정보원인가)
    for b_, nm in ((1, "노출 층만"), (0, "묻힘 층만")):
        sub = t[t.exposed == b_]
        try:
            out[f"h1_exposed{b_}"] = cmh(sub)
            note(f"  [참고] {nm}", fmt("", out[f"h1_exposed{b_}"]).lstrip(": "))
        except Exception as ex:
            note(f"  [참고] {nm}", f"계산 불가 ({type(ex).__name__})")

    # --- 음성 대조: 양성만 있는 잔기 ---
    t_neg = strata_tables(d, "is_benign_only")
    out["neg_control"] = cmh(t_neg)
    note("[음성 대조] 양성만 잔기 vs 그 밖", fmt("", out["neg_control"]).lstrip(": "))
    # 병원성 잔기를 비교군에서 뺀 판 (참고)
    dn = d[(d.is_path == 0) | (d.is_benign_only == 1)]
    out["neg_control_nopath"] = cmh(strata_tables(dn, "is_benign_only"))
    note("  [참고] 병원성 잔기를 뺀 비교군", fmt("", out["neg_control_nopath"]).lstrip(": "))

    # --- 양성 대조: RAG1/RAG2 ---
    # 1차 틀로는 돌릴 수 없다: S2 규칙이 오솔로그를 뺐고, 인간 RAG1 구조가 PDB에 없다.
    # 그래서 1단계가 마우스 RAG 복합체에서 계산해 인간 번호로 옮긴 결과를 그대로 쓴다.
    # 이것은 1차 결과가 아니라 S-e(오솔로그 포함)에 해당하는 대조다.
    out["pos_control"] = {"note": "오솔로그(마우스) 구조 기반. 1차 결합면 정의와 자료가 다르다"}
    for g in ("RAG1", "RAG2"):
        sub = d[d.gene == g]
        out["pos_control"][f"{g}_in_primary"] = {
            "n_res": int(len(sub)), "n_path": int(sub.is_path.sum()),
            "n_iface": int(sub.iface.sum())}
        note(f"[양성 대조] {g} (1차 자료)",
             f"R∩RSA 잔기 {len(sub)}, 병원성 {int(sub.is_path.sum())}, 결합면 {int(sub.iface.sum())}")
    if a_rag and os.path.exists(a_rag):
        rc = pd.read_csv(a_rag, sep="\t")
        r4 = pd.read_csv(os.path.join(a_s4, "monomer_residues.tsv"), sep="\t")
        r1 = pd.read_csv(os.path.join(a_s1, "iei_residues.tsv"), sep="\t")
        rg = rc[rc.covered_any == 1][["gene", "pos", "iface_any", "dna_any"]].merge(
            r4[["gene", "pos", "rsa"]], on=["gene", "pos"], how="inner").merge(
            r1[["gene", "pos", "is_path"]], on=["gene", "pos"], how="left")
        rg["is_path"] = rg.is_path.fillna(0).astype(int)
        rg["iface"] = ((rg.iface_any == 1) | (rg.dna_any == 1)).astype(int)
        rg["exposed"] = (rg.rsa >= RSA_BURIED).astype(int)
        for lab, sub in [("RAG1+RAG2", rg)] + [(g, rg[rg.gene == g]) for g in ("RAG1", "RAG2")]:
            tt = strata_tables(sub, "is_path")
            row = {"n_res": int(len(sub)), "n_path": int(sub.is_path.sum()),
                   "n_iface": int(sub.iface.sum()),
                   "strata": tt[["gene", "exposed", "a", "b", "c", "d"]].to_dict("records")}
            try:
                row.update(cmh(tt))
                msg = fmt("", row).lstrip(": ")
            except Exception as ex:
                row["error"] = f"{type(ex).__name__}: {ex}"
                msg = row["error"]
            out["pos_control"][f"{lab}_ortholog"] = row
            note(f"[양성 대조·오솔로그] {lab}",
                 f"잔기 {row['n_res']}, 병원성 {row['n_path']}, 결합면 {row['n_iface']} · {msg}")
    else:
        note("[양성 대조·오솔로그]", "1단계 RAG 접촉 파일이 없어 건너뜀")

    # --- 사후: 병원성 vs 양성만 (ClinVar 기록이 있는 잔기로 한정) ---
    # 설계 4절에 없는 분석이다. 1차 검정과 음성 대조가 서로 반대 방향으로 나와
    # 두 군을 직접 대비해 둘 필요가 생겼다. 사후임을 그대로 표시한다.
    dc = d[(d.is_path == 1) | (d.is_benign_only == 1)]
    out["posthoc_path_vs_benign"] = {}
    try:
        out["posthoc_path_vs_benign"] = cmh(strata_tables(dc, "is_path"))
        note("[사후] 병원성 vs 양성만 (ClinVar 기록 잔기만)",
             fmt("", out["posthoc_path_vs_benign"]).lstrip(": "))
    except Exception as ex:
        note("[사후] 병원성 vs 양성만", f"{type(ex).__name__}: {ex}")

    # --- 확인 모형 ---
    mixed_model(d, out, note)

    # --- 사전 판정 (설계 6절) ---
    h1, ng = out["h1"], out["neg_control"]
    if h1["ci_low"] > 1:
        if ng["ci_low"] <= 1 <= ng["ci_high"]:
            v = "설계 6절 1행: H1 지지 (OR>1, CI 하한>1, 음성 대조 OR ~ 1)"
        elif ng["ci_low"] > 1:
            v = "설계 6절 3행: 음성 대조도 결합면에 농축 → 편향. 결론 보류, 원인 확인"
        else:
            v = ("설계 6절에 없는 결과: H1은 1행 조건(OR>1, CI 하한>1)을 채웠으나 "
                 f"음성 대조가 반대 방향으로 1을 벗어났다 (OR {ng['OR_MH']:.3f} "
                 f"[{ng['ci_low']:.3f}-{ng['ci_high']:.3f}]). 3행의 편향 징후(음성 대조도 농축)는 "
                 "아니다. 사전 판정으로 자동 결론을 내지 않고 report에 근거를 들어 적는다")
    elif h1["ci_high"] < 1:
        v = ("설계 6절에 없는 결과: 병원성 잔기가 결합면에서 오히려 고갈 "
             f"(OR {h1['OR_MH']:.3f} [{h1['ci_low']:.3f}-{h1['ci_high']:.3f}])")
    else:
        v = "설계 6절 2행: H1 지지 안 됨 (CI가 1을 포함) → 구조적 특이성은 대부분 위치 효과"
    out["verdict"] = v
    note("[사전 판정]", v)

    json.dump(out, open(os.path.join(a.outdir, "h1_results.json"), "w"), indent=1, ensure_ascii=False)
    open(os.path.join(a.outdir, "run_log.txt"), "w").write("\n".join(lines) + "\n")
    print(f"저장: {a.outdir}/analysis_residues.tsv, h1_strata.tsv, h1_results.json, run_log.txt")


if __name__ == "__main__":
    sys.exit(main())
