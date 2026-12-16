# pool.py out.json "description" pmid1 pmid2 ...  -> fetch PubMed records in given order
import sys,json,os
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from pm import fetch
out,desc,ids=sys.argv[1],sys.argv[2],sys.argv[3:]
recs=[]
for i in range(0,len(ids),50): recs+=fetch(ids[i:i+50])
o={p:i for i,p in enumerate(ids)}; recs.sort(key=lambda r:o[r['pmid']])
json.dump(dict(term=desc,count=len(recs),recs=recs),open(out,'w'),ensure_ascii=False,indent=1); print(len(recs))
