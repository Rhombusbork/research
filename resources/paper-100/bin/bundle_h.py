# bundle_h.py -> raw/H.json : random control. PubMed (Europe PMC 503 on 2026-12-16), pdat 2023-2026,
# PMC open-access subset, journal articles minus non-research types; seed 20261216 offsets into pub_date order.
import sys,os,json,random,time,urllib.parse
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from pm import get,fetch,B
T=('"pubmed pmc open access"[filter] AND journal article[pt] NOT (review[pt] OR systematic review[pt] OR meta-analysis[pt] OR editorial[pt] OR letter[pt] OR comment[pt] OR news[pt] OR published erratum[pt] OR retraction of publication[pt] OR case reports[pt] OR guideline[pt] OR preprint[pt])')
import calendar,datetime
def cnt(a,b,retstart=0,retmax=0):
    q=urllib.parse.urlencode(dict(db="pubmed",term=T,mindate=a,maxdate=b,datetype="pdat",retstart=retstart,retmax=retmax,sort="pub_date",retmode="json"))
    time.sleep(0.35); r=json.loads(get(B+"esearch.fcgi?"+q))["esearchresult"]; return int(r["count"]),r["idlist"]
END=datetime.date(2026,12,16)
months=[(y,m) for y in range(2023,2027) for m in range(1,13) if datetime.date(y,m,1)<=END]
mc={}
for y,m in months:
    last=min(datetime.date(y,m,calendar.monthrange(y,m)[1]),END)
    mc[(y,m)]=cnt(f"{y}/{m:02d}/01",last.strftime("%Y/%m/%d"))[0]
rnd=random.Random(20261216); picks=[]; daycache={}
while len(picks)<20:
    (y,m)=rnd.choices(months,weights=[mc[k] for k in months])[0]
    if (y,m) not in daycache:
        last=min(calendar.monthrange(y,m)[1],(END.day if (y,m)==(2026,12) else 99))
        daycache[(y,m)]=[(d,cnt(f"{y}/{m:02d}/{d:02d}",f"{y}/{m:02d}/{d:02d}")[0]) for d in range(1,last+1)]
    days=daycache[(y,m)]; d,dc=rnd.choices(days,weights=[c for _,c in days])[0]
    k=rnd.randrange(min(dc,9999)); _,ids=cnt(f"{y}/{m:02d}/{d:02d}",f"{y}/{m:02d}/{d:02d}",k,1)
    if ids and ids[0] not in [p[0] for p in picks]: picks.append((ids[0],f"{y}-{m:02d}-{d:02d}",k,dc)); print(picks[-1])
recs=fetch([p[0] for p in picks]); o={p[0]:i for i,p in enumerate(picks)}; recs.sort(key=lambda r:o[r["pmid"]])
json.dump(dict(term=T,dates="2023-01-01..2026-12-16 pdat",total=sum(mc.values()),month_counts={f"{y}-{m:02d}":mc[(y,m)] for y,m in months},
  method="seed 20261216: month ~ count-weighted, day ~ count-weighted, uniform offset within day (pub_date order); first 10 used, rest spares in order",
  picks=[dict(pmid=a,day=b,offset=c,day_count=e) for a,b,c,e in picks],recs=recs),open(os.path.join(os.path.dirname(os.path.abspath(__file__)),"..","raw","H.json"),"w"),ensure_ascii=False,indent=1)
for r in recs: print(r["pmid"],r["year"],r["pmcid"] or "-",r["journal"][:30],"|",r["title"][:90])
