#!/usr/bin/env python3
"""Step 6. Check: (a) is every reported keyword really in the retrieved text?
(b) apply the tier rule to get a class; (c) compare with the paper's answers.
Tier rule derived from Online resource 3 (226 rows, no exceptions):
  Boxed Warning hit            -> Tier 1 -> Most
  Warnings and Precautions hit -> Tier 2 -> Most if score >= 4 else Less
  Adverse Reactions hit        -> Tier 3 -> Less
  no hit anywhere              -> No"""
import os, sys, json, re, unicodedata
A = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))   # 어느 폴더에서 불러도 같게 돈다
OUT = sys.argv[1]
ret = json.load(open(f"{OUT}/retrieved.json"))
ans = json.load(open(f"{OUT}/answers.json"))      # step 5 output, written by the model
truth = {r[0].lower(): r for r in json.load(open(f"{A}/data/truth.json"))}
def norm(s):
    s = unicodedata.normalize("NFKD", s).replace("\u2019", "'")
    return re.sub(r"[^a-z0-9]+", " ", s.lower()).strip()
TIER = {"Boxed Warning": 1, "Warnings and Precautions": 2, "Adverse Reactions": 3}
rep = []
for drug, secs in ret.items():
    text = {r["section"]: norm(r["text"]) for r in secs}
    hits = []
    for a in ans[drug]:
        bad = [k for k in a["keywords"] if norm(k) not in text.get(a["section"], "")]
        if bad:
            print(f"  !! NOT IN LABEL  {drug} / {a['section']}: {bad}")
        if a["keywords"]:
            hits.append((TIER[a["section"]], a["score"], len(bad)))
    if not hits:
        cls, tier, score = "No", None, None
    else:
        tier = min(h[0] for h in hits)
        score = max(h[1] for h in hits if h[0] == tier)
        cls = "Most" if tier == 1 or (tier == 2 and score >= 4) else "Less"
    t = truth.get(drug.lower())
    rep.append(dict(drug=drug, tier=tier, score=score, my_class=cls,
                    paper_askfdalabel=t[2] if t else None,
                    paper_manual=t[1] if t else None,
                    paper_setid=t[4] if t else None,
                    my_setid=secs[0]["setid"], my_eff=secs[0]["effective_time"],
                    quotes_unverified=sum(h[2] for h in hits)))
json.dump(rep, open(f"{OUT}/report.json", "w"), indent=1)
print(f"\n{'drug':12}{'tier':5}{'score':6}{'mine':6}{'paper':6}{'manual':7}{'same label?':12}")
for r in rep:
    print(f"{r['drug']:12}{str(r['tier']):5}{str(r['score']):6}{r['my_class']:6}"
          f"{str(r['paper_askfdalabel']):6}{str(r['paper_manual']):7}"
          f"{'yes' if r['my_setid']==r['paper_setid'] else 'no':12}")
