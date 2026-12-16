import sys,json,time,urllib.request,urllib.parse,xml.etree.ElementTree as ET
B="https://eutils.ncbi.nlm.nih.gov/entrez/eutils/"
def get(u,tries=6):
    for i in range(tries):
        try:
            with urllib.request.urlopen(u,timeout=60) as r: return r.read()
        except Exception as e:
            time.sleep(2*(i+1)); err=e
    raise err
def search(term,mindate,maxdate,n=20,sort="relevance"):
    q=urllib.parse.urlencode(dict(db="pubmed",term=term,mindate=mindate,maxdate=maxdate,datetype="pdat",retmax=n,sort=sort,retmode="json"))
    j=json.loads(get(B+"esearch.fcgi?"+q)); return int(j["esearchresult"]["count"]),j["esearchresult"]["idlist"]
def fetch(ids):
    time.sleep(0.5)
    x=ET.fromstring(get(B+"efetch.fcgi?db=pubmed&retmode=xml&id="+",".join(ids)))
    out=[]
    for a in x.findall(".//PubmedArticle"):
        g=lambda p:(a.find(p).text if a.find(p) is not None else "")
        ab=" ".join("".join(e.itertext()) for e in a.findall(".//Abstract/AbstractText"))
        ids_={i.get("IdType"):i.text for i in a.findall("./PubmedData/ArticleIdList/ArticleId")}
        out.append(dict(pmid=g(".//PMID"),title="".join(a.find(".//ArticleTitle").itertext()),year=g(".//PubDate/Year") or g(".//PubDate/MedlineDate")[:4],
          journal=g(".//Journal/Title"),n_authors=len(a.findall(".//AuthorList/Author")),doi=ids_.get("doi",""),pmcid=ids_.get("pmc",""),
          ptype=[p.text for p in a.findall(".//PublicationType")],abstract=ab))
    return out
if __name__=="__main__":
    term,mn,mx,n,sort,outf=sys.argv[1:7]
    c,ids=search(term,mn,mx,int(n),sort)
    recs=fetch(ids) if ids else []
    order={p:i for i,p in enumerate(ids)}; recs.sort(key=lambda r:order[r["pmid"]])
    json.dump(dict(term=term,mindate=mn,maxdate=mx,sort=sort,count=c,recs=recs),open(outf,"w"),ensure_ascii=False,indent=1)
    print("count",c,"got",len(recs))
