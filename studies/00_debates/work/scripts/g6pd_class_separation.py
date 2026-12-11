#!/usr/bin/env python3
"""다중화 측정이 CPIC G6PD 등급 구조를 구분하는가.

질문: WHO는 2022년 권고(2024 공표, PMID 39070600)로 **class II와 III를 합쳤다** —
두 class를 가르던 활성 10% 문턱을 개인 간 변이가 넘나들고 임상 양상이 같다는 이유다.
CPIC는 아직 둘을 따로 둔다(`II/Deficient`, `III/Deficient`).
Geck 2026(Genome Biol)은 자기 점수를 **새 WHO class**와 대조했고 CPIC 등급과는 대조하지 않았다.

그래서 CPIC 등급을 집단으로 놓고 Geck의 점수가 그 구조를 구분하는지 검정한다.

검정 설계 (2026-12-11 reviewer 검토 반영):
  · Kruskal-Wallis를 **4집단 전체**와 **결핍 3집단** 둘 다 보고한다.
    (이전 판은 3집단만 돌리면서 쌍별은 4집단 6쌍을 돌려, 유일하게 살아남은 쌍(I vs IV)이
     옴니버스가 다루지 않은 쌍이었다 — 게이트키핑이 성립하지 않았다.)
  · 효과 크기는 **eta^2_H = (H-k+1)/(n-k)** 와 **epsilon^2 = H/(n-1)** 를 **이름을 구분해** 적는다.
    이전 판은 eta^2_H를 "epsilon^2"로 잘못 불렀고, 그래서 H<k-1일 때 음수가 나왔다.
  · 쌍별 Mann-Whitney U의 Holm 보정을 **축별(6개)과 전체 축 합산(축 수 x 6)** 둘 다 적는다.
    어느 family를 쓰는지에 따라 결론이 달라지므로 둘을 함께 보여야 한다.
  · 저자들이 임상 해석에 권하는 **결합(combined) 점수**도 축으로 넣는다
    (Geck 2026: "Activity scores alone reach the same levels of evidence as functional
     scores … which further supports the use of a combined score").
  · 표본 단위는 **대립유전자**다. 같은 단백질 변화가 두 대립유전자에 들어가면 같은 점수가
    두 번 들어간다(의사반복). 그 수를 센다.

효과 크기는 rank-biserial correlation. 정규성을 가정하지 않는다.

입력: g6pd_dms_overlap.py가 만든 병합표.
실행:
  .venv/bin/python studies/00_debates/work/scripts/g6pd_class_separation.py \
      studies/00_debates/work/results/2026-12-11_g6pd-cpic-overlap/g6pd_cpic_dms_merged.tsv
"""
import collections
import csv
import itertools
import statistics
import sys

from scipy import stats

AXES = [("activity_yeast", "활성(yeast growth)"),
        ("abundance_vampseq", "발현(VAMP-seq)"),
        ("combined", "결합(combined)")]
ORDER = ["I/Deficient with CNSHA", "II/Deficient", "III/Deficient", "IV/Normal"]


def rank_biserial(x, y):
    """Mann-Whitney U에서 유도하는 효과 크기. +1이면 x가 전부 크다."""
    u = stats.mannwhitneyu(x, y, alternative="two-sided").statistic
    return 2 * u / (len(x) * len(y)) - 1


def holm(pvals):
    """Holm 보정. 입력 순서대로 보정된 p를 돌려준다."""
    m = len(pvals)
    out, running = [None] * m, 0.0
    for rank, i in enumerate(sorted(range(m), key=lambda j: pvals[j])):
        running = max(running, min(1.0, pvals[i] * (m - rank)))
        out[i] = running
    return out


def kw_block(groups, label):
    h, p = stats.kruskal(*groups.values())
    k, n = len(groups), sum(len(v) for v in groups.values())
    eta2 = (h - k + 1) / (n - k)      # eta^2_H
    eps2 = h / (n - 1)                # epsilon^2 (정의상 0..1)
    print(f"  Kruskal-Wallis ({label}, {k}집단, n={n}): H={h:.3f}, p={p:.4g}, "
          f"eta^2_H={eta2:.4f}, epsilon^2={eps2:.4f}")
    return p


