# replace.py label n_keep : redo select.py ordering for one bundle label, keeping only papers with PMC full text.
# Previously selected papers without full text -> N + excluded.tsv; next in the same order fills in.
import random,sys,os,datetime
lab,n=sys.argv[1],int(sys.argv[2]); here=os.path.dirname(os.path.abspath(__file__))
f=os.path.join(here,'..','selection.tsv'); L=[l.rstrip('\n').split('\t') for l in open(f)]
rows=sorted([r for r in L[1:] if r[0]==lab],key=lambda r:int(r[1]))
rnd=random.Random(20261216); tb={r[2]:rnd.random() for r in rows}
srt=sorted(rows,key=lambda r:(-int(r[11]),-int(r[4] or 0),tb[r[2]]))
keep=[r[2] for r in srt if r[5]!='-'][:n]
ex=open(os.path.join(here,'..','excluded.tsv'),'a')
for r in L[1:]:
    if r[0]!=lab: continue
    new='Y' if r[2] in keep else 'N'
    if r[12]=='Y' and new=='N': ex.write(f"{r[2]}\t{lab}\tPMC 전문 없음(이 환경에서 열리는 전문은 PMC뿐) → 같은 규칙의 다음 순번으로 대체\t2026-12-17\n"); print('out',r[2],r[13][:60])
    if r[12]=='N' and new=='Y': r[13]+=' [대체 충원: 전문 없는 편 대신 다음 순번]'; print('in ',r[2],r[13][:60])
    r[12]=new
open(f,'w').write('\n'.join('\t'.join(r) for r in L)+'\n')
