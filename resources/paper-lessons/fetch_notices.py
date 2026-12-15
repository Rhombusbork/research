"""Pick the next batch of retraction candidates and fetch their retraction notices from PubMed in three E-utilities calls (elink, PMC efetch, PubMed efetch).
Rule (default 2026-12-15): honest-error reasons only (no paper mill, misconduct, fabrication, falsification, duplication,
plagiarism, fake/compromised peer review), original paper 2010+, retraction PMID present, not already in lessons.yaml or notices.tsv.
Order: computational-relevant reasons first (Error in Analyses, Results Not Reproducible, Error in Data, Error in Methods), newest first,
alternating 약리·독성 / 유전. Appends to candidates/notices.tsv; prints informative notices (>= 250 chars) truncated.
Usage: python3 -I fetch_notices.py [N=40]"""
import csv, re, sys, urllib.request, urllib.parse, xml.etree.ElementTree as ET
from pathlib import Path
D = Path(__file__).resolve().parent
N = int(sys.argv[1]) if len(sys.argv) > 1 else 40
BAD = re.compile(r"Paper Mill|Misconduct|Fabrication|Falsification|Duplication|Plagiarism|Peer Review|Rogue|Computer-Aided|Euphemisms|Sabotage|Forged|Lack of IRB")
GOOD = ["Error in Analyses", "Results Not Reproducible", "Error in Data", "Error in Methods"]
done = set(re.findall(r"rw(\d+)", (D / "lessons.yaml").read_text(encoding="utf-8")))
NT = D / "candidates" / "notices.tsv"
if NT.exists(): done |= {r["record_id"] for r in csv.DictReader(open(NT, encoding="utf-8"), delimiter="\t")}
rows = [r for r in csv.DictReader(open(D / "candidates" / "retractions_honest_error.tsv", encoding="utf-8"), delimiter="\t")
        if r["retraction_pmid"].strip() not in ("", "0") and not BAD.search(r["other_reasons"]) and r["record_id"] not in done
        and re.search(r"(\d{4})$", r["original_date"]) and int(r["original_date"][-4:]) >= 2010]
key = lambda r: (min([GOOD.index(x) for x in r["honest_reasons"].split(";") if x in GOOD] or [9]), -int(r["original_date"][-4:]))
groups = [sorted([r for r in rows if r["group"] == g], key=key) for g in ("약리·독성", "유전")]
pool = [x for pair in zip(*groups) for x in pair][:250]
E = "https://eutils.ncbi.nlm.nih.gov/entrez/eutils/"
def post(url, data):
    return urllib.request.urlopen(urllib.request.Request(url, data=urllib.parse.urlencode(data, doseq=True).encode(),
                                  headers={"User-Agent": "research-collector/0.1"}), timeout=90).read()
# notice text: PMC body when the notice is in PMC (open-access journals), else PubMed abstract. Three calls in total.
links = ET.fromstring(post(E + "elink.fcgi", {"dbfrom": "pubmed", "db": "pmc", "id": [r["retraction_pmid"] for r in pool]}))
pmc = {}
for ls in links.iter("LinkSet"):
    src = ls.findtext("IdList/Id")
    ids_ = [x.text for x in ls.iter("Id")][1:]
    if src and ids_: pmc[src] = ids_[0]
pick = [r for r in pool if r["retraction_pmid"] in pmc][:N]
pick += [r for r in pool if r not in pick][:max(0, N - len(pick))]
txt = {}
pm = [pmc[r["retraction_pmid"]] for r in pick if r["retraction_pmid"] in pmc]
if pm:
    for a in ET.fromstring(post(E + "efetch.fcgi", {"db": "pmc", "id": pm, "retmode": "xml"})).iter("article"):
        pid = next((x.text for x in a.iter("article-id") if x.get("pub-id-type") in ("pmid",)), None)
        body = " ".join("".join(b.itertext()) for b in a.iter("body"))
        if pid: txt[pid] = body.strip()
rest = [r["retraction_pmid"] for r in pick if not txt.get(r["retraction_pmid"])]
if rest:
    for a in ET.fromstring(post(E + "efetch.fcgi", {"db": "pubmed", "id": rest, "rettype": "abstract", "retmode": "xml"})).iter("PubmedArticle"):
        txt[a.findtext(".//PMID")] = " ".join("".join(t.itertext()) for t in a.iter("AbstractText")).strip()
new = not NT.exists()
with open(NT, "a", encoding="utf-8", newline="") as f:
    w = csv.writer(f, delimiter="\t")
    if new: w.writerow(["record_id", "group", "original_date", "journal", "title", "doi", "pmid", "retraction_pmid", "honest_reasons", "notice"])
    for r in pick:
        w.writerow([r["record_id"], r["group"], r["original_date"], r["journal"], r["title"], r["doi"], r["pmid"],
                    r["retraction_pmid"], r["honest_reasons"], re.sub(r"\s+", " ", txt.get(r["retraction_pmid"], ""))])
inf = [r for r in pick if len(txt.get(r["retraction_pmid"], "")) >= 250]
print(f"picked {len(pick)} · notices with text {sum(1 for r in pick if txt.get(r['retraction_pmid']))} · informative {len(inf)}")
for r in inf:
    print(f"\n[rw{r['record_id']}] {r['group']} {r['original_date'][-4:]} {r['journal']} | {r['title'][:110]} | doi {r['doi']} | {r['honest_reasons']}")
    print("   " + re.sub(r"\s+", " ", txt[r["retraction_pmid"]])[:650])
