"""Case survey for cases.md: PubMed query/sampling + PMC full-text data-availability classification.

usage:
  python survey.py sample  OUT.tsv            # §6 systematic search: tiered random sample (seed fixed)
  python survey.py query   OUT.tsv N "<q>"    # top-N by relevance for a targeted query (case expansion)
  python survey.py sample_more OUT.tsv PER SEED EXCLUDE.tsv   # add PER new papers/tier, skipping EXCLUDE pmids
  python survey.py ext_journals JOURNALS.tsv          # step 3: population journals + OpenAlex 2-yr mean citedness
  python survey.py sample_ext OUT.tsv JOURNALS.tsv PER SEED [EXCLUDE.tsv]  # step 3: tiers from citedness (top10%/next15%/rest), PER per tier
  python survey.py classify IN.tsv OUT.tsv    # fetch meta + PMC full text, auto-label; IN needs a pmid column
Labels (auto, then checked by hand): S1 public only · S2 public+own · S4 paid/controlled · OWN own only · E = new wet-lab/cohort work present.
"""
import urllib.request, urllib.error, urllib.parse, json, time, re, sys, random, csv, xml.etree.ElementTree as ET

B = "https://eutils.ncbi.nlm.nih.gov/entrez/eutils/"
def get(u, data=None):
    for k in range(5):  # NCBI: <=3 req/s without a key; back off on 429
        time.sleep(0.4 + 3 * k)
        req = urllib.request.Request(u, data=data, headers={"User-Agent": "lit-check/1.0"})
        try: return urllib.request.urlopen(req, timeout=60).read()
        except urllib.error.HTTPError as e:
            if e.code != 429 or k == 4: raise
def esearch(q, retstart=0, retmax=0, sort=""):
    u = B + "esearch.fcgi?db=pubmed&retmode=json&tool=litcheck&term=" + urllib.parse.quote(q) + f"&retstart={retstart}&retmax={retmax}" + (f"&sort={sort}" if sort else "")
    r = json.loads(get(u))["esearchresult"]; return int(r["count"]), r["idlist"]

BASE = ('(TCGA[tiab] OR "Cancer Genome Atlas"[tiab] OR cBioPortal[tiab] OR GENIE[tiab] OR "MSK-CHORD"[tiab] OR DepMap[tiab]) '
        'AND (survival[tiab] OR response[tiab]) AND 2024:2026[dp] AND pubmed pmc[sb] NOT review[pt]')
TIER_A = ["Nature", "Cell", "Science", "Nat Med", "Nat Genet", "Nat Cancer", "Cancer Cell", "Nat Biotechnol", "Nat Methods",
          "Cancer Discov", "J Clin Oncol", "Lancet Oncol", "JAMA Oncol", "Ann Oncol", "Nat Commun", "Genome Biol", "Immunity", "Sci Transl Med"]
TIER_B = ["Clin Cancer Res", "JCO Precis Oncol", "Br J Cancer", "NPJ Precis Oncol", "J Natl Cancer Inst", "Cancer Res", "Mol Cancer",
          "J Immunother Cancer", "Genome Med", "Cell Rep Med", "EBioMedicine", "Cell Rep", "Oncogene", "Int J Cancer", "Cancer Commun (Lond)",
          "JCO Clin Cancer Inform", "Brief Bioinform", "Bioinformatics", "Nucleic Acids Res", "Eur J Cancer", "ESMO Open", "Oncoimmunology",
          "J Hematol Oncol", "Mol Oncol", "Cancer"]
def jq(l): return "(" + " OR ".join(f'"{j}"[ta]' for j in l) + ")"
TIERS = {"A": f"{BASE} AND {jq(TIER_A)}", "B": f"{BASE} AND {jq(TIER_B)}", "C": f"{BASE} NOT {jq(TIER_A)} NOT {jq(TIER_B)}"}

def sample(out, per=20, seed=20261216, exclude=()):
    """exclude: PMIDs already sampled; per = new papers to add per tier (whole tier if population - excluded <= per)."""
    rnd = random.Random(seed); rows = []; ex = set(exclude)
    for t, q in TIERS.items():
        # split by quarter so every retstart stays < 10,000 (PubMed esearch cap)
        parts = []
        for y in (2024, 2025, 2026):
            for a, b in (("01", "03"), ("04", "06"), ("07", "09"), ("10", "12")):
                qq = q.replace("2024:2026[dp]", f"{y}/{a}:{y}/{b}[dp]"); n, _ = esearch(qq); parts.append((qq, n))
        tot = sum(n for _, n in parts); print(t, "population", tot, file=sys.stderr)
        got = set(); order = list(range(tot)); rnd.shuffle(order)
        for g in order:
            if len(got) >= per: break
            for qq, n in parts:
                if g < n:
                    _, ids = esearch(qq, retstart=g, retmax=1)
                    if ids and ids[0] not in ex and ids[0] not in got:
                        got.add(ids[0]); rows.append({"tier": t, "pop": tot, "pmid": ids[0]})
                    break
                g -= n
    w = csv.DictWriter(open(out, "w"), ["tier", "pop", "pmid"], delimiter="\t"); w.writeheader(); w.writerows(rows)

