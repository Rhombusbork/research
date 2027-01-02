"""기존자료_보고서.md의 숫자가 자료목록·실제행·검색기록에서 나온 것인지 대조한다. 사용: python3 보고서대조.py"""
import re,csv,pathlib,collections,sys
H=pathlib.Path(__file__).resolve().parent
t=(H/'기존자료_보고서.md').read_text()
main,app=t.split('## 부록')
T=list(csv.DictReader(open(H/'자료목록.tsv'),delimiter='\t')); Q=list(csv.DictReader(open(H/'검색기록.tsv'),delimiter='\t'))
c=collections.Counter(x['곳'] for x in Q); g=collections.Counter(x['묶음'] for x in Q)
rows=[l.rstrip('\n').split('\t') for l in open(H/'data/검색/결과.tsv')]
F=[x for x in T if x['묶음'] in('c','d','c·d')]
med=[x for x in F if x['용어체계'].startswith('MedDRA') and '안 함' not in x['용어체계']]
freq=[x['이름'] for x in F if re.match(r'y(?!\(추출)|쌍의',x['빈도'])]
both=[x['이름'] for x in F if x['이름'] in freq and x['근거문장'].startswith('y')]
hits=collections.Counter()
for x in Q: hits[x['곳']]+=int(x['결과수'] or 0)
E={'자료 수':(f'찾은 자료 {len(T)}개',t),'국내 검색':(f'국내 허가사항 쪽 검색 {g["a"]}회',t),'전체 검색':(f'모두 {len(Q)}회',app),
 '묶음':(f'국내 허가사항 {g["a"]}회, 국내 부작용 신고 {g["b"]}회, 외국 라벨 {g["c"]}회, 영어가 아닌 라벨 {g["d"]}회',app),
 '외국 쪽':(f'연구 {len(F)}개를',main),'MedDRA':(f'{len(med)}개가 MedDRA',main),'빈도':(f'중국 퀴놀론 자료',main),
 '빈도 수':(f') {len(freq)}개다',main),'겹침':(f'{len(rows):,}줄에서 링크가 같은 것을 합치면 {len({r[-1] for r in rows})}개',app),'핵심 논문':(f'핵심 논문 {c["pubmed_citedin"]}편',app)}
for k,l in [('pubmed','PubMed(NCBI'),('web','웹 검색'),('github','GitHub'),('huggingface','Hugging'),('zenodo','Zenodo'),('datagokr','공공데이터포털'),('pubmed_citedin','PubMed 인용'),('cinii','CiNii')]:
    L=[x for x in app.splitlines() if x.startswith('| '+l)]; E[k]=(f'| {c[k]} | {hits[k]:,} |',L[0] if L else '')
bad=[(k,a) for k,(a,b) in E.items() if a not in b]
if both: bad.append(('빈도와 문장을 둘 다 담은 자료가 있음',both))
# 본문의 나머지 숫자: 목록이나 실제행에 글자 그대로 있어야 한다
src=(H/'자료목록.tsv').read_text()+''.join(p.read_text() for p in (H/'실제행').glob('*.md'))
S=re.sub(r'(?<=\d),(?=\d)','',src); own={str(len(T)),str(g['a']),str(len(F)),str(len(med)),str(len(freq))}
body=re.sub(r'\]\([^)]*\)|`[^`]*`','',main); n=0
for m in re.finditer(r'\d[\d,]*(?:[.-]\d+)*',body):
    x=m[0].rstrip(',').replace(',','')
    if re.match(r'\n?$',body[max(0,m.start()-1):m.start()]) and body[m.end():m.end()+2]=='. ': continue  # 번호 목록
    n+=1
    if x not in own and not re.search(r'(?<![\d.])'+re.escape(x)+r'(?!\d)',S): bad.append(('출처 못 찾은 숫자',body[max(0,m.start()-15):m.end()+10]))
links=[l for l in re.findall(r'\]\(([^)]+)\)',t) if not l.startswith('http')]
bad+=[('없는 파일',l) for l in links if not (H/l).exists()]
L=[l for l in re.findall(r'\]\((http[^)]+)\)',t) if l not in src]; bad+=[('목록에 없는 링크',l) for l in L]
print(f'계산 값 {len(E)}개, 본문 숫자 {n}개, 어긋남 {len(bad)} · 본문 {len(re.sub(chr(10)+"+",chr(10),re.sub(r"[(]http[^)]*[)]","",main)))}자'); print(*bad,sep='\n'); print(freq,len(med))
sys.exit(bool(bad))
