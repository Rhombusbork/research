#!/usr/bin/env python3
"""Step 6 (AE 추출). Score extracted adverse-event terms against the paper's answer table.
Usage: python3 -I code/step6_ae.py <dir>      (expects <dir>/answers_ae.json from step 5)
       python3 -I code/step6_ae.py paper      (what the paper itself reports, from its table)

answers_ae.json: {"<drug>": [{"section": ..., "events": ["...", ...]}, ...]}
Truth: Online resource 5 column "All Terms" — the terms the label's own AE table lists.

Difference from the paper (write it next to any number from here): the paper decided
"is this term mentioned?" with an LLM semantic match; this script compares normalised strings
and counts a truth term as found when it appears inside an extracted event. String matching is
stricter, so recall measured here is a lower bound for the same output."""
import json
import os
import re
import sys
import unicodedata

A = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))


def norm(s):
    s = unicodedata.normalize("NFKD", s).replace("\u2019", "'")
    return re.sub(r"[^a-z0-9]+", " ", s.lower()).strip()


def truth_rows():
    return json.load(open(f"{A}/data/truth_ae.json"))


def paper():
    rows = [r for r in truth_rows() if r[9]]
    p = [float(r[9]) for r in rows]
    r_ = [float(r[10]) for r in rows]
    f = [float(r[11]) for r in rows]
    print(f"논문 보충자료 5 ({len(rows)}개 라벨)의 평균 정밀도 {100 * sum(p) / len(p):.1f}%, "
          f"재현율 {100 * sum(r_) / len(r_):.1f}%, F1 {100 * sum(f) / len(f):.1f}%")
    print("정밀도가 낮은 것은 라벨 표에 없는 사건까지 찾아내서다 — 논문은 이를 New_Findings 열에 적었다.")


def prf(tp, fp, fn):
    p = tp / (tp + fp) if tp else 0.0
    r = tp / (tp + fn) if tp else 0.0
    return p, r, 2 * p * r / (p + r) if p + r else 0.0


def main(out):
    ans = json.load(open(f"{out}/answers_ae.json"))
    truth = {}
    for r in truth_rows():
        for key in (r[0], r[1]):
            for k in re.split(r"[;,]", key or ""):
                if k.strip():
                    truth.setdefault(norm(k), r)
    rows = []
    for drug, secs in ans.items():
        t = truth.get(norm(drug))
        if not t:
            print(f"  !! 논문 정답표에 없는 약: {drug}")
            continue
        gold = [norm(x) for x in re.split(r";", t[3]) if norm(x)]
        for s in secs:
            if s.get("format_error"):
                print(f"  !! 형식을 어긴 답  {drug} / {s['section']}: {s['raw'][:80]!r}")
        got = [norm(e) for s in secs for e in s["events"] if norm(e)]
        hit = [g for g in gold if any(g in x for x in got)]
        extra = [x for x in got if not any(g in x for g in gold)]
        p, r, f = prf(len(hit), len(extra), len(gold) - len(hit))
        rows.append({"drug": drug, "gold": len(gold), "extracted": len(got), "matched": len(hit),
                     "extra": len(extra), "P": round(100 * p, 1), "R": round(100 * r, 1),
                     "F1": round(100 * f, 1), "missed": [g for g in gold if g not in hit][:20]})
    json.dump(rows, open(f"{out}/report_ae.json", "w"), ensure_ascii=False, indent=1)
    print(f"{'약':14}{'정답':6}{'뽑음':6}{'맞음':6}{'정밀도':8}{'재현율':8}{'F1':7}")
    for r in rows:
        print(f"{r['drug']:14}{r['gold']:<6}{r['extracted']:<6}{r['matched']:<6}"
              f"{r['P']:<8.1f}{r['R']:<8.1f}{r['F1']:<7.1f}")
    if rows:
        m = [sum(r[k] for r in rows) / len(rows) for k in ("P", "R", "F1")]
        print(f"\n라벨 평균 정밀도 {m[0]:.1f}%, 재현율 {m[1]:.1f}%, F1 {m[2]:.1f}% · 표: {out}/report_ae.json")
        print("논문 수치와 직접 비교하지 마라 — 라벨 판과 대조 방식(문자열 vs 의미 대조)이 다르다.")


if __name__ == "__main__":
    a = sys.argv[1:]
    if a == ["paper"]:
        paper()
    elif len(a) == 1:
        main(a[0])
    else:
        sys.exit(__doc__)
