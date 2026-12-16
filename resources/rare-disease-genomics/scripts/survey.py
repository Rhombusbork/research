"""Rare-disease copy of precision-oncology/scripts/survey.py (same design, rare-disease query/tiers/keywords). Case survey for cases.md: PubMed query/sampling + PMC full-text data-availability classification.

usage:
  python survey.py sample  OUT.tsv            # §6 systematic search: tiered random sample (seed fixed)
  python survey.py extend PREV.tsv OUT.tsv     # extra tiered draws (seed 20261217), skipping PMIDs in PREV
  python survey.py query   OUT.tsv N "<q>"    # top-N by relevance for a targeted query (case expansion)
  python survey.py classify IN.tsv OUT.tsv    # fetch meta + PMC full text, auto-label; IN needs a pmid column
Labels (auto, then checked by hand): S1 public only · S2 public+own · S4 paid/controlled · OWN own only · E = new wet-lab/cohort work present.
"""
import urllib.request, urllib.error, urllib.parse, json, time, re, sys, random, csv, xml.etree.ElementTree as ET

B = "https://eutils.ncbi.nlm.nih.gov/entrez/eutils/"
def get(u, data=None):
    for k in range(6):
        time.sleep(0.5 * (k + 1))
        try:
            req = urllib.request.Request(u, data=data, headers={"User-Agent": "lit-check/1.0"})
            return urllib.request.urlopen(req, timeout=60).read()
        except urllib.error.HTTPError as e:
            if e.code != 429: raise
    raise SystemExit("429 persists")
def esearch(q, retstart=0, retmax=0, sort=""):
    u = B + "esearch.fcgi?db=pubmed&retmode=json&tool=litcheck&term=" + urllib.parse.quote(q) + f"&retstart={retstart}&retmax={retmax}" + (f"&sort={sort}" if sort else "")
    r = json.loads(get(u))["esearchresult"]; return int(r["count"]), r["idlist"]

BASE = ('(gnomAD[tiab] OR ClinVar[tiab] OR DECIPHER[tiab] OR "UK Biobank"[tiab] OR "100,000 Genomes"[tiab] OR "Genomics England"[tiab] '
        'OR "Deciphering Developmental Disorders"[tiab] OR "All of Us"[tiab] OR GTEx[tiab] OR "1000 Genomes"[tiab] OR "Matchmaker Exchange"[tiab] OR "Undiagnosed Diseases Network"[tiab]) '
        'AND ("rare disease*"[tiab] OR Mendelian[tiab] OR "monogenic"[tiab] OR "developmental disorder*"[tiab] OR "diagnostic yield"[tiab] OR pathogenic[tiab]) '
        'AND 2024:2026[dp] AND pubmed pmc[sb] NOT review[pt]')
TIER_A = ["Nature", "Cell", "Science", "Nat Med", "Nat Genet", "N Engl J Med", "Lancet", "JAMA", "Nat Commun", "Genome Biol",
          "Am J Hum Genet", "Sci Transl Med", "Nat Biotechnol", "Nat Methods", "Cell Genom", "Lancet Neurol", "Nat Rev Genet", "Neuron"]
TIER_B = ["Genome Med", "Genet Med", "Hum Mol Genet", "J Med Genet", "Eur J Hum Genet", "Hum Mutat", "Genome Res", "Brain",
          "Bioinformatics", "Nucleic Acids Res", "Brief Bioinform", "NPJ Genom Med", "HGG Adv", "PLoS Genet", "eLife", "Cell Rep",
          "Neurology", "Hum Genet", "Am J Med Genet A", "Clin Genet", "Orphanet J Rare Dis", "Genet Med Open", "Circ Genom Precis Med",
          "J Am Soc Nephrol", "Kidney Int"]
def jq(l): return "(" + " OR ".join(f'"{j}"[ta]' for j in l) + ")"
TIERS = {"A": f"{BASE} AND {jq(TIER_A)}", "B": f"{BASE} AND {jq(TIER_B)}", "C": f"{BASE} NOT {jq(TIER_A)} NOT {jq(TIER_B)}"}

