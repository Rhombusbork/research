#!/usr/bin/env python3
"""중간보고 그림 생성기. 사용: ../venv/bin/python -I 중간보고/만들기.py
입력은 같은 폴더의 판정.json(라운드가 쓰는 작은 판정 파일)과 실제 결과 파일뿐이다.
그림: (1) 항목별 진행도 막대, (2) warfarin 라벨에서 모델이 고른 용어 수(섹션별)."""
import csv
import json
import os

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib import font_manager, rcParams

D = os.path.dirname(os.path.abspath(__file__))
S = os.path.dirname(D)
for f in ("/usr/share/fonts/truetype/nanum/NanumGothic.ttf",
          "/mnt/c/Windows/Fonts/malgun.ttf"):
    if os.path.exists(f):
        font_manager.fontManager.addfont(f)
        rcParams["font.family"] = font_manager.FontProperties(fname=f).get_name()
        break
rcParams["axes.unicode_minus"] = False
BLUE, GREY, RED = "#2f6f9f", "#c9ced4", "#b4544a"


def progress():
    j = json.load(open(f"{D}/판정.json", encoding="utf-8"))
    items = j["진행"]
    fig, ax = plt.subplots(figsize=(7.2, 2.6), dpi=130)
    for i, it in enumerate(items):
        ax.barh(i, it["비율"], color=BLUE if it["비율"] == 100 else GREY, height=0.55)
        ax.text(1, i, f" {it['이름']} — {it['상태']}", va="center", ha="left", fontsize=9,
                color="white" if it["비율"] > 35 else "#333")
    ax.set_xlim(0, 100)
    ax.set_ylim(-0.6, len(items) - 0.4)
    ax.invert_yaxis()
    ax.set_yticks([])
    ax.set_xlabel("완료 비율 (%)", fontsize=8)
    ax.tick_params(labelsize=8)
    for s in ("top", "right", "left"):
        ax.spines[s].set_visible(False)
    fig.tight_layout()
    fig.savefig(f"{D}/진행도.png")


def warfarin():
    p = f"{S}/onsides/out/warfarin.tsv"
    if not os.path.exists(p):
        return
    rows = list(csv.DictReader(open(p, encoding="utf-8"), delimiter="\t"))
    secs = {"BW": "박스 경고", "WP": "경고·주의", "AR": "이상반응"}
    yes = [sum(1 for r in rows if r["섹션"] == s and r["판정"] == "이상반응") for s in secs]
    no = [sum(1 for r in rows if r["섹션"] == s and r["판정"] != "이상반응") for s in secs]
    fig, ax = plt.subplots(figsize=(5.2, 2.6), dpi=130)
    x = range(len(secs))
    ax.bar(x, yes, color=BLUE, label="이상반응으로 판정")
    ax.bar(x, no, bottom=yes, color=GREY, label="아님")
    for i, (a, b) in enumerate(zip(yes, no)):
        ax.text(i, a / 2, str(a), ha="center", va="center", color="white", fontsize=9)
        ax.text(i, a + b / 2, str(b), ha="center", va="center", color="#444", fontsize=9)
    ax.set_xticks(list(x))
    ax.set_xticklabels(list(secs.values()), fontsize=9)
    ax.set_ylabel("후보 용어 수", fontsize=8)
    ax.tick_params(labelsize=8)
    ax.legend(fontsize=8, frameon=False)
    for s in ("top", "right"):
        ax.spines[s].set_visible(False)
    fig.tight_layout()
    fig.savefig(f"{D}/warfarin.png")


def model_change():
    """7B → 32B로 바꾼 효과: AE 추출 F1(라벨 평균)과 DICT 논문 일치 수."""
    def f1(path):
        r = json.load(open(path, encoding="utf-8"))
        return sum(x["F1"] for x in r) / len(r)
    a = f"{S}/askfdalabel"
    paper = json.load(open(f"{D}/판정.json", encoding="utf-8"))["논문수치"]["AE_추출_F1"]
    bars = [("7B 4비트", f1(f"{a}/out/7b_ae/report_ae.json"), GREY),
            ("32B 4비트", f1(f"{a}/data_ae/report_ae.json"), BLUE),
            ("논문(70B, 186라벨)", paper, RED)]
    fig, ax = plt.subplots(figsize=(5.6, 2.6), dpi=130)
    for i, (name, v, c) in enumerate(bars):
        ax.bar(i, v, color=c, width=0.6)
        ax.text(i, v + 1.5, f"{v:.1f}", ha="center", fontsize=9, color="#333")
    ax.set_xticks(range(len(bars)))
    ax.set_xticklabels([b[0] for b in bars], fontsize=8)
    ax.set_ylim(0, 100)
    ax.set_ylabel("이상반응 추출 F1 (%)", fontsize=8)
    ax.tick_params(labelsize=8)
    for sp in ("top", "right"):
        ax.spines[sp].set_visible(False)
    fig.tight_layout()
    fig.savefig(f"{D}/모델바꾼효과.png")


progress()
warfarin()
model_change()
print("그림 저장:", [f for f in sorted(os.listdir(D)) if f.endswith(".png")])
