#!/usr/bin/env python3
"""S7 결론 확정용 사후 확인 R7–R9 (2026-12-13). 1차 정의는 바꾸지 않는다.

R7 유전자 군집 부트스트랩: CMH는 잔기를 독립으로 본다. 같은 유전자 안 잔기는 독립이 아니다
   (변이가 핫스팟에 몰린다). 유전자를 복원추출해 공통 OR과 R6(노출/묻힘 OR 비)의 CI를 다시 낸다.
   수렴하지 않은 확인 모형 두 판의 CI를 대신한다.
R8 절대 크기: MH 위험차(층 안 병원성 비율 차이)와 결합면 여부의 우도비(LR).
   ACMG 베이즈 틀(Tavtigian 2018)의 supporting 한 단계(odds of pathogenicity 2.08)와 비교한다.
R9 이질성 기술: 정보가 있는 유전자별 OR의 분포.

    python s7_close.py --s5 results/2026-12-13_s5-primary \
        --exp-rsa results/2026-12-13_s8-experimental-rsa --outdir results/2026-12-13_s5-primary
"""
import argparse
import json
import os
import sys

import numpy as np
import pandas as pd

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from s5_primary_test import RSA_BURIED, cmh, strata_tables   # noqa: E402

B_REPS, SEED = 2000, 20261213


def mh(t):
    """층 표(a,b,c,d,n)에서 MH 공통 OR. 기여 없는 층은 분자·분모 0."""
    n = t.n.to_numpy(float)
    num = (t.a * t.d).to_numpy(float) / n
    den = (t.b * t.c).to_numpy(float) / n
    return num.sum() / den.sum() if den.sum() > 0 else np.nan


def gene_boot(tab, rng):
    """tab: gene, exposed, a,b,c,d,n. 유전자 복원추출로 H1 OR과 노출/묻힘 OR 비 분포."""
    tab = tab[tab.n > 0]
    genes = tab.gene.unique()
    # 유전자별로 (노출층 분자·분모, 묻힘층 분자·분모) 를 미리 합쳐 둔다
    t = tab.assign(num=tab.a * tab.d / tab.n, den=tab.b * tab.c / tab.n)
    g = t.pivot_table(index="gene", columns="exposed", values=["num", "den"],
                      aggfunc="sum", fill_value=0.0).reindex(genes, fill_value=0.0)
    num1, den1 = g[("num", 1)].to_numpy(), g[("den", 1)].to_numpy()
    num0, den0 = g[("num", 0)].to_numpy(), g[("den", 0)].to_numpy()
    idx = rng.integers(0, len(genes), size=(B_REPS, len(genes)))
    w = np.apply_along_axis(np.bincount, 1, idx, minlength=len(genes))   # 유전자별 뽑힌 횟수
    n1, d1, n0, d0 = w @ num1, w @ den1, w @ num0, w @ den0
    or_all = (n1 + n0) / (d1 + d0)
    ratio = (n1 / d1) / (n0 / d0)
    return or_all, ratio, len(genes)


def pct(x):
    x = x[np.isfinite(x)]
    return float(np.percentile(x, 2.5)), float(np.percentile(x, 97.5)), int(len(x))


