# usage: select.py bundle file n_pool n_keep [s2_zero_ranks,comma] [manual overrides rank:S1=0 ...]
import json,re,sys,random,os
b,f,npool,nkeep=sys.argv[1],sys.argv[2],int(sys.argv[3]),int(sys.argv[4])
s2zero=set(int(x) for x in sys.argv[5].split(',') if x) if len(sys.argv)>5 else set()
ov={}
for a in sys.argv[6:]:
    k,v=a.split(':');ov.setdefault(int(k),{}).update(dict([v.split('=')]))
d=json.load(open(f)); rows=[]
for r in d['recs']: r['pmid']=r.get('pmid') or r.get('doi') or r['title'][:40]
for i,r in enumerate(d['recs'][:npool],1):
    ab=r['abstract']
    s=dict(S1=int(bool(re.search(r'USPTO|Open Reaction Database|\bORD\b|publicly available|public (data|database)|\bGEO\b|\bSRA\b|PRIDE|Reaxys|PubChem|Zenodo|figshare|benchmark data|MassBank|GNPS|CASMI',ab,re.I))),
      S2=0 if i in s2zero else 1,
      S3=int(bool(re.search(r'github|open[- ]source|code (is|are) (freely |publicly )?available|available at http|zenodo',ab,re.I))),
      S4=int(bool(re.search(r'\d+(\.\d+)?\s?%|\b(AUC|R2|R\^2|accuracy|RMSE|MAE)\b[^.]{0,40}\d',ab))),
      S5=int(bool(r['pmcid'])))
    for k,v in ov.get(i,{}).items(): s[k]=int(v)
    rows.append(dict(rank=i,**r,**s,score=sum(s.values())))
rnd=random.Random(20261216); [r.__setitem__('tb',rnd.random()) for r in rows]
srt=sorted(rows,key=lambda r:(-r['score'],-int(r['year'] or 0),r['tb']))
keep={r['pmid'] for r in srt[:nkeep]}
out=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','selection.tsv')
new=not os.path.exists(out)
with open(out,'a') as o:
    if new: o.write('bundle\tpool_rank\tpmid\tdoi\tyear\tpmcid\tS1\tS2\tS3\tS4\tS5\tscore\tselected\ttitle\n')
    for r in rows:
        o.write('\t'.join(map(str,[b,r['rank'],r['pmid'],r['doi'],r['year'],r['pmcid'] or '-',r['S1'],r['S2'],r['S3'],r['S4'],r['S5'],r['score'],'Y' if r['pmid'] in keep else 'N',r['title']]))+'\n')
for r in srt: print('Y' if r['pmid'] in keep else 'N',r['score'],r['year'],r['pmid'],r['title'][:80])
