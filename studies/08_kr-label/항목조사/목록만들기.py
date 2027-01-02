"""포함번호.json + 볼것.tsv + 논문.jsonl → 논문목록.tsv. 묶음별 수와 마지막 5개 검색어의 새 포함 비율도 잰다."""
import json,pathlib,collections
h=pathlib.Path(__file__).resolve().parent
V=[l.rstrip('\n').split('\t') for l in open(h/'data/검색/볼것.tsv')]; R={json.loads(l)['id']:json.loads(l) for l in open(h/'data/검색/논문.jsonl')}
S=json.load(open(h/'포함번호.json')); rows=[]; used=set()
for g in 'abcde':
    for n in S[g]:
        i=V[n-1][0]; assert i not in used,(n,i); used.add(i); rows.append((g,R[i]))
for g,i in S.get('추가',[]):
    assert i not in used,i
    used.add(i); rows.append((g,R[i]))
rows.sort(key=lambda x:x[0])
c=lambda s:str(s or '').replace('\t',' ')
with open(h/'논문목록.tsv','w') as f:
    f.write('id\t묶음\t저자\t제목\t학술지\t연도\tdoi\tpmid\tpmcid\t검색어번호\n')
    for g,r in rows: f.write('\t'.join([r['id'],g,c(r['auth']),c(r['title']),c(r['journal']),c(r['year']),c(r['doi']),c(r['pmid']),c(r['pmcid']),str(r['q'])])+'\n')
n=collections.Counter(g for g,_ in rows); p=collections.Counter(g for g,r in rows if r['pmcid']); print('포함',dict(n),'a~d 합',sum(n[g] for g in 'abcd'),'| PMC 번호 있음',dict(p))
Q=[l.rstrip('\n').split('\t') for l in open(h/'검색기록.tsv')][1:]
for g in 'abcd':
    q=[int(x[0]) for x in Q if x[2]==g]; k=collections.Counter(r['q'] for _,r in rows if r['q'] in q); new=sum(k[x] for x in q[-5:]); before=sum(k[x] for x in q[:-5])
    print(g,'검색어',len(q),'마지막 5개 새 포함',new,'/',before,f'= {100*new/max(before,1):.1f}%',{x:k[x] for x in q[-5:]})
