import urllib.request, urllib.parse, json, time, re, xml.etree.ElementTree as ET
B="https://eutils.ncbi.nlm.nih.gov/entrez/eutils/"
def get(u):
    time.sleep(0.4); return urllib.request.urlopen(urllib.request.Request(u,headers={"User-Agent":"lit-check/1.0"}),timeout=30).read()
titles=open(__file__.replace("pm.py","titles.txt")).read().strip().split("\n")
ids=[]
for t in titles:
    q=urllib.parse.quote(t+"[ti]")
    r=json.loads(get(B+f"esearch.fcgi?db=pubmed&retmode=json&tool=litcheck&term={q}"))
    l=r["esearchresult"]["idlist"]; ids.append(l[0] if l else None)
ok=[i for i in ids if i]
x=ET.fromstring(get(B+"efetch.fcgi?db=pubmed&retmode=xml&tool=litcheck&id="+",".join(ok)))
info={}
for a in x.findall(".//PubmedArticle"):
    pm=a.findtext(".//PMID"); j=a.findtext(".//Journal/ISOAbbreviation"); y=a.findtext(".//JournalIssue/PubDate/Year") or a.findtext(".//JournalIssue/PubDate/MedlineDate")
    ab=" ".join("".join(e.itertext()) for e in a.findall(".//AbstractText")).lower()
    au=a.findtext(".//AuthorList/Author/LastName")
    keys=[k for k in ["tcga","cancer genome atlas","publicly available","public data","cbioportal","depmap","geo","in-house","our institution","flatiron","foundation medicine","genie","msk-impact","clinical trial","we generated","we sequenced","prospective"] if k in ab]
    info[pm]=(au,j,y,keys)
for t,i in zip(titles,ids):
    print(i, "|", *(info.get(i,("?","?","?",[]))), "|", t[:70])
