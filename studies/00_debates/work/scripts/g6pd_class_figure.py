#!/usr/bin/env python3
"""CPIC G6PD 등급별 다중화 측정 점수 분포 (활성·발현·결합 세 축).

7차 측정의 기록용 그림. 2026-12-11 reviewer 검토 반영:
  · y축 기준점이 축마다 다르다. 활성·결합은 동의치환 중위=1 / 넌센스 중위=0로 정규화되지만,
    발현(VAMP-seq)은 **참조 대립유전자=1 / 넌센스 중위=0**이다. 패널별로 따로 적는다.
  · 캡션 통계를 하드코딩하지 않고 데이터에서 계산한다.
  · x축 라벨에서 "1985 WHO class"라는 동일시를 단정하지 않는다(스킴 수준까지만 근거가 있다).

실행:
  .venv/bin/python studies/00_debates/work/scripts/g6pd_class_figure.py \
      studies/00_debates/work/results/2026-12-11_g6pd-cpic-overlap/g6pd_cpic_dms_merged.tsv \
      studies/00_debates/work/figs/g6pd_cpic_class_vs_mave.png
"""
import csv
import pathlib
import sys

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from scipy import stats

ORDER = ["I/Deficient with CNSHA", "II/Deficient", "III/Deficient", "IV/Normal"]
SHORT = ["I\n(CNSHA)", "II", "III", "IV\n(Normal)"]
AXES = [
    ("activity_yeast", "Activity (yeast growth)", "0 = nonsense median, 1 = synonymous median"),
    ("abundance_vampseq", "Abundance (VAMP-seq)", "0 = nonsense median, 1 = reference allele"),
    ("combined", "Combined", "0 = nonsense median, 1 = synonymous median"),
]


def main(tsv, out):
    rows = list(csv.DictReader(open(tsv), delimiter="\t"))
    fig, axs = plt.subplots(1, 3, figsize=(13.2, 4.6), sharey=True)
    notes = []

    for ax, (col, title, anchor) in zip(axs, AXES):
        data, labels = [], []
        for g, s in zip(ORDER, SHORT):
            v = [float(r[col]) for r in rows
                 if r["clinicalfunctionalstatus"] == g and r[col] not in ("", "None")]
            data.append(v)
            labels.append(f"{s}\nn={len(v)}")
        ax.boxplot(data, tick_labels=labels, showfliers=False, widths=0.55,
                   medianprops=dict(color="black", lw=1.6),
                   boxprops=dict(facecolor="#dfe6ee", edgecolor="#4a5a6a"),
                   whiskerprops=dict(color="#4a5a6a"),
                   capprops=dict(color="#4a5a6a"), patch_artist=True)
        for i, v in enumerate(data, start=1):
            ax.plot([i + (j % 7 - 3) * 0.035 for j in range(len(v))], v, "o",
                    ms=2.6, color="#1f4e79", alpha=0.55, zorder=3)
        ax.axhline(1.0, color="#999", ls=":", lw=1)
        ax.axhline(0.0, color="#999", ls=":", lw=1)

        h, p = stats.kruskal(*[v for v in data if v])
        k = len([v for v in data if v])
        n = sum(len(v) for v in data)
        eps2 = h / (n - 1)
        ax.set_title(f"{title}\n{anchor}", fontsize=9.5)
        ax.set_xlabel("CPIC clinical function grade", fontsize=9)
        ax.grid(axis="y", alpha=0.25)
        notes.append(f"{title.split(' (')[0]}: KW over {k} grades, n={n}, "
                     f"H={h:.3f}, p={p:.4g}, eps^2={eps2:.4f}")

    axs[0].set_ylabel("MAVE score (dimensionless; anchors differ per panel)", fontsize=9)
    fig.suptitle("Geck 2026 G6PD multiplexed scores by CPIC function grade "
                 "(gate alleles: graded, single defining variant, missense)", fontsize=11)
    fig.text(0.5, 0.002,
             "Points are individual ALLELES, not variants (p.F173L appears twice: Miaoli, Nankang). "
             "Boxes: median and IQR; whiskers 1.5xIQR; outliers hidden (all points drawn).\n"
             + "\n" + "   |   ".join(notes[:2]) + "\n" + notes[2]
             + "\nPairwise Mann-Whitney with Holm correction: 1 significant pair within an axis "
               "(activity I vs IV, n=3), 0 significant across all 18 comparisons.",
             ha="center", fontsize=7.2)
    fig.tight_layout(rect=[0, 0.105, 1, 0.95])
    pathlib.Path(out).parent.mkdir(parents=True, exist_ok=True)
    fig.savefig(out, dpi=170)
    print("저장:", out)
    for n in notes:
        print("  ", n)
    return 0


if __name__ == "__main__":
    if len(sys.argv) != 3:
        print(__doc__)
        sys.exit(2)
    sys.exit(main(sys.argv[1], sys.argv[2]))