def query(out, n, q):
    tot, ids = esearch(q, retmax=n, sort="relevance"); print("hits", tot, file=sys.stderr)
    w = csv.writer(open(out, "w"), delimiter="\t"); w.writerow(["tier", "pop", "pmid"]); [w.writerow(["Q", tot, i]) for i in ids]

K = {
 "paid": r"flatiron|foundation medicine|tempus|caris|seer-medicare|optum|marketscan|truven|purchas|licen[cs]e agreement|commercially available data|cota ",
 "ctrl": r"dbgap|european genome-phenome|\bega\b|data access committee|controlled access|upon application|genie bpc|biopharma collaborative|uk biobank|hartwig",
 "own": r"reasonable request|upon request|on request|corresponding author|from the authors|not publicly available",
 "pub": r"\btcga\b|cancer genome atlas|\bgeo\b|gene expression omnibus|cbioportal|\bgdc\b|xena|depmap|\bgdsc\b|\bccle\b|\bicgc\b|publicly available|public database|zenodo|figshare|supplementar|genie|msk-chord|\bctrp\b|prism",
}
WET = r"western blot|qrt-pcr|rt-qpcr|real-time pcr|real-time quantitative|transfect|were cultured|cell culture|xenograft|mice were|immunohistochemi|sirna|shrna|cck-8|transwell|colony formation|flow cytometr|crispr knockout|wound healing"
COH = r"our hospital|our center|our centre|our institution|were enrolled|were recruited|were retrospectively collected|tissue samples were collected|prospectively collected|patients treated at"

def classify(inp, out):
    rows = list(csv.DictReader(open(inp), delimiter="\t")); pm = [r["pmid"] for r in rows]
    meta = {}
    for i in range(0, len(pm), 150):
        x = ET.fromstring(get(B + "efetch.fcgi", urllib.parse.urlencode({"db": "pubmed", "retmode": "xml", "tool": "litcheck", "id": ",".join(pm[i:i+150])}).encode()))
        for a in x.findall(".//PubmedArticle"):
            p = a.findtext(".//MedlineCitation/PMID")
            aff = " ".join(e.text or "" for e in a.findall(".//AffiliationInfo/Affiliation"))
            meta[p] = dict(au=a.findtext(".//AuthorList/Author/LastName") or "?", j=a.findtext(".//Journal/ISOAbbreviation") or "?",
                           y=a.findtext(".//JournalIssue/PubDate/Year") or (a.findtext(".//JournalIssue/PubDate/MedlineDate") or "?")[:4],
                           ti=" ".join("".join(a.find(".//ArticleTitle").itertext()).split()), kr="Y" if re.search(r"korea", aff, re.I) else "",
                           pmc=next((e.text for e in a.findall(".//ArticleIdList/ArticleId") if e.get("IdType") == "pmc"), ""))
    pmcs = [m["pmc"][3:] for m in meta.values() if m["pmc"]]; full = {}
    for i in range(0, len(pmcs), 20):
        try: x = ET.fromstring(get(B + "efetch.fcgi", urllib.parse.urlencode({"db": "pmc", "tool": "litcheck", "id": ",".join(pmcs[i:i+20])}).encode()))
        except Exception as e: print("pmc fetch fail", e, file=sys.stderr); continue
        for art in x.findall(".//article"):
            ids = {e.get("pub-id-type"): e.text for e in art.findall(".//article-meta/article-id")}
            p = ids.get("pmid"); da = ""
            if not p: continue
            for s in art.iter("sec"):
                ti = (s.findtext("title") or "").lower()
                if "data" in ti and ("avail" in ti or "access" in ti or "sharing" in ti):
                    da = " ".join("".join(s.itertext()).split()); break
            if not da:
                for n in art.iter():
                    if n.tag in ("notes", "fn-group", "back", "custom-meta-group"):
                        s = " ".join("".join(n.itertext()).split())
                        m = re.search(r"(data availability|availability of data|data sharing)[^\n]{0,500}", s, re.I)
                        if m: da = m.group(0); break
            body = " ".join("".join((art.find("body") if art.find("body") is not None else art).itertext()).split()).lower()
            meth = " ".join(" ".join("".join(x.itertext()).split()) for x in art.iter("sec") if re.search(r"method|material|experiment", (x.findtext("title") or ""), re.I)).lower()
            full[p] = (da, meth or body)
    res = []
    for r in rows:
        p = r["pmid"]; m = meta.get(p, {}); da, body = full.get(p, ("", ""))
        d = da.lower(); f = {k: bool(re.search(v, d)) for k, v in K.items()}
        wet = sorted(set(re.findall(WET, body))); coh = sorted(set(re.findall(COH, body)))
        if not body: lab = "NOFT"
        elif f["paid"]: lab = "S4"
        elif f["ctrl"]: lab = "S4c"
        elif f["pub"] and f["own"]: lab = "S2?"
        elif f["own"]: lab = "OWN?"
        elif f["pub"]: lab = "S1"
        else: lab = "?"
        res.append(dict(tier=r["tier"], pop=r["pop"], pmid=p, pmc=m.get("pmc", ""), y=m.get("y", ""), j=m.get("j", ""), au=m.get("au", ""), kr=m.get("kr", ""),
                        auto=lab, wet=len(wet), coh=len(coh), wetk=";".join(wet[:4]), cohk=";".join(coh[:3]), ti=m.get("ti", "")[:110], da=da[:400]))
    w = csv.DictWriter(open(out, "w"), list(res[0]), delimiter="\t"); w.writeheader(); w.writerows(res)

