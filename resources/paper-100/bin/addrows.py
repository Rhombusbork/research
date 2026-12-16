# addrows.py bundle "pmid:Y|N:note" ...  -> appends to selection.tsv with metadata from PubMed esummary (scores '-')
import sys,json,urllib.request,os,time
b=sys.argv[1]; items=[a.split(':',2) for a in sys.argv[2:]]
ids=",".join(i[0] for i in items)
for k in range(5):
    try: j=json.load(urllib.request.urlopen("https://eutils.ncbi.nlm.nih.gov/entrez/eutils/esummary.fcgi?db=pubmed&retmode=json&id="+ids,timeout=40))['result'];break
    except Exception as e: time.sleep(3)
out=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','selection.tsv')
with open(out,'a') as o:
    for n,(p,sel,note) in enumerate(items,1):
        r=j[p]; aid={x['idtype']:x['value'] for x in r['articleids']}
        t=r['title']+(f" [{note}]" if note else "")
        o.write("\t".join([b,str(n),p,aid.get('doi','-'),r['pubdate'][:4],aid.get('pmc','-'),'-','-','-','-','-','-',sel,t])+"\n")
        print(b,n,p,sel,r['pubdate'][:4],aid.get('pmc','-'),t[:90])
