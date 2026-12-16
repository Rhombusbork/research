import sys,csv,statistics as st
rows=list(csv.DictReader(open('papers.tsv'),delimiter='\t'))
a=int(sys.argv[1]) if len(sys.argv)>1 else 1
b=int(sys.argv[2]) if len(sys.argv)>2 else 999
rows=[r for r in rows if a<=int(r['id'][1:])<=b]
SEL=[r for r in rows if r['batch'] not in ('H','R')]
def mval(r,hi=False):
    v=r['M']
    if '|' in v: return int(v.split('|')[1 if hi else 0])
    return None if v in ('—','') else int(v)
print('n=%d 선별군=%d 대조군H=%d R=%d'%(len(rows),len(SEL),
  sum(1 for r in rows if r['batch']=='H'),sum(1 for r in rows if r['batch']=='R')))
for lab,g in (('전체',rows),('선별군',SEL),('H',[r for r in rows if r['batch']=='H'])):
    lo=[mval(r) for r in g]; hi=[mval(r,1) for r in g]
    k=[x for x in lo if x is not None]
    if not k: continue
    print('%-4s M분포 %s | M>=7 저:%d/%d(%.0f%%) 고:%d/%d(%.0f%%)'%(lab,
      {v:k.count(v) for v in sorted(set(k),reverse=True)},
      sum(1 for x in lo if x and x>=7),len(g),100*sum(1 for x in lo if x and x>=7)/len(g),
      sum(1 for x in hi if x and x>=7),len(g),100*sum(1 for x in hi if x and x>=7)/len(g)))
au=[int(r['n_authors']) for r in rows if r['n_authors'].isdigit()]
print('저자 중앙값 %s · 1~2인 %d/%d(%.0f%%)'%(st.median(au),sum(1 for x in au if x<=2),len(au),100*sum(1 for x in au if x<=2)/len(au)))
g={}
for r in rows: g[r['genre']]=g.get(r['genre'],0)+1
print('장르',{k:g[k] for k in sorted(g)})
def frac(name,f): 
    n=sum(1 for r in rows if f(r)); print('%s %d/%d(%.0f%%)'%(name,n,len(rows),100*n/len(rows)))
frac('전제 P0~P4 전부 O',lambda r:all(r[p]=='O' for p in 'P0 P1 P2 P3 P4'.split()))
frac('계산 결정성(code_role에 결론)',lambda r:'결론' in r['code_role'])
frac('판본 축 O',lambda r:r['version_axis'].startswith('예'))
frac('한 숫자 O',lambda r:r['one_number'] not in ('—','없음',''))
frac('could_i Y계열',lambda r:r['could_i'].endswith('Y'))
frac('M2 미확인(—)',lambda r:'M2 —' in r['M_basis'])
frac('M2 X(평균 미만)',lambda r:'M2 X' in r['M_basis'])
frac('A<7',lambda r:r['A'].isdigit() and int(r['A'])<7)
print('M>=7 이면서 A<7:',[r['id'] for r in rows if (mval(r) or 0)>=7 and r['A'].isdigit() and int(r['A'])<7])

# could_i x FWCI 교차표
import json,os
oa=json.load(open('raw/openalex_130.json'))['records']
pm={l.split('\t')[0]:l.split('\t')[2] for l in open('order.tsv').read().strip().split('\n')[1:]}
cell={}
for r in rows:
    f=(oa.get(pm.get(r['id'],''),{}) or {}).get('fwci')
    k=('Y' if r['could_i'].endswith('Y') else 'N', '모름' if f is None else ('>=1' if f>=1 else '<1'))
    cell.setdefault(k,[]).append(r['id'])
print('could_i x FWCI:')
for k in sorted(cell): print('  %-3s %-4s %2d  %s'%(k[0],k[1],len(cell[k]),' '.join(cell[k])))