def ext_journals(out):
    """Step 3: every PMID in the BASE population -> journal ISSN (esummary) -> OpenAlex 2-yr mean citedness (IF-like). One row per journal."""
    pm = []
    for y in (2024, 2025, 2026):
        for a, b in (("01", "03"), ("04", "06"), ("07", "09"), ("10", "12")):
            _, ids = esearch(BASE.replace("2024:2026[dp]", f"{y}/{a}:{y}/{b}[dp]"), retmax=9999); pm += ids
    pm = list(dict.fromkeys(pm)); print("population", len(pm), file=sys.stderr); J = {}
    for i in range(0, len(pm), 300):
        r = json.loads(get(B + "esummary.fcgi", urllib.parse.urlencode({"db": "pubmed", "retmode": "json", "tool": "litcheck", "id": ",".join(pm[i:i+300])}).encode()))["result"]
        for p in r.get("uids", []):
            d = r[p]; k = d.get("source", "?"); j = J.setdefault(k, {"j": k, "issn": d.get("issn", ""), "eissn": d.get("essn", ""), "n": 0, "pmids": []})
            j["n"] += 1; j["pmids"].append(p)
    js = list(J.values()); iss = {}
    for j in js:
        for x in (j["issn"], j["eissn"]):
            if x: iss[x] = j
    keys = list(iss)
    for i in range(0, len(keys), 50):
        u = "https://api.openalex.org/sources?per-page=200&select=issn,summary_stats,display_name&filter=issn:" + "|".join(keys[i:i+50])
        for s in json.loads(get(u))["results"]:
            for x in s.get("issn") or []:
                if x in iss and "cit" not in iss[x]: iss[x]["cit"] = s["summary_stats"]["2yr_mean_citedness"]; iss[x]["h"] = s["summary_stats"]["h_index"]
    w = csv.writer(open(out, "w"), delimiter="\t"); w.writerow(["j", "issn", "eissn", "n", "cit2y", "h", "pmids"])
    for j in sorted(js, key=lambda j: -(j.get("cit") or -1)): w.writerow([j["j"], j["issn"], j["eissn"], j["n"], j.get("cit", ""), j.get("h", ""), ",".join(j["pmids"])])

def sample_ext(out, jfile, per, seed, exclude=()):
    """Tier journals by OpenAlex cit2y among journals with a value: top 10% = A, next 15% = B, rest/unknown = C. Random `per` PMIDs per tier."""
    js = list(csv.DictReader(open(jfile), delimiter="\t")); ranked = [j for j in js if j["cit2y"]]; n = len(ranked)
    tier = {j["j"]: ("A" if i < n * 0.10 else "B" if i < n * 0.25 else "C") for i, j in enumerate(ranked)}
    pool = {"A": [], "B": [], "C": []}
    for j in js:
        for p in j["pmids"].split(","): pool[tier.get(j["j"], "C")].append(p)
    rnd = random.Random(seed); ex = set(exclude); rows = []
    for t, ps in pool.items():
        ps = sorted(ps); rnd.shuffle(ps); got = [p for p in ps if p not in ex][:per]
        print(t, "journals", sum(1 for v in tier.values() if v == t), "papers", len(ps), file=sys.stderr)
        rows += [{"tier": t, "pop": len(ps), "pmid": p} for p in got]
    w = csv.DictWriter(open(out, "w"), ["tier", "pop", "pmid"], delimiter="\t"); w.writeheader(); w.writerows(rows)

if __name__ == "__main__":
    c = sys.argv[1]
    if c == "sample": sample(sys.argv[2])
    elif c == "sample_more":  # sample_more OUT.tsv PER SEED EXCLUDE.tsv
        sample(sys.argv[2], int(sys.argv[3]), int(sys.argv[4]), [r["pmid"] for r in csv.DictReader(open(sys.argv[5]), delimiter="\t")])
    elif c == "query": query(sys.argv[2], int(sys.argv[3]), sys.argv[4])
    elif c == "classify": classify(sys.argv[2], sys.argv[3])
    elif c == "ext_journals": ext_journals(sys.argv[2])
    elif c == "sample_ext":  # sample_ext OUT.tsv JOURNALS.tsv PER SEED [EXCLUDE.tsv]
        ex = [r["pmid"] for r in csv.DictReader(open(sys.argv[6]), delimiter="\t")] if len(sys.argv) > 6 else ()
        sample_ext(sys.argv[2], sys.argv[3], int(sys.argv[4]), int(sys.argv[5]), ex)
