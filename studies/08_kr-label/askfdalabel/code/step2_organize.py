#!/usr/bin/env python3
"""Step 2. Organize: split each SPL by LOINC section code into one TSV table."""
import sys, json, csv, re, glob, xml.etree.ElementTree as ET
V = "{urn:hl7-org:v3}"; N = {"v": "urn:hl7-org:v3"}
SEC = {"34066-1": "Boxed Warning", "43685-7": "Warnings and Precautions",
       "34084-4": "Adverse Reactions", "34070-3": "Contraindications",
       "34067-9": "Indications and Usage", "34088-5": "Overdosage"}
OUT = sys.argv[1]
idx = json.load(open(f"{OUT}/index.json"))
def flat(e):
    return re.sub(r"\s+", " ", " ".join(e.itertext())).strip()
rows = []
for drug, lst in idx.items():
    for x in lst:
        r = ET.parse(f"{OUT}/xml/{x['setid']}.xml").getroot()
        act = sorted({i.find("v:ingredientSubstance/v:name", N).text
                      for i in r.iter(V + "ingredient")
                      if (i.get("classCode") or "").startswith("ACT")})
        eff = r.find("v:effectiveTime", N).get("value")
        typ = (r.find("v:code", N).get("displayName") or "").upper()
        for s in r.iter(V + "section"):
            c = s.find("v:code", N)
            if c is None or c.get("code") not in SEC:
                continue
            for p in s.iter():                       # drop Highlights duplicate
                for ch in list(p):
                    if ch.tag == V + "excerpt":
                        p.remove(ch)
            rows.append(dict(query_drug=drug, setid=x["setid"], effective_time=eff,
                             doc_type=typ, title=x["title"],
                             ingredients="|".join(act), n_ingredients=len(act),
                             section=SEC[c.get("code")], text=flat(s)))
w = csv.DictWriter(open(f"{OUT}/sections.tsv", "w", newline=""),
                   fieldnames=list(rows[0]), delimiter="\t")
w.writeheader(); w.writerows(rows)
print(f"{len(rows)} section rows -> {OUT}/sections.tsv")
