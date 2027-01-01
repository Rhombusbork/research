#!/usr/bin/env python3
"""Step 3. Retrieve: pick one label per drug by the paper's rules, keep the task's sections.
Rules (AskFDALabel 2.3): human prescription; single-ingredient preferred; most recently revised.
Usage: step3_retrieve.py <dir> [dili|dict|ae]   (default dili)
Sections: dili/ae = Boxed Warning, Warnings and Precautions, Adverse Reactions;
dict adds Overdosage (the paper's DICT evidence cites "Adverse Reactions/Overdosage")."""
import sys, csv, json, collections
OUT = sys.argv[1]
TASK = (sys.argv[2] if len(sys.argv) > 2 else "dili").lower()
KEEP = ["Boxed Warning", "Warnings and Precautions", "Adverse Reactions"] + (["Overdosage"] if TASK == "dict" else [])
rows = list(csv.DictReader(open(f"{OUT}/sections.tsv"), delimiter="\t"))
by = collections.defaultdict(list)
for r in rows:
    by[(r["query_drug"], r["setid"])].append(r)
picked, log = {}, []
for drug in dict.fromkeys(r["query_drug"] for r in rows):
    cand = [(k, v) for k, v in by.items() if k[0] == drug]
    rx = [(k, v) for k, v in cand if "PRESCRIPTION" in v[0]["doc_type"]]
    single = [(k, v) for k, v in rx if int(v[0]["n_ingredients"]) == 1]
    pool = single or rx or cand
    k, v = max(pool, key=lambda kv: kv[1][0]["effective_time"])
    picked[drug] = [r for r in v if r["section"] in KEEP]
    log.append(dict(drug=drug, n_listed=len(cand), n_rx=len(rx), n_single=len(single),
                    setid=k[1], effective_time=v[0]["effective_time"],
                    ingredients=v[0]["ingredients"], title=v[0]["title"],
                    sections={r["section"]: len(r["text"]) for r in picked[drug]}))
json.dump(picked, open(f"{OUT}/retrieved.json", "w"), indent=1)
json.dump(log, open(f"{OUT}/retrieval_log.json", "w"), indent=1)
for e in log:
    print(e["drug"], e["setid"][:8], e["effective_time"], e["ingredients"], e["sections"], sep=" | ")
