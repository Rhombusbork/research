#!/usr/bin/env python3
"""S9-b: 집단 미스센스(gnomAD)도 결합면에서 고갈되는가 — 음성 대조의 정체를 가른다.

규칙: results/2026-12-14_s9-gnomad/RULES.md (받기 전에 고정). 장치는 H1과 같다
(s5_primary_test.strata_tables / cmh, 층 = 유전자 × 노출도).

사용:
  python scripts/s9_constraint_test.py --s5 results/2026-12-13_s5-primary \
      --s9 results/2026-12-14_s9-gnomad --outdir results/2026-12-14_s9-gnomad
"""
import argparse, json, os, sys

import numpy as np
import pandas as pd

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from s5_primary_test import cmh, fmt, strata_tables            # noqa: E402

LAYERS = [("ac1", "AC >= 1 (주 분석)", lambda d: d.ac >= 1),
          ("af1e5", "AF >= 1e-5 (민감도 1)", lambda d: d.af >= 1e-5),
          ("af1e4", "AF >= 1e-4 (민감도 2)", lambda d: d.af >= 1e-4)]
N_BOOT = 2000
SEED = 20261214


def gene_bootstrap(d, y, n=N_BOOT, seed=SEED):
    """R7과 같은 유전자 군집 부트스트랩 — 유전자를 복원추출해 CI를 낸다."""
    rng = np.random.default_rng(seed)
    genes = d.gene.unique()
    by_gene = {g: sub for g, sub in d.groupby("gene", observed=True)}
    ors, fails = [], 0
    for _ in range(n):
        pick = rng.choice(genes, size=len(genes), replace=True)
        rep = pd.concat([by_gene[g].assign(gene=f"{g}__{k}") for k, g in enumerate(pick)],
                        ignore_index=True)
        try:
            ors.append(cmh(strata_tables(rep, y))["OR_MH"])
        except ValueError:
            fails += 1
    ors = np.array(ors)
    return {"n_boot": int(len(ors)), "n_failed": int(fails),
            "ci_low": float(np.percentile(ors, 2.5)), "ci_high": float(np.percentile(ors, 97.5)),
            "median": float(np.median(ors)), "p_ge_1": float((ors >= 1).mean())}


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--s5", required=True)
    ap.add_argument("--s9", required=True)
    ap.add_argument("--outdir", required=True)
    ap.add_argument("--no-bootstrap", action="store_true")
    a = ap.parse_args()
    os.makedirs(a.outdir, exist_ok=True)
    lines, out = [], {}

    def note(label, value, extra=""):
        lines.append(f"{label}: {value}" + (f"  ({extra})" if extra else ""))
        print(lines[-1], flush=True)

    res = pd.read_csv(os.path.join(a.s5, "analysis_residues.tsv"), sep="\t")
    var = pd.read_csv(os.path.join(a.s9, "gnomad_variants.tsv"), sep="\t")
    src = json.load(open(os.path.join(a.s9, "gnomad_source.json")))
    note("분석 잔기 (H1과 같은 모집단)", len(res), f"{res.gene.nunique()} 유전자")
    note("gnomAD 매핑 미스센스", len(var), f"{var.gene.nunique()} 유전자")
    tot = src.get("totals", {})
    if tot:
        note("  원자료 미스센스 / 매핑 / 버림", f"{tot.get('n_raw')} / {tot.get('n_kept')} / {tot.get('n_dropped')}",
             "버림이 매핑의 20%를 넘으면 결론을 쓰지 않는다 (RULES §5)")
        out["source_totals"] = tot
    errs = {g: v["error"] for g, v in src.get("genes", {}).items() if "error" in v}
    note("  조회 실패 유전자", len(errs), ", ".join(sorted(errs)[:8]))
    out["genes_failed"] = errs

    # 참조 아미노산 정합 재검사 (S1 ref vs S4 aa 검사와 같은 취지)
    chk = var.merge(res[["gene", "pos", "aa"]], on=["gene", "pos"], how="inner")
    mism = int((chk.ref_aa != chk.aa).sum())
    note("잔기표와 참조 아미노산 불일치", mism, f"{len(chk)}건 중 — 0이어야 한다")
    out["ref_mismatch"] = {"n_mismatch": mism, "n_checked": int(len(chk))}

    rows = []
    for key, label, cond in LAYERS:
        hit = var[cond(var)]
        touched = set(zip(hit.gene, hit.pos))
        d = res.copy()
        d["y"] = [1 if (g, p) in touched else 0 for g, p in zip(d.gene, d.pos)]
        tab = strata_tables(d, "y")
        tab.to_csv(os.path.join(a.outdir, f"s9_strata_{key}.tsv"), sep="\t", index=False)
        r = cmh(tab)
        r["n_variants"] = int(len(hit))
        r["n_residues_with_variant"] = int(d.y.sum())
        r["pct_iface_with_variant"] = float(d.loc[d.iface == 1, "y"].mean())
        r["pct_noniface_with_variant"] = float(d.loc[d.iface == 0, "y"].mean())
        if not a.no_bootstrap:
            r["gene_bootstrap"] = gene_bootstrap(d, "y")
        out[key] = r
        note(fmt(label, r), "")
        if "gene_bootstrap" in r:
            b = r["gene_bootstrap"]
            note(f"  유전자 군집 부트스트랩 ({b['n_boot']}회)",
                 f"[{b['ci_low']:.3f}-{b['ci_high']:.3f}] 중앙값 {b['median']:.3f}",
                 f"OR >= 1 비율 {b['p_ge_1']:.4f}")
        rows.append({"layer": key, "label": label, "OR_MH": r["OR_MH"], "ci_low": r["ci_low"],
                     "ci_high": r["ci_high"], "cmh_p": r["cmh_p"], "a": r["a"], "b": r["b"],
                     "c": r["c"], "d": r["d"], "n_variants": r["n_variants"],
                     "boot_ci_low": r.get("gene_bootstrap", {}).get("ci_low"),
                     "boot_ci_high": r.get("gene_bootstrap", {}).get("ci_high")})
    pd.DataFrame(rows).to_csv(os.path.join(a.outdir, "s9_results.tsv"), sep="\t", index=False)

    # 판정 — RULES §0·§5. 방향이 엇갈리면 판정하지 않는다
    def direction(r):
        lo, hi = r["ci_low"], r["ci_high"]
        if not (np.isfinite(lo) and np.isfinite(hi)):
            return "판정 불가(CI 없음)"          # 층이 degenerate (네 변 중 하나가 0)
        return "고갈" if hi < 1 else "농축" if lo > 1 else "구별 못함"

    dirs = {k: direction(out[k]) for k, _, _ in LAYERS}
    out["directions"] = dirs
    note("\n층별 방향", ", ".join(f"{k} {v}" for k, v in dirs.items()))
    if any(v.startswith("판정 불가") for v in dirs.values()):
        note("판정", "내리지 않는다 — CI를 낼 수 없는 층이 있다 (층이 degenerate)")
        out["verdict"] = "판정 불가"
    elif len(set(dirs.values())) > 1:
        note("판정", "내리지 않는다 — 층 사이 방향이 다르다 (RULES §5)")
        out["verdict"] = "방향 불일치, 판정 보류"
    elif dirs["ac1"] == "고갈":
        note("판정", "집단 미스센스도 결합면에서 고갈된다 → 음성 대조 0.738은 구조적 제약으로 설명된다")
        out["verdict"] = "제약"
    elif dirs["ac1"] == "구별 못함":
        note("판정", "집단 미스센스에서는 고갈이 재현되지 않는다 → 음성 대조는 확인 편향 쪽이 남는다")
        out["verdict"] = "재현 안 됨"
    else:
        note("판정", "집단 미스센스가 결합면에 농축된다 — 설계가 예상하지 않은 방향이다")
        out["verdict"] = "예상 밖(농축)"
    note("교란(RULES §4)", "염기 수준 돌연변이율·커버리지 차이는 분리하지 못한다. 이 결과만으로 제약의 크기를 주장하지 않는다")

    json.dump(out, open(os.path.join(a.outdir, "s9_results.json"), "w"), ensure_ascii=False, indent=1)
    open(os.path.join(a.outdir, "s9_run_log.txt"), "w", encoding="utf-8").write("\n".join(lines) + "\n")
    return 0


if __name__ == "__main__":
    sys.exit(main())
