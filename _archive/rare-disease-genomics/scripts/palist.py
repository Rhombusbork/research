"""Prior-art list search: queries.tsv (key<TAB>axis<TAB>pubmed query) -> hits.tsv (key,count,pmid,1st author,journal,year,title), top N per query. Resumes by key."""
import urllib.request, urllib.error, urllib.parse, json, time, sys, os, xml.etree.ElementTree as ET
B="https://eutils.ncbi.nlm.nih.gov/entrez/eutils/"; N=int(sys.argv[3]) if len(sys.argv)>3 else 15
def get(u):
    for k in range(6):
        time.sleep(0.5*(k+1))
        try: return urllib.request.urlopen(urllib.request.Request(u,headers={"User-Agent":"lit-check/1.0"}),timeout=30).read()
        except urllib.error.HTTPError as e:
            if e.code!=429: raise
    raise SystemExit("429 persists")
done={l.split("\t")[0] for l in open(sys.argv[2])} if os.path.exists(sys.argv[2]) else set()
out=open(sys.argv[2],"a")
for l in open(sys.argv[1]):
    if not l.strip() or l.startswith("key\t") or l.startswith("#"): continue
    key,axis,q=l.rstrip("\n").split("\t")
    if key in done: continue
    r=json.loads(get(B+"esearch.fcgi?db=pubmed&retmode=json&sort=relevance&retmax=%d&term="%N+urllib.parse.quote(q)))["esearchresult"]
    if not r["idlist"]: out.write(f"{key}\t{r['count']}\tNONE\n"); out.flush(); continue
    root=ET.fromstring(get(B+"efetch.fcgi?db=pubmed&retmode=xml&id="+",".join(r["idlist"])))
    for a in root.findall(".//PubmedArticle"):
        pm=a.findtext(".//PMID"); t="".join(a.find(".//ArticleTitle").itertext())
        j=a.findtext(".//Journal/ISOAbbreviation"); y=a.findtext(".//JournalIssue/PubDate/Year") or (a.findtext(".//JournalIssue/PubDate/MedlineDate") or "")[:4]
        au=(a.findtext(".//AuthorList/Author/LastName") or "")+" "+(a.findtext(".//AuthorList/Author/Initials") or "")
        out.write(f"{key}\t{r['count']}\t{pm}\t{au}\t{j}\t{y}\t{t}\n")
    out.flush()