def sample(out, per=20, seed=20261216):
    rnd = random.Random(seed); rows = []
    for t, q in TIERS.items():
        # split by quarter so every retstart stays < 10,000 (PubMed esearch cap)
        parts = []
        for y in (2024, 2025, 2026):
            for a, b in (("01", "03"), ("04", "06"), ("07", "09"), ("10", "12")):
                qq = q.replace("2024:2026[dp]", f"{y}/{a}:{y}/{b}[dp]"); n, _ = esearch(qq); parts.append((qq, n))
        tot = sum(n for _, n in parts); print(t, "population", tot, file=sys.stderr)
        picks = sorted(rnd.sample(range(tot), min(per, tot)))
        for g in picks:
            for qq, n in parts:
                if g < n:
                    _, ids = esearch(qq, retstart=g, retmax=1); rows.append({"tier": t, "pop": tot, "pmid": ids[0]}); break
                g -= n
    w = csv.DictWriter(open(out, "w"), ["tier", "pop", "pmid"], delimiter="\t"); w.writeheader(); w.writerows(rows)

def extend(prev, out, add="A:14,B:6,C:32", seed=20261217):
    """extra draws from the same tier populations (new seed), excluding PMIDs already in prev; for growing the on-topic count"""
    have = {r["pmid"] for r in csv.DictReader(open(prev), delimiter="\t")}; rnd = random.Random(seed); rows = []
    for t, k in (x.split(":") for x in add.split(",")):
        q = TIERS[t]; parts = []
        for y in (2024, 2025, 2026):
            for a, b in (("01", "03"), ("04", "06"), ("07", "09"), ("10", "12")):
                qq = q.replace("2024:2026[dp]", f"{y}/{a}:{y}/{b}[dp]"); n, _ = esearch(qq); parts.append((qq, n))
        tot = sum(n for _, n in parts); print(t, "population", tot, file=sys.stderr); got = 0
        for g0 in rnd.sample(range(tot), tot):
            if got >= int(k): break
            g = g0
            for qq, n in parts:
                if g < n:
                    _, ids = esearch(qq, retstart=g, retmax=1)
                    if ids and ids[0] not in have: have.add(ids[0]); rows.append({"tier": t, "pop": tot, "pmid": ids[0]}); got += 1
                    break
                g -= n
    w = csv.DictWriter(open(out, "w"), ["tier", "pop", "pmid"], delimiter="\t"); w.writeheader(); w.writerows(rows)

def query(out, n, q):
    tot, ids = esearch(q, retmax=n, sort="relevance"); print("hits", tot, file=sys.stderr)
    w = csv.writer(open(out, "w"), delimiter="\t"); w.writerow(["tier", "pop", "pmid"]); [w.writerow(["Q", tot, i]) for i in ids]

K = {
 "paid": r"hgmd professional|licen[cs]e agreement|purchas|commercially available data|genedx data|invitae|ambry",
 "ctrl": r"dbgap|european genome-phenome|\bega\b|data access committee|controlled access|upon application|uk biobank|genomics england|100,000 genomes|research environment|all of us|deciphering developmental|\bddd\b|application to|access agreement|undiagnosed diseases network",
 "own": r"reasonable request|upon request|on request|corresponding author|from the authors|not publicly available|patient privacy|consent does not",
 "pub": r"gnomad|clinvar|decipher|gtex|1000 genomes|\bomim\b|publicly available|public database|zenodo|figshare|supplementar|spliceai|alphamissense|\bgeo\b|github",
}
WET = r"western blot|qrt-pcr|rt-qpcr|real-time pcr|transfect|were cultured|cell culture|mice were|zebrafish|minigene|fibroblasts|immunohistochemi|sirna|knock-?in|patch[- ]clamp|xenopus|drosophila|luciferase|rna-seq was performed|sanger sequencing confirmed|segregation"
COH = r"our hospital|our center|our centre|our institution|were enrolled|were recruited|proband|family members|pedigree|consanguineous|informed consent was obtained|patients were referred|cohort of \d+ (patients|families|individuals)"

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

if __name__ == "__main__":
    c = sys.argv[1]
    if c == "sample": sample(sys.argv[2])
    elif c == "extend": extend(sys.argv[2], sys.argv[3], *(sys.argv[4:5]))
    elif c == "query": query(sys.argv[2], int(sys.argv[3]), sys.argv[4])
    elif c == "classify": classify(sys.argv[2], sys.argv[3])
