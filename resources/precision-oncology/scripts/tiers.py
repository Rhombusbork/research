"""Tier table for cases.md §6: judge-1 labels with S1-related disagreements resolved to judge 2 (rule from run 1).
usage: python tiers.py   (run inside survey/)"""
import csv, math
from collections import Counter
def rd(f): return list(csv.DictReader(open(f), delimiter="\t"))
def fix(rows, sc):
    d = {r["pmid"]: r for r in sc}
    for r in rows:
        s = d.get(r["pmid"])
        if s and s["label1"] != s["label2"] and "S1" in (s["label1"], s["label2"]): r["label"] = s["label2"]
    return rows
def wilson(k, n, z=1.96):
    p = k / n; c = (p + z*z/(2*n)) / (1 + z*z/n); h = z*math.sqrt(p*(1-p)/n + z*z/(4*n*n)) / (1 + z*z/n); return c - h, c + h
def table(name, rows, pop, census=()):
    cats = ["S1", "S1E", "S2", "S3", "S4", "S4c", "OWN", "NA"]
    print(f"## {name}")
    for lab in ("S1", "S1E"):
        est = 0; var = 0; N = sum(pop.values())
        for t in "ABC":
            q = [r for r in rows if r["tier"] == t]; n = len(q); k = sum(r["label"] == lab for r in q); p = k / n
            est += pop[t] / N * p; var += 0 if t in census else (pop[t] / N) ** 2 * p * (1 - p) / n
        print(f"  {lab} weighted {est*100:.0f}% ±{1.96*math.sqrt(var)*100:.0f}pp")
    for t in "ABC":
        q = [r for r in rows if r["tier"] == t]; c = Counter(r["label"] for r in q); n = len(q)
        s1 = wilson(c["S1"], n); s1e = wilson(c["S1E"], n)
        print(f"  {t} pop {pop[t]} n {n} " + " ".join(f"{k}:{c[k]}" for k in cats if c[k]) + f" | S1 {c['S1']/n*100:.0f}% ({s1[0]*100:.0f}-{s1[1]*100:.0f}) S1E {c['S1E']/n*100:.0f}% ({s1e[0]*100:.0f}-{s1e[1]*100:.0f})")
    return rows
if __name__ == "__main__":
    import sys
    hand = fix(rd("sample_labels.tsv"), rd("second_coder.tsv")) + fix(rd("sample40_labels.tsv"), [r for r in rd("second_coder_run3.tsv") if r["set"] == "hand40"])
    table("hand tiers (unique pop)", hand, {"A": 26, "B": 264, "C": 9275}, census="A")
    ext = rd("sample_ext_labels.tsv")
    try: ext += rd("sample_ext40_labels.tsv")
    except FileNotFoundError: pass
    ext = fix(ext, [r for r in rd("second_coder_run3.tsv") if r["set"] == "openalex"])
    table("OpenAlex tiers", ext, {"A": 571, "B": 2422, "C": 6572})
    sys.stdout.flush()
