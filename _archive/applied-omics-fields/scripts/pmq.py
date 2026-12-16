"""PubMed check: each line of queries.tsv = key<TAB>pubmed query. Prints top hit: PMID|1st author|journal|year|title|numbers in abstract."""
import urllib.request, urllib.error, urllib.parse, json, time, re, sys, xml.etree.ElementTree as ET
B="https://eutils.ncbi.nlm.nih.gov/entrez/eutils/"
def get(u):
    for k in range(6):
        time.sleep(0.6*(k+1))
        try: return urllib.request.urlopen(urllib.request.Request(u,headers={"User-Agent":"lit-check/1.0"}),timeout=30).read()
        except urllib.error.HTTPError as e:
            if e.code!=429: raise
    raise SystemExit("429 persists")
src=sys.argv[1]
import os
done={l.split("\t")[0] for l in open(sys.argv[2])} if os.path.exists(sys.argv[2]) else set()
out=open(sys.argv[2],"a")
rows=[l.rstrip("\n").split("\t") for l in open(src) if l.strip() and not l.startswith("#")]
for key,q in rows:
    if key in done: continue
    r=json.loads(get(B+"esearch.fcgi?db=pubmed&retmode=json&retmax=1&term="+urllib.parse.quote(q)))["esearchresult"]
    if not r["idlist"]: out.write(f"{key}\tNONE\t{r['count']}\t{q}\n"); continue
    pm=r["idlist"][0]; a=ET.fromstring(get(B+"efetch.fcgi?db=pubmed&retmode=xml&id="+pm)).find(".//PubmedArticle")
    t="".join(a.find(".//ArticleTitle").itertext()); j=a.findtext(".//Journal/ISOAbbreviation")
    y=a.findtext(".//JournalIssue/PubDate/Year") or (a.findtext(".//JournalIssue/PubDate/MedlineDate") or "")[:4]
    au=a.findtext(".//AuthorList/Author/LastName")
    ab=" ".join("".join(e.itertext()) for e in a.findall(".//AbstractText"))
    nums="; ".join(dict.fromkeys(m.group(0) for m in re.finditer(r"[^.;,]{0,40}\b\d{1,3}(,\d{3})+\b[^.;,]{0,30}|[^.;,]{0,40}\b\d{4,}\b(?! ?[-–])[^.;,]{0,30}",ab)))[:400]
    out.flush(); out.write(f"{key}\t{pm}\t{au}\t{j}\t{y}\t{t}\t{nums}\n")
