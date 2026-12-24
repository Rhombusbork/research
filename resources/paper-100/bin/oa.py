# oa.py "title_and_abstract boolean" "extra filter" n out.json  (OpenAlex, relevance order)
import sys,json,urllib.request,urllib.parse,time
q,flt,n,out=sys.argv[1],sys.argv[2],int(sys.argv[3]),sys.argv[4]
f="title_and_abstract.search:"+q+",publication_year:2018-2026,type:article"+(","+flt if flt else "")
u="https://api.openalex.org/works?"+urllib.parse.urlencode({"filter":f,"per-page":n,"sort":"relevance_score:desc"})
for i in range(5):
    try: j=json.load(urllib.request.urlopen(u,timeout=40)); break
    except Exception as e: time.sleep(3); err=e
else: raise err
def ab(inv):
    if not inv: return ""
    w={}
    for k,v in inv.items():
        for p in v: w[p]=k
    return " ".join(w[i] for i in sorted(w))
recs=[]
for r in j["results"]:
    ids=r.get("ids",{})
    recs.append(dict(pmid=(ids.get("pmid","") or "").split("/")[-1],doi=(r.get("doi") or "").replace("https://doi.org/",""),pmcid=(ids.get("pmcid","") or "").split("/")[-1],
      oa=r.get("open_access",{}).get("is_oa",False),year=str(r.get("publication_year","")),title=r.get("display_name") or "",journal=((r.get("primary_location") or {}).get("source") or {}).get("display_name",""),
      n_authors=len(r.get("authorships",[])),cited=r.get("cited_by_count",0),abstract=ab(r.get("abstract_inverted_index")),openalex=r["id"]))
    x=recs[-1]; print(x["doi"] or x["openalex"],x["year"],x["n_authors"],x["cited"],"OA" if x["oa"] else "-",x["journal"][:25] if x["journal"] else "","|",x["title"][:100])
json.dump(dict(filter=f,count=j["meta"]["count"],recs=recs),open(out,"w"),ensure_ascii=False,indent=1)
print("count",j["meta"]["count"])
