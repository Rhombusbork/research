#!/usr/bin/env python3
"""CPIC G6PD 등급별 다중화 측정 점수 분포 (활성·발현 두 축).

7차 측정의 기록용 그림. 수치는 g6pd_class_separation.py의 출력과 같은 병합표에서 온다.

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

ORDER = ["I/Deficient with CNSHA", "II/Deficient", "III/Deficient", "IV/Normal"]
SHORT = ["I\n(CNSHA)", "II", "III", "IV\n(Normal)"]
AXES = [("activity_yeast", "Activity (yeast growth)"), ("abundance_vampseq", "Abundance (VAMP-seq)")]


def main(tsv, out):
    rows = list(csv.DictReader(open(tsv), delimiter="\t"))
    fig, axs = plt.subplots(1, 2, figsize=(9.5, 4.2), sharey=True)

    for ax, (col, title) in zip(axs, AXES):
        data, labels = [], []
        for g, s in zip(ORDER, SHORT):
            v = [float(r[col]) for r in rows
                 if r["clinicalfunctionalstatus"] == g and r[col] not in ("", "None")]
            data.append(v)
            labels.append(f"{s}\nn={len(v)}")
        bp = ax.boxplot(data, tick_labels=labels, showfliers=False, widths=0.55,
                        medianprops=dict(color="black", lw=1.6),
                        boxprops=dict(facecolor="#dfe6ee", edgecolor="#4a5a6a"),
                        whiskerprops=dict(color="#4a5a6a"),
                        capprops=dict(color="#4a5a6a"), patch_artist=True)
        for i, v in enumerate(data, start=1):
            ax.plot([i + (j % 7 - 3) * 0.035 for j in range(len(v))], v, "o",
                    ms=2.6, color="#1f4e79", alpha=0.55, zorder=3)
        ax.axhline(1.0, color="#999", ls=":", lw=1)
        ax.axhline(0.0, color="#999", ls=":", lw=1)
        ax.set_title(title, fontsize=11)
        ax.set_xlabel("CPIC clinical function (1985 WHO class)", fontsize=9)
        ax.grid(axis="y", alpha=0.25)

    axs[0].set_ylabel("MAVE score\n(1 = synonymous median, 0 = nonsense median)", fontsize=9)
    fig.suptitle("Geck 2026 G6PD multiplexed scores by CPIC function grade "
                 "(gate alleles, single missense)", fontsize=11)
    fig.text(0.5, 0.005,
             "Points are individual alleles. Boxes: median and IQR, whiskers 1.5×IQR, outliers hidden "
             "(all points shown).\nKruskal-Wallis over deficient classes I–III: activity p=0.032 "
             "(ε²=0.044), abundance p=0.734. Holm-corrected pairwise: only I vs IV survives.",
             ha="center", fontsize=7.5)
    fig.tight_layout(rect=[0, 0.065, 1, 0.96])
    pathlib.Path(out).parent.mkdir(parents=True, exist_ok=True)
    fig.savefig(out, dpi=170)
    print("저장:", out)
    return 0


if __name__ == "__main__":
    if len(sys.argv) != 3:
        print(__doc__)
        sys.exit(2)
    sys.exit(main(sys.argv[1], sys.argv[2]))
