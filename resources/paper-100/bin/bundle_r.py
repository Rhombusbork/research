# bundle_r.py : revived control R = one random dropped (selected=N) paper per selection bundle, seed 20261216.
# Each bundle's dropped pool is shuffled with the seeded RNG; the first paper with PMC full text is taken.
# A's dropped rows have no PMID until resolved by the A rule; RESOLVED maps (bundle,pool_rank) -> PMID,PMCID.
import random,os,sys
RESOLVED={('A','11'):('28991255','PMC5659952'),('A','13'):('27527408','PMC4990706')}  # site-designated papers: 2018 Junior Ben-David (Nat Genet 2017), 2017 Junior Yu (Nat Commun 2016)
here=os.path.dirname(os.path.abspath(__file__)); f=os.path.join(here,'..','selection.tsv')
L=[l.rstrip('\n').split('\t') for l in open(f)][1:]
groups=['A','B','C1','C2','C5','D','E','F','G','I']
key=lambda b:b.split('-')[0]
sel={r[2] for r in L if r[12]=='Y'}
rnd=random.Random(20261216); out=[]
for g in groups:
    pool=sorted({(r[2] if r[2] not in ('-','') else r[0]+r[1]):r for r in L if key(r[0])==g and r[12]=='N' and r[2] not in sel}.values(),key=lambda r:(r[0],int(r[1])))
    order=rnd.sample(pool,len(pool)); tried=[]
    for r in order:
        r=list(r)
        if (r[0],r[1]) in RESOLVED: r[2],r[5]=RESOLVED[(r[0],r[1])]
        if r[2] in ('-','') : tried.append(r[0]+r[1]+'(PMID 미확정)'); print('UNRESOLVED',g,r[0],r[1],r[13][:60]); break
        if r[5]!='-': out.append(r); break
        tried.append(r[2])
    print(g,len(pool),'skipped(no PMC):',tried,'->',r[0],r[2],r[13][:70])
with open(f,'a') as o:
    for i,r in enumerate(out,1):
        o.write('\t'.join(['R',str(i)]+r[2:12]+['Y',r[13]+f' [revived from {r[0]}]'])+'\n')
