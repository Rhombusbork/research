"""제목·초록 규칙으로 뺄 것을 먼저 빼고, b·d는 무작위 표본(씨앗 20270102)을 뽑아 data/검색/볼것.tsv에 쓴다."""
import json,re,random,collections,pathlib
h=pathlib.Path(__file__).resolve().parent
R=[json.loads(l) for l in open(h/'data/검색/논문.jsonl')]
OUT=[('백신',r'vaccin|immuni[sz]ation'),('동물·세포',r'\b(mice|mouse|rats?|in vitro|veterinary|dogs|cats)\b'),('계획서',r'protocol'),('한약 등',r'herbal|traditional chinese|acupunct|massage|homeopath|supplement|probiotic'),('비약물',r'surgery|surgical|stent|radiotherapy alone|device|implant|exercise|psychotherap|stimulation|yoga|transfusion'),('증례·정정',r'case report|case series|^(correction|corrigendum|erratum|retract)|^reply|^response to|comment on|letter'),('개별보고',r'FAERS|VigiBase|JADER|EudraVigilance|KAERS|spontaneous|pharmacovigilance|disproportionality|Yellow Card|individual case')]
p=collections.defaultdict(list); n=collections.Counter(); t0=set()
for r in R:
    k=re.sub(r'\W','',r['title'].lower()); g=r['g']
    if g in 'ek': p[g].append(r); continue
    w=next((a for a,x in OUT if re.search(x,r['title'],re.I)),None) or ('중복' if k in t0 else None) or (None if r['abs'] else '초록 없음') or ('프리프린트' if r['src']=='PPR' and g in 'bd' else None)
    t0.add(k); r['why']=w; n[g,w]+=1
    if not w: p[g].append(r)
random.seed(20270102)
for g in 'bd': print(g,'표집 틀',len(p[g])); p[g]=random.sample(p[g],min(130,len(p[g])))
with open(h/'data/검색/볼것.tsv','w') as f:
    for g in 'abcdek':
        for r in p[g]: f.write(f"{r['id']}\t{g}\t{r['year']}\t{'P' if r['pmcid'] else '-'}\t{r['title']}\n")
print({g:len(p[g]) for g in p}); print(sorted(n.items(),key=str))
