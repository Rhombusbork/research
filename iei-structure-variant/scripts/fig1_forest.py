#!/usr/bin/env python3
"""원고 그림 1: H1과 민감도·사후 분석의 공통 OR (95% CI). 수치는 각 결과 폴더 README에서 옮겼다(출처 열)."""
import sys
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

from matplotlib import font_manager as fm
import glob
for f in glob.glob("/usr/share/fonts/truetype/nanum/NanumGothic*.ttf"):
    fm.fontManager.addfont(f)
plt.rcParams["font.family"] = ["NanumGothic", "DejaVu Sans"]
plt.rcParams["axes.unicode_minus"] = False
# (구역, 이름, OR, 하한, 상한, CI 종류)
ROWS = [
    ("주 검정", "H1 (층 = 유전자 × 노출도)", 1.391, 1.223, 1.582, "RBG"),
    ("주 검정", "H1, 유전자 군집 부트스트랩", 1.391, 1.158, 1.626, "boot"),
    ("사전 민감도", "S-a 접촉 문턱 4.0 Å", 1.458, 1.277, 1.665, "RBG"),
    ("사전 민감도", "S-a 접촉 문턱 5.0 Å", 1.357, 1.197, 1.538, "RBG"),
    ("사전 민감도", "S-b 리뷰 별 ≥ 2", 1.641, 1.348, 1.997, "RBG"),
    ("사전 민감도", "S-d 동종 결합면 포함", 1.402, 1.250, 1.572, "RBG"),
    ("사전 민감도", "S-f IEI 맥락 병원성만", 1.260, 1.057, 1.502, "RBG"),
    ("사후 분석", "R5 구조 커버리지 3분위 추가 층화", 1.424, 1.244, 1.631, "RBG"),
    ("사후 분석", "S8 실험 구조 RSA로 노출도", 1.384, 1.216, 1.574, "RBG"),
    ("사후 분석", "S11 분자 내 결합면을 배경에서 제외", 1.413, 1.242, 1.609, "RBG"),
    ("사후 분석", "병원성 대 양성만", 1.835, 1.350, 2.447, "boot"),
    ("대조", "음성 대조: 양성만 잔기", 0.738, 0.654, 0.834, "RBG"),
    ("대조", "gnomAD 미스센스 AC ≥ 1 (S9)", 0.869, 0.832, 0.908, "boot"),
]
INK, MUTED, GRID = "#1f1f1f", "#6b6b6b", "#d9d9d9"

fig, ax = plt.subplots(figsize=(7.2, 5.6), dpi=200)
y, ticks, labels, prev = 0, [], [], None
for sec, name, o, lo, hi, kind in ROWS:
    if sec != prev:
        y -= 0.6 if prev else 0
        ticks.append(y); labels.append(f"[{sec}]"); y -= 1; prev = sec
    ax.plot([lo, hi], [y, y], color=INK, lw=1.4, solid_capstyle="round")
    ax.plot(o, y, "s" if kind == "RBG" else "o", ms=6, color=INK, mfc=INK if kind == "RBG" else "white", mew=1.4)
    ax.text(2.85, y, f"{o:.3f} [{lo:.3f}–{hi:.3f}]", va="center", fontsize=7.5, color=MUTED)
    ticks.append(y); labels.append(name); y -= 1
ax.axvline(1.0, color=MUTED, lw=1)
ax.axvline(2.08, color=MUTED, lw=1, ls=(0, (4, 3)))
ax.text(2.12, 0.9, "ACMG supporting\n$O_{PSu}$ = 2.08", ha="left", va="bottom", fontsize=7, color=MUTED)
ax.set_xscale("log")
ax.set_xlim(0.6, 2.7)
ax.set_xticks([0.6, 0.8, 1, 1.25, 1.5, 2, 2.5]); ax.set_xticklabels(["0.6", "0.8", "1", "1.25", "1.5", "2", "2.5"])
ax.set_yticks(ticks)
ax.set_yticklabels([l.strip("[]") for l in labels], fontsize=8)
for t, lab in zip(ax.get_yticklabels(), labels):
    if lab.startswith("["):
        t.set_fontweight("bold")
ax.tick_params(axis="y", length=0)
ax.set_ylim(y + 0.4, 2.2)
ax.set_xlabel("공통 OR (CMH), 로그 눈금", fontsize=8.5)
for s in ("top", "right", "left"):
    ax.spines[s].set_visible(False)
ax.grid(axis="x", color=GRID, lw=0.6); ax.set_axisbelow(True)
fig.text(0.01, 0.01, "■ RBG 95% CI   ○ 유전자 군집 부트스트랩 95% CI (2,000회)", fontsize=7, color=MUTED)
fig.subplots_adjust(left=0.36, right=0.74, top=0.97, bottom=0.11)
fig.savefig(sys.argv[1])
