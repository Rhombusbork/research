"""Europe PMC 검색. 사용: python3 -I 찾기.py 검색어N.tsv (묶음<TAB>검색어). b·d는 공개 전문만, 관련도 순 100편. 이미 기록된 검색어는 건너뛴다.
결과: data/검색/논문.jsonl(논문마다 한 줄, 처음 걸린 묶음·검색어 번호), data/검색/걸림.tsv(검색어 번호, id), 기록: 검색기록.tsv
받기는 3개씩 동시에, 쓰기는 차례로(검색어 순서가 늘 같다)."""
import sys,json,re,datetime,html,pathlib,time,urllib.parse as U,urllib.request as R
from concurrent.futures import ThreadPoolExecutor
h=pathlib.Path(__file__).resolve().parent; log=h/'검색기록.tsv'; J=h/'data/검색/논문.jsonl'; H=h/'data/검색/걸림.tsv'
if not log.exists(): log.write_text('번호\t날짜\t묶음\t곳\t검색어\t결과수\t받은수\t처음본수\n')
L=[l.split('\t') for l in log.read_text().splitlines()[1:]]; done={x[4] for x in L}; no=len(L)
seen={json.loads(l)['id'] for l in J.open()} if J.exists() else set()
def get(x):
    for k in range(2):
        try: return json.loads(R.urlopen(R.Request('https://www.ebi.ac.uk/europepmc/webservices/rest/search?format=json&resultType=core&pageSize=100&query='+U.quote(x[1]),headers={'User-Agent':'literature-search-script/1.0'}),timeout=25).read())
        except Exception as e: err=e; time.sleep(1)
    return err
c=lambda s: re.sub(r'\s+',' ',html.unescape(re.sub(r'<[^>]+>',' ',s or ''))).strip()
Q=[]
for l in open(sys.argv[1],encoding='utf-8'):
    if l.strip():
        g,q=l.rstrip('\n').split('\t')
        if g in 'bd' and 'OPEN_ACCESS' not in q: q=f'({q}) AND OPEN_ACCESS:y'
        if q not in done: Q.append((g,q)); done.add(q)
with ThreadPoolExecutor(3) as P:
    for (g,q),d in zip(Q,P.map(get,Q)):
        if isinstance(d,Exception): print('!!',q,d,flush=True); continue
        no+=1; rs=d['resultList']['result']; new=0
        with J.open('a') as f, H.open('a') as k:
            for r in rs:
                i=r.get('pmid') and 'PMID'+r['pmid'] or r.get('pmcid') or r.get('doi') or r['source']+r['id']
                k.write(f'{no}\t{i}\n')
                if i in seen: continue
                seen.add(i); new+=1
                f.write(json.dumps(dict(id=i,g=g,q=no,title=c(r.get('title')),abs=c(r.get('abstractText')),year=r.get('pubYear'),doi=r.get('doi'),pmid=r.get('pmid'),pmcid=r.get('pmcid'),oa=r.get('isOpenAccess'),auth=r.get('authorString'),journal=(r.get('journalInfo') or {}).get('journal',{}).get('title') or (r.get('bookOrReportDetails') or {}).get('publisher'),types=(r.get('pubTypeList') or {}).get('pubType'),src=r['source']),ensure_ascii=False)+'\n')
        with log.open('a') as f: f.write(f'{no}\t{datetime.date.today()}\t{g}\teuropepmc\t{q}\t{d["hitCount"]}\t{len(rs)}\t{new}\n')
        print(no,g,d['hitCount'],len(rs),new,q[:90],flush=True)
