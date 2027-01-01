#!/usr/bin/env python3
"""Step 6 (DICT). Check the model's DICT answers, apply the tier rule, compare with the paper.
Usage: python3 -I code/step6_dict.py <dir>   (expects <dir>/answers_dict.json from step 5)
       python3 -I code/step6_dict.py rule    (re-derive the rule on the paper's own table)

Tier rule derived from Online resource 4 (1,184 rows; 1,163 of the 1,167 graded rows match):
  Tier 1 (Boxed Warning)                  -> Most
  Tier 2 (Warnings and Precautions)       -> only Special Condition -> No (Special Condition)
                                             all Mild               -> Less
                                             otherwise              -> Most
  Tier 3 (Adverse Reactions / Overdosage) -> only Special Condition -> No (Special Condition)
                                             otherwise              -> Less
  no keyword anywhere                     -> No
The paper's text does not state this rule; it is read off the answer table."""
import json
import os
import re
import sys
import unicodedata

A = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
TIER = {"Boxed Warning": 1, "Warnings and Precautions": 2, "Adverse Reactions": 3, "Overdosage": 3}
SPECIAL = "Special Condition"


def classify(tier, sevs):
    """tier: 1/2/3 or None; sevs: severity labels the model gave in that tier's sections."""
    if tier is None:
        return "No"
    if tier != 1 and sevs and all(s == SPECIAL for s in sevs):
        return "No (Special Condition)"
    if tier == 1:
        return "Most"
    if tier == 2:
        return "Less" if all(s.startswith("Mild") or s == SPECIAL for s in sevs) else "Most"
    return "Less"


def norm(s):
    s = unicodedata.normalize("NFKD", s).replace("\u2019", "'")
    return re.sub(r"[^a-z0-9]+", " ", s.lower()).strip()


def rule_check():
    t = json.load(open(f"{A}/data/truth_dict.json"))
    bad, n = [], 0
    for r in t:
        if r[5] == "N/A":
            continue
        m = re.search(r"Tier (\d)", r[2] or "")
        sevs = [x.strip() for s in re.findall(r"\[Severity\]:\s*(.*)", r[2] or "")
                for x in re.split(r"[;,]", s) if x.strip()]
        n += 1
        got = classify(int(m.group(1)) if m else None, sevs)
        if got != r[5]:
            bad.append({"drug": r[0], "tier": m.group(1) if m else None,
                        "severity": sevs, "rule": got, "paper": r[5]})
    print(f"정답표 {n}행 가운데 규칙이 설명하는 행 {n - len(bad)}행 ({100 * (n - len(bad)) / n:.2f}%)")
    for b in bad:
        print(" 예외:", b)


def main(out):
    ret = json.load(open(f"{out}/retrieved.json"))
    ans = json.load(open(f"{out}/answers_dict.json"))
    truth = {}
    for r in json.load(open(f"{A}/data/truth_dict.json")):
        truth.setdefault(r[1].lower(), r)
        truth.setdefault(r[0].lower(), r)
    rep = []
    for drug, secs in ret.items():
        text = {r["section"]: norm(r["text"]) for r in secs}
        hits = []
        for a in ans.get(drug, []):
            if a.get("format_error"):
                print(f"  !! 형식을 어긴 답(세지 않음)  {drug} / {a['section']}: {a['raw'][:80]!r}")
                continue
            bad = [k for k in a["keywords"] if norm(k) not in text.get(a["section"], "")]
            if bad:
                print(f"  !! 라벨에 없는 인용  {drug} / {a['section']}: {bad}")
            if a["keywords"]:
                hits.append((TIER[a["section"]], a.get("severity", ""), len(bad)))
        tier = min((h[0] for h in hits), default=None)
        sevs = [h[1] for h in hits if h[0] == tier]
        cls = classify(tier, sevs)
        t = truth.get(drug.lower())
        rep.append({"drug": drug, "tier": tier, "severity": sevs, "mine": cls,
                    "paper": t[5] if t else None, "paper_setid": t[3] if t else None,
                    "my_setid": secs[0]["setid"], "my_eff": secs[0]["effective_time"],
                    "quotes_unverified": sum(h[2] for h in hits)})
    json.dump(rep, open(f"{out}/report_dict.json", "w"), ensure_ascii=False, indent=1)
    print(f"\n{'약':14}{'tier':5}{'내 등급':24}{'논문':24}{'같은 라벨?':8}")
    for r in rep:
        print(f"{r['drug']:14}{str(r['tier']):5}{r['mine']:24}{str(r['paper']):24}"
              f"{'예' if r['my_setid'] == r['paper_setid'] else '아니오':8}")
    same = sum(1 for r in rep if r["mine"] == r["paper"])
    print(f"\n논문 출력과 일치 {same}/{len(rep)} · 표: {out}/report_dict.json")


if __name__ == "__main__":
    a = sys.argv[1:]
    if a == ["rule"]:
        rule_check()
    elif len(a) == 1:
        main(a[0])
    else:
        sys.exit(__doc__)
