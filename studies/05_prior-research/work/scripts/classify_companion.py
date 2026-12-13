"""Stage-1 R3/R3? rows -> companion-likelihood class. Usage: python -I classify_companion.py <results_dir>
K1 동반 유력: repo cited in the paper's Code availability section, linked by <=2 papers overall.
K2 동반·공용: Code availability section, but linked by >=3 papers (lab-shared tool).
K3 출처 약함: only body/reference mention, linked by <=2 papers.
K4 남의 도구 의심: only body/reference mention, linked by >=3 papers.
Writes companion_candidates.tsv (all R3/R3? rows + class), sorted by plan order (level -> journal tier n/a -> date desc)."""
import csv, sys, collections as C
D = sys.argv[1]
rd = lambda f: list(csv.DictReader(open(f"{D}/{f}", encoding="utf-8"), delimiter="\t"))
R, L = rd("ranked.tsv"), rd("links.tsv")
papers = C.defaultdict(set); where = C.defaultdict(set); ca = C.defaultdict(set)
for r in L:
    if r["kind"] == "repo" or r["target"].startswith("github.com"):
        k = r["target"].split("github.com/")[-1].lower()
        papers[k].add(r["openalex"]); where[(r["openalex"], k)].add(r["section"])
        if r["section"] == "code_availability": ca[r["openalex"]].add(k)
def cls(r):
    k = r["repo"].lower(); inca = "code_availability" in where[(r["openalex"], k)]; multi = len(papers[k]) >= 3
    return ("K2" if multi else "K1") if inca else ("K4" if multi else "K3")
rows = [r for r in R if r["level"] in ("R3", "R3?")]
for r in rows:
    r["class"] = cls(r); r["n_papers_linking"] = len(papers[r["repo"].lower()])
    other = ca[r["openalex"]] - {r["repo"].lower()}
    r["code_section_repos"] = ";".join(sorted(other)) if r["class"] in ("K3", "K4") else ""
rows.sort(key=lambda r: r["date"], reverse=True); rows.sort(key=lambda r: (r["class"], r["level"] != "R3"))
cols = ["class", "level", "date", "journal", "title", "doi", "repo", "n_papers_linking", "code_section_repos", "env", "data", "cited", "why", "openalex"]
with open(f"{D}/companion_candidates.tsv", "w", encoding="utf-8", newline="") as f:
    w = csv.DictWriter(f, cols, delimiter="\t", extrasaction="ignore"); w.writeheader(); w.writerows(rows)
print(C.Counter((r["class"], r["level"]) for r in rows))
