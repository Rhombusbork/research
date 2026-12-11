#!/usr/bin/env python3
"""다중화 측정이 CPIC G6PD 등급 구조를 구분하는가.

질문: WHO는 2022년 권고(2024 공표, PMID 39070600)로 **class II와 III를 합쳤다** —
두 class를 가르던 활성 10% 문턱을 개인 간 변이가 넘나들고 임상 양상이 같다는 이유다.
CPIC는 아직 둘을 따로 둔다(`II/Deficient`, `III/Deficient`).
Geck 2026(Genome Biol)은 자기 점수를 **새 WHO class**와 대조했고 CPIC 등급과는 대조하지 않았다.

그래서 CPIC 등급을 집단으로 놓고 Geck의 점수가 그 구조를 구분하는지 검정한다.
구분하지 못하면 WHO의 병합을 독립 측정이 뒷받침하는 것이고, CPIC가 유지하는 구분은
측정 근거가 없다. 구분하면 CPIC 구분이 측정으로 지지된다. 둘 다 결과다.

검정: Kruskal-Wallis(세 집단) → 쌍별 Mann-Whitney U, Holm 보정.
효과 크기는 rank-biserial correlation. 정규성을 가정하지 않는다(점수 분포가 0 근처에 몰린다).

입력: g6pd_dms_overlap.py가 만든 병합표.
실행:
  .venv/bin/python studies/00_debates/work/scripts/g6pd_class_separation.py \
      studies/00_debates/work/results/2026-12-11_g6pd-cpic-overlap/g6pd_cpic_dms_merged.tsv
"""
import csv
import itertools
import statistics
import sys

from scipy import stats

AXES = [("activity_yeast", "활성(yeast growth)"), ("abundance_vampseq", "발현(VAMP-seq)")]
ORDER = ["I/Deficient with CNSHA", "II/Deficient", "III/Deficient", "IV/Normal"]


def rank_biserial(x, y):
    """Mann-Whitney U에서 유도하는 효과 크기. +1이면 x가 전부 크다."""
    u = stats.mannwhitneyu(x, y, alternative="two-sided").statistic
    return 2 * u / (len(x) * len(y)) - 1


def main(path):
    rows = list(csv.DictReader(open(path), delimiter="\t"))
    print(f"입력: {path}  ({len(rows)}행)\n")

    for col, label in AXES:
        groups = {}
        for g in ORDER:
            vals = [float(r[col]) for r in rows
                    if r["clinicalfunctionalstatus"] == g and r[col] not in ("", "None")]
            if vals:
                groups[g] = vals

        print(f"=== 축: {label}")
        print(f"{'등급':<26}{'n':>5}{'중위':>9}{'IQR':>18}{'최소':>9}{'최대':>9}")
        for g, v in groups.items():
            q1, q3 = statistics.quantiles(v, n=4)[0], statistics.quantiles(v, n=4)[2]
            print(f"{g:<26}{len(v):>5}{statistics.median(v):>9.3f}"
                  f"{f'[{q1:.3f}, {q3:.3f}]':>18}{min(v):>9.3f}{max(v):>9.3f}")

        # 결핍 세 class만으로 Kruskal-Wallis (IV/Normal은 n이 작아 따로 본다)
        defic = {g: v for g, v in groups.items() if g != "IV/Normal"}
        if len(defic) >= 3:
            h, p = stats.kruskal(*defic.values())
            k, n = len(defic), sum(len(v) for v in defic.values())
            eps2 = (h - k + 1) / (n - k)  # epsilon-squared
            print(f"\n  Kruskal-Wallis (결핍 {k}집단, n={n}): H={h:.3f}, p={p:.4g}, "
                  f"epsilon^2={eps2:.4f}")

        # 쌍별 검정 + Holm 보정
        pairs = list(itertools.combinations(groups.keys(), 2))
        raw = []
        for a, b in pairs:
            u = stats.mannwhitneyu(groups[a], groups[b], alternative="two-sided")
            raw.append((a, b, u.pvalue, rank_biserial(groups[a], groups[b]),
                        len(groups[a]), len(groups[b])))
        # Holm: p 오름차순으로 (m - i) 배
        m = len(raw)
        order = sorted(range(m), key=lambda i: raw[i][2])
        holm, running = [None] * m, 0.0
        for rank, i in enumerate(order):
            adj = min(1.0, raw[i][2] * (m - rank))
            running = max(running, adj)
            holm[i] = running

        print(f"\n  쌍별 Mann-Whitney U (양측), Holm 보정 {m}개 비교")
        print(f"  {'비교':<46}{'n1,n2':>10}{'p':>11}{'p(Holm)':>11}{'효과(rb)':>11}")
        for (a, b, p, rb, n1, n2), ph in zip(raw, holm):
            star = " *" if ph < 0.05 else ""
            print(f"  {a.split('/')[0]} vs {b.split('/')[0]:<40}"
                  f"{f'{n1},{n2}':>10}{p:>11.4g}{ph:>11.4g}{rb:>11.3f}{star}")
        print("  * = Holm 보정 후 p<0.05. rb = rank-biserial correlation\n")

    print("읽는 법: II vs III가 유의하지 않으면, 2024 WHO가 두 class를 합친 결정을")
    print("독립 측정이 뒷받침하는 것이고 CPIC가 유지하는 구분은 측정 근거가 없다.")
    return 0


if __name__ == "__main__":
    if len(sys.argv) != 2:
        print(__doc__)
        sys.exit(2)
    sys.exit(main(sys.argv[1]))