def mh_rd(t):
    """MH 위험차: 층 안 P(병원성|결합면) − P(병원성|비결합면). 가중치 n1·n0/n."""
    t = t[(t.a + t.b > 0) & (t.c + t.d > 0)]
    n1, n0, n = (t.a + t.b).astype(float), (t.c + t.d).astype(float), t.n.astype(float)
    return float(((t.a * n0 - t.c * n1) / n).sum() / (n1 * n0 / n).sum())


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--s5", required=True)
    ap.add_argument("--exp-rsa", required=True)
    ap.add_argument("--outdir", required=True)
    a = ap.parse_args()
    rng = np.random.default_rng(SEED)
    lines, out = [], {"bootstrap_reps": B_REPS, "seed": SEED}

    def note(*xs):
        s = " ".join(str(x) for x in xs)
        print(s); lines.append(s)

    d = pd.read_csv(os.path.join(a.s5, "analysis_residues.tsv"), sep="\t")
    tab = strata_tables(d, "is_path")
    ref = cmh(tab)
    note(f"기준 H1 (재계산 확인): OR_MH {ref['OR_MH']:.3f}, a/b/c/d {ref['a']}/{ref['b']}/{ref['c']}/{ref['d']}")

    # ---------- R7 ----------
    or_b, ratio_b, ng = gene_boot(tab, rng)
    lo, hi, k = pct(or_b)
    r_lo, r_hi, rk = pct(ratio_b)
    out["R7_gene_bootstrap_h1"] = {"point": ref["OR_MH"], "ci_low": lo, "ci_high": hi,
                                   "n_genes": ng, "finite_reps": k,
                                   "frac_reps_le_1": float((or_b[np.isfinite(or_b)] <= 1).mean())}
    note(f"[R7] H1 유전자 부트스트랩 ({ng}유전자, {k}회): {ref['OR_MH']:.3f} [{lo:.3f}-{hi:.3f}]",
         f"· OR≤1 비율 {out['R7_gene_bootstrap_h1']['frac_reps_le_1']:.4f}",
         f"(RBG {ref['ci_low']:.3f}-{ref['ci_high']:.3f})")
    e_, b_ = cmh(tab[tab.exposed == 1]), cmh(tab[tab.exposed == 0])
    rp = e_["OR_MH"] / b_["OR_MH"]
    out["R7_gene_bootstrap_R6_af"] = {"point": rp, "ci_low": r_lo, "ci_high": r_hi, "finite_reps": rk,
                                      "frac_reps_le_1": float((ratio_b[np.isfinite(ratio_b)] <= 1).mean())}
    note(f"[R7] R6 (AF RSA) 유전자 부트스트랩: {rp:.3f} [{r_lo:.3f}-{r_hi:.3f}]",
         f"· 비≤1 비율 {out['R7_gene_bootstrap_R6_af']['frac_reps_le_1']:.4f}")

    er = pd.read_csv(os.path.join(a.exp_rsa, "experimental_rsa.tsv"), sep="\t")
    m = d.merge(er, on=["gene", "uniprot", "pos"], how="inner")
    m = m.assign(exposed=(m.rsa_isolated_median >= RSA_BURIED).astype(int))
    tm = strata_tables(m, "is_path")
    em, bm = cmh(tm[tm.exposed == 1]), cmh(tm[tm.exposed == 0])
    rpm = em["OR_MH"] / bm["OR_MH"]
    _, ratio_m, _ = gene_boot(tm, rng)
    m_lo, m_hi, mk = pct(ratio_m)
    out["R7_gene_bootstrap_R6_exp"] = {"point": rpm, "ci_low": m_lo, "ci_high": m_hi, "finite_reps": mk,
                                       "frac_reps_le_1": float((ratio_m[np.isfinite(ratio_m)] <= 1).mean())}
    note(f"[R7] R6 (실험 RSA, S-h) 유전자 부트스트랩: {rpm:.3f} [{m_lo:.3f}-{m_hi:.3f}]",
         f"· 비≤1 비율 {out['R7_gene_bootstrap_R6_exp']['frac_reps_le_1']:.4f}")

    # ---------- R8 ----------
    # 단순 합산은 유전자에 교란된다(병원성이 없는 층이 분모를 키운다). 기여하는 층만 쓴다.
    def contrib(t_):
        return t_[(t_.a + t_.c > 0) & (t_.a + t_.b > 0) & (t_.c + t_.d > 0) & (t_.b + t_.d > 0)]
    r8 = {}
    for lab, t_ in (("all", tab), ("exposed", tab[tab.exposed == 1]), ("buried", tab[tab.exposed == 0])):
        t_ = contrib(t_)
        A, B, C, D = t_.a.sum(), t_.b.sum(), t_.c.sum(), t_.d.sum()
        p1, p0 = A / (A + B), C / (C + D)
        lr = (A / (A + C)) / (B / (B + D))          # P(결합면|병원성) / P(결합면|그 밖)
        r8[lab] = {"n_strata": int(len(t_)), "p_path_iface": float(p1), "p_path_noniface": float(p0),
                   "rd_mh": mh_rd(t_), "lr_iface_pooled_contrib": float(lr)}
        note(f"[R8] {lab} (기여 층 {len(t_)}): P(병원성|결합면) {p1:.4f} · P(병원성|비결합면) {p0:.4f}",
             f"· MH 위험차 {r8[lab]['rd_mh']*100:.2f}%p · 결합면 LR(기여 층 합산) {lr:.3f}")
    # 병원성 vs 양성만 (사후 대비, ClinVar 기록 잔기 안): 임상 근거 틀에 더 가까운 비교
    pb = d[(d.is_path == 1) | (d.is_benign_only == 1)]
    tb = strata_tables(pb, "is_path")
    pbr = cmh(tb)
    or_pb, _, _ = gene_boot(tb, rng)
    pb_lo, pb_hi, pbk = pct(or_pb)
    r8["path_vs_benign"] = {"point": pbr["OR_MH"], "rbg": [pbr["ci_low"], pbr["ci_high"]],
                            "gene_boot": [pb_lo, pb_hi], "finite_reps": pbk,
                            "frac_reps_ge_2.08": float((or_pb[np.isfinite(or_pb)] >= 2.08).mean())}
    note(f"[R8] 병원성 vs 양성만: {pbr['OR_MH']:.3f} · RBG [{pbr['ci_low']:.3f}-{pbr['ci_high']:.3f}]",
         f"· 유전자 부트스트랩 [{pb_lo:.3f}-{pb_hi:.3f}] · ≥2.08 비율 {r8['path_vs_benign']['frac_reps_ge_2.08']:.3f}")
    r8["h1_boot_frac_ge_2.08"] = float((or_b[np.isfinite(or_b)] >= 2.08).mean())
    note(f"[R8] H1 부트스트랩에서 OR ≥ 2.08 비율 {r8['h1_boot_frac_ge_2.08']:.4f}")
    r8["acmg_supporting_odds"] = 2.08
    out["R8_absolute"] = r8

    # ---------- R9 ----------
    rows = []
    for gname, g in tab.groupby("gene"):
        npath = int((g.a + g.c).sum())
        if npath < 10 or (g.a + g.b).sum() == 0 or (g.c + g.d).sum() == 0:
            continue
        num, den = (g.a * g.d / g.n).sum(), (g.b * g.c / g.n).sum()
        rows.append({"gene": gname, "n_path": npath, "a": int(g.a.sum()), "c": int(g.c.sum()),
                     "or_gene": (num / den) if den > 0 else np.inf if num > 0 else np.nan})
    pg = pd.DataFrame(rows)
    fin = pg[np.isfinite(pg.or_gene.astype(float))]
    r9 = {"n_genes_informative": int(len(pg)),
          "n_or_gt1": int((pg.or_gene > 1).sum()), "n_or_lt1": int((pg.or_gene < 1).sum()),
          "n_or_eq1_or_undefined": int(len(pg) - (pg.or_gene > 1).sum() - (pg.or_gene < 1).sum()),
          "median_or_finite": float(fin.or_gene.median()),
          "iqr_or_finite": [float(fin.or_gene.quantile(.25)), float(fin.or_gene.quantile(.75))],
          "n_genes_zero_iface_path": int((pg.a == 0).sum())}
    out["R9_per_gene"] = r9
    note(f"[R9] 병원성 잔기 ≥10이고 결합면·비결합면이 다 있는 유전자 {r9['n_genes_informative']}개:",
         f"OR>1 {r9['n_or_gt1']} · OR<1 {r9['n_or_lt1']} · 그 밖 {r9['n_or_eq1_or_undefined']}",
         f"· 유한 OR 중앙값 {r9['median_or_finite']:.3f} (IQR {r9['iqr_or_finite'][0]:.3f}-{r9['iqr_or_finite'][1]:.3f})",
         f"· 결합면 병원성 0개 유전자 {r9['n_genes_zero_iface_path']}")
    pg.sort_values("n_path", ascending=False).to_csv(
        os.path.join(a.outdir, "s7_close_per_gene.tsv"), sep="\t", index=False)

    with open(os.path.join(a.outdir, "s7_close.json"), "w", encoding="utf-8") as f:
        json.dump(out, f, ensure_ascii=False, indent=1)
    with open(os.path.join(a.outdir, "s7_close_log.txt"), "w", encoding="utf-8") as f:
        f.write("\n".join(lines) + "\n")
    print("저장: s7_close.json, s7_close_log.txt, s7_close_per_gene.tsv")


if __name__ == "__main__":
    sys.exit(main())
