#!/usr/bin/env python3
"""Step 1. Collect: download every DailyMed SPL for the given drug names."""
import sys, json, os, time, urllib.request, urllib.parse
OUT = sys.argv[1]; NAMES = sys.argv[2:]
os.makedirs(f"{OUT}/xml", exist_ok=True)
idx = {}
for n in NAMES:
    u = "https://dailymed.nlm.nih.gov/dailymed/services/v2/spls.json?pagesize=100&drug_name=" + urllib.parse.quote(n)
    d = json.load(urllib.request.urlopen(u, timeout=60))
    idx[n] = d["data"]
    print(f"{n}: {d['metadata']['total_elements']} SPLs listed", flush=True)
    for x in d["data"]:
        f = f"{OUT}/xml/{x['setid']}.xml"
        if not os.path.exists(f):
            urllib.request.urlretrieve(
                f"https://dailymed.nlm.nih.gov/dailymed/services/v2/spls/{x['setid']}.xml", f)
            time.sleep(0.2)
json.dump(idx, open(f"{OUT}/index.json", "w"), indent=1)
print("saved", f"{OUT}/index.json")
