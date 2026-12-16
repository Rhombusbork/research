# epmc.py "query" n sort(CITED|DATE|RELEVANCE) [out.json]
import sys,json,urllib.request,urllib.parse
q,n,s=sys.argv[1],int(sys.argv[2]),sys.argv[3]
sort={"CITED":"CITED desc","DATE":"P_PDATE_D desc","RELEVANCE":""}[s]
u="https://www.ebi.ac.uk/europepmc/webservices/rest/search?"+urllib.parse.urlencode(dict(query=q,format="json",pageSize=n,resultType="core",sort=sort))
import time
for i in range(5):
    try: j=json.load(urllib.request.urlopen(u,timeout=40)); break
    except Exception as e: time.sleep(3*(i+1)); err=e
else: raise err
print("count",j["hitCount"])
recs=[]
for r in j["resultList"]["result"]:
    recs.append(dict(pmid=r.get("pmid",""),pmcid=r.get("pmcid",""),doi=r.get("doi",""),year=r.get("pubYear",""),title=r.get("title",""),journal=r.get("journalInfo",{}).get("journal",{}).get("title",r.get("bookOrReportDetails",{}).get("publisher","")),
      n_authors=len(r.get("authorList",{}).get("author",[])),cited=r.get("citedByCount",0),abstract=r.get("abstractText",""),ptype=r.get("pubTypeList",{}).get("pubType",[]),src=r.get("source","")))
    x=recs[-1]; print(x["pmid"] or x["doi"],x["year"],x["n_authors"],x["cited"],x["pmcid"] or '-',x["journal"][:25],'|',x["title"][:105])
if len(sys.argv)>4: json.dump(dict(query=q,sort=s,count=j["hitCount"],recs=recs),open(sys.argv[4],"w"),ensure_ascii=False,indent=1)