def main(path):
    rows = list(csv.DictReader(open(path), delimiter="\t"))
    print(f"입력: {path}  ({len(rows)}행)\n")

    # 의사반복 점검: 같은 단백질 변화가 여러 대립유전자에 들어가는가
    keys = collections.Counter(r["key"] for r in rows)
    dup = {k: c for k, c in keys.items() if c > 1}
    print(f"표본 단위 = **대립유전자** {len(rows)}개, 고유 단백질 변화 {len(keys)}개")
    if dup:
        for k, c in sorted(dup.items()):
            names = [r["allele"] for r in rows if r["key"] == k]
            grades = {r["clinicalfunctionalstatus"] for r in rows if r["key"] == k}
            print(f"  의사반복: {k} ×{c} — 대립유전자 {names}, 등급 {sorted(grades)}")
    print()

    all_p, all_tag = [], []
    per_axis = {}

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
        print()

        kw_block(groups, "4집단 전체")
        defic = {g: v for g, v in groups.items() if g != "IV/Normal"}
        if len(defic) >= 3:
            kw_block(defic, "결핍 3집단만")

        pairs = list(itertools.combinations(groups.keys(), 2))
        raw = []
        for a, b in pairs:
            u = stats.mannwhitneyu(groups[a], groups[b], alternative="two-sided")
            raw.append((a, b, u.pvalue, rank_biserial(groups[a], groups[b]),
                        len(groups[a]), len(groups[b])))
        h_axis = holm([r[2] for r in raw])
        per_axis[label] = (raw, h_axis)
        for r in raw:
            all_p.append(r[2])
            all_tag.append((label, r[0], r[1]))

        print(f"\n  쌍별 Mann-Whitney U (양측) — Holm 보정 **이 축 안에서만** {len(raw)}개 비교")
        print(f"  {'비교':<20}{'n1,n2':>10}{'p':>11}{'p(Holm,축내)':>14}{'효과(rb)':>11}")
        for (a, b, p, rb, n1, n2), ph in zip(raw, h_axis):
            print(f"  {a.split('/')[0] + ' vs ' + b.split('/')[0]:<20}"
                  f"{f'{n1},{n2}':>10}{p:>11.4g}{ph:>14.4g}{rb:>11.3f}"
                  f"{' *' if ph < 0.05 else ''}")
        print()

    # 축을 합친 family
    h_all = holm(all_p)
    print(f"=== 전체 축 합산 Holm 보정 ({len(all_p)}개 비교, 축 {len(AXES)}개)")
    print(f"  {'축':<20}{'비교':<20}{'p':>11}{'p(Holm,전체)':>14}")
    for (lab, a, b), p, ph in sorted(zip(all_tag, all_p, h_all), key=lambda x: x[1]):
        print(f"  {lab:<20}{a.split('/')[0] + ' vs ' + b.split('/')[0]:<20}"
              f"{p:>11.4g}{ph:>14.4g}{' *' if ph < 0.05 else ''}")
    n_sig_all = sum(1 for x in h_all if x < 0.05)
    n_sig_axis = sum(1 for lab in per_axis for x in per_axis[lab][1] if x < 0.05)
    print(f"\n  유의한 쌍: 축내 family 기준 {n_sig_axis}개 / 전체 축 family 기준 **{n_sig_all}개**")
    print("  (KW 검정 자체는 보정에 넣지 않았다. 넣으면 family는 더 커진다.)")

    print("\n읽는 법:")
    print(" · II vs III가 유의하지 않은 것은 2024 WHO의 병합과 같은 방향이지만,")
    print("   n=34 vs 23이라 '차이 없음'이 아니라 '검출 못 함'이다(검정력 미계산).")
    print(" · 어느 family를 쓰는지에 따라 유의 쌍의 수가 바뀐다. 위 두 수를 함께 읽어야 한다.")
    return 0


if __name__ == "__main__":
    if len(sys.argv) != 2:
        print(__doc__)
        sys.exit(2)
    sys.exit(main(sys.argv[1]))
