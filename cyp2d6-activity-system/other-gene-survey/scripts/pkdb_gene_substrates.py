"""PK-DB에서 유전형이 달린 연구의 기질·측정값 건수를 유전자별로 뽑는다 (2026-12-11).
입력: resources/lit-sweep/round2/pkdb_genotype_rows.tsv
출력: cyp2d6-activity-system/other-gene-survey/pkdb_gene_substrates.tsv
실행: python3 cyp2d6-activity-system/other-gene-survey/scripts/pkdb_gene_substrates.py
"""
import csv, collections, json, os, urllib.request, time

SRC = "resources/lit-sweep/round2/pkdb_genotype_rows.tsv"
OUT = "cyp2d6-activity-system/other-gene-survey/pkdb_gene_substrates.tsv"
UA = {"User-Agent": "research-script/1.0"}

rows = list(csv.DictReader(open(SRC), delimiter="\t"))
genes = ["cyp2c9 genotype", "SLCO1B1 genotype", "cyp2c19 genotype",
         "cyp3a5 genotype", "cyp2d6 genotype", "nat2 phenotype", "ABCB1 genotype"]

def study(sid):
    for attempt in range(3):
        try:
            req = urllib.request.Request(
                f"https://pk-db.com/api/v1/studies/{sid}/?format=json", headers=UA)
            with urllib.request.urlopen(req, timeout=60) as r:
                return json.loads(r.read().decode())
        except Exception:
            time.sleep(2)
    return {}

cache = {}
out = open(OUT, "w")
out.write("gene\tstudy_sid\tstudy_name\tgroups\tsubjects\tdistinct_genotypes\t"
          "output_count\ttimecourse_count\tlicence\taccess\tsubstances\n")
for g in genes:
    sub = [r for r in rows if r["measurement_type"] == g]
    bysid = collections.defaultdict(lambda: {"n": 0, "g": 0, "ch": set(), "name": ""})
    for r in sub:
        a = bysid[r["study_sid"]]; a["g"] += 1; a["name"] = r["study_name"]
        a["ch"].add(r["choice"])
        try: a["n"] += int(r["group_count"])
        except ValueError: pass
    for sid, a in bysid.items():
        d = cache.get(sid) or study(sid); cache[sid] = d
        subs = d.get("substances") or []
        names = ";".join(sorted({s.get("name", "") if isinstance(s, dict) else str(s)
                                 for s in subs}))[:200]
        out.write(f"{g}\t{sid}\t{a['name']}\t{a['g']}\t{a['n']}\t{len(a['ch'])}\t"
                  f"{d.get('output_count','?')}\t{d.get('timecourse_count','?')}\t"
                  f"{d.get('licence','?')}\t{d.get('access','?')}\t{names}\n")
        out.flush()
        print(f"{g:18s} {sid:12s} {a['name'][:18]:18s} out={d.get('output_count','?'):>5} "
              f"lic={d.get('licence','?')}", flush=True)
out.close()
print("저장:", os.path.abspath(OUT))
