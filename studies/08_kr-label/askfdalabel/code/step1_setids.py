#!/usr/bin/env python3
"""Step 1 (by setid). Download the exact SPL documents the paper annotated.

Usage: step1_setids.py <dir> <setid>:<name> ...

Why not step1_collect.py: searching DailyMed by drug name gives today's label, and the paper
annotated a 2024 one — four drugs already graded differently for that reason
(askfdalabel/다음.md). The answer tables carry the setid, so fetching that setid compares the
model with the paper on the same document. The XML a setid returns can still be a newer
version; `effective_time` in sections.tsv records which version came back.
"""
import json
import os
import sys
import time
import urllib.request

OUT = sys.argv[1]
PAIRS = [a.split(":", 1) for a in sys.argv[2:]]
os.makedirs(f"{OUT}/xml", exist_ok=True)
idx = {}
for setid, name in PAIRS:
    f = f"{OUT}/xml/{setid}.xml"
    if not os.path.exists(f):
        urllib.request.urlretrieve(
            f"https://dailymed.nlm.nih.gov/dailymed/services/v2/spls/{setid}.xml", f)
        time.sleep(0.2)
    idx[name] = [{"setid": setid, "title": name}]
    print(f"{name}: {setid} {os.path.getsize(f)} bytes", flush=True)
json.dump(idx, open(f"{OUT}/index.json", "w"), indent=1)
print("saved", f"{OUT}/index.json")
