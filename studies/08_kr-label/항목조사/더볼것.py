"""세 번째 이후 검색에서 처음 나온 논문을 거르기.py와 같은 규칙으로 걸러 보여 준다(묶음마다, 공개 전문 P). 사용: 더볼것.py 시작번호"""
import json,re,sys,pathlib
h=pathlib.Path(__file__).resolve().parent; s=(h/'거르기.py').read_text(); OUT=eval(re.search(r'^OUT=(\[.*\])$',s,re.M)[1])
R=[json.loads(l) for l in open(h/'data/검색/논문.jsonl')]; seen={re.sub(r'\W','',r['title'].lower()) for r in R if r['q']<int(sys.argv[1])}
with open(h/'data/검색/더볼것.tsv','w') as f:
    for r in R:
        k=re.sub(r'\W','',r['title'].lower())
        if r['q']<int(sys.argv[1]) or k in seen or not r['abs'] or any(re.search(x,r['title'],re.I) for _,x in OUT) or (r['g'] in 'bcd' and not r['pmcid']): continue
        seen.add(k); f.write(f"{r['id']}\t{r['g']}\t{r['q']}\t{'P' if r['pmcid'] else '-'}\t{r['title']}\n")
