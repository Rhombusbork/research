# quick PubMed listing: q.py "term" [n] [sort]
import sys,json
sys.path.insert(0,__import__('os').path.dirname(__file__))
from pm import search,fetch
t=sys.argv[1]; n=int(sys.argv[2]) if len(sys.argv)>2 else 15; s=sys.argv[3] if len(sys.argv)>3 else "relevance"
c,ids=search(t,"1990","2026",n,s); print("count",c)
for r in (fetch(ids) if ids else []): print(r['pmid'],r['year'],r['n_authors'],r['pmcid'] or '-',r['journal'][:30],'|',r['title'][:110])
