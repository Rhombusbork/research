import urllib.request, urllib.parse, json, time, re, xml.etree.ElementTree as ET, sys
B="https://eutils.ncbi.nlm.nih.gov/entrez/eutils/"
def get(u):
    time.sleep(0.4); return urllib.request.urlopen(urllib.request.Request(u,headers={"User-Agent":"lit-check/1.0"}),timeout=40).read()
fix=["Martinez-Jimenez F[au] AND compendium[ti]","Thorsson V[au] AND Immunity[ta] AND 2018[dp]","Litchfield K[au] AND checkpoint inhibition[ti]","Liu J[au] AND clinical data resource[ti] AND TCGA","Chowell D[au] AND checkpoint blockade efficacy[ti]","Auslander N[au] AND Nat Med[ta] AND 2018[dp]"]
ids=[]
for q in fix:
    r=json.loads(get(B+"esearch.fcgi?db=pubmed&retmode=json&tool=litcheck&term="+urllib.parse.quote(q)))
    ids.append(r["esearchresult"]["idlist"][:1])
fixed=[i[0] for i in ids if i and i[0] not in ("35690832","37735162")]
base="25594174 28104840 28052254 33857424 34019806 25822800 29141660 36513065 38831056 38637658 34552244 31160815 35122049 33763651 35944502 33828294 35773542 37744307 35120664 30643254 39506116".split()
allp=fixed+base
x=ET.fromstring(get(B+"efetch.fcgi?db=pubmed&retmode=xml&tool=litcheck&id="+",".join(fixed)))
for a in x.findall(".//PubmedArticle"):
    print("FIX", a.findtext(".//PMID"), a.findtext(".//AuthorList/Author/LastName"), a.findtext(".//Journal/ISOAbbreviation"), a.findtext(".//JournalIssue/PubDate/Year"), "|", a.findtext(".//ArticleTitle")[:60])
pmc={}
for p in allp:
    r=json.loads(get(B+f"elink.fcgi?dbfrom=pubmed&db=pmc&linkname=pubmed_pmc&retmode=json&tool=litcheck&id={p}"))
    try: pmc[p]="PMC"+r["linksets"][0]["linksetdbs"][0]["links"][0]
    except Exception: pass
for p in allp:
    c=pmc.get(p)
    if not c: print(p,"| no PMC"); continue
    try:
        t=ET.fromstring(get(B+f"efetch.fcgi?db=pmc&tool=litcheck&id={c[3:]}"))
    except Exception as e: print(p,c,"| fetch fail"); continue
    txt=""
    for s in t.iter("sec"):
        ti=(s.findtext("title") or "").lower()
        if "data" in ti and ("avail" in ti or "access" in ti):
            txt=" ".join("".join(s.itertext()).split()); break
    if not txt:
        for n in t.iter():
            if n.tag in("notes","fn-group","back"):
                s=" ".join("".join(n.itertext()).split())
                m=re.search(r"(data availability|availability of data)[^.]{0,400}",s,re.I)
                if m: txt=m.group(0); break
    print(p,c,"|",txt[:330] if txt else "DA section not found")
