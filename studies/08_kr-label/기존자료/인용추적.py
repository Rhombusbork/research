"""핵심 논문을 인용한 논문을 PubMed 인용 연결(elink citedin)에서 받아 제목으로 거른다. 결과 data/검색/인용.tsv, 기록 검색기록.tsv(차수 cite)."""
import sys,json,re,time,datetime,csv,urllib.parse as U,urllib.request as R,pathlib
here=pathlib.Path(__file__).parent; log=here/'검색기록.tsv'
seeds=[('a','31544241','Song 2020'),('b','37330415','KAERS-BERT'),('c','26481350','SIDER 4'),('c','40179876','OnSIDES'),('c','29381145','TAC 2017'),('c','25361966','ADReCS'),('c','33006728','ADE Eval'),('c','40892374','Gisladottir'),('d','31704490','Kusch'),('d','32706718','중국 퀴놀론')]
def get(u):
    time.sleep(1); return json.loads(R.urlopen(R.Request(u,headers={'User-Agent':'literature-search-script/1.0'}),timeout=40).read())
K=re.compile(r'label|insert|SmPC|product characteristic|package|leaflet|Korea|Japan|Chin|Spanish|German|French|Ital|side effect (resource|database|dataset)|(dataset|database|corpus|knowledge base|ontology|resource).*(advers|side effect|drug)|(advers|side effect|ADR|ADE).*(dataset|database|corpus|knowledge base|ontology|resource)',re.I)
done=log.read_text(); only=sys.argv[1:]; out=open(here/'data/검색/인용.tsv','a' if only else 'w')  # 인자(PMID)를 주면 그것만 덧붙인다
for g,pm,n in seeds:
    if only and pm not in only: continue
    B='https://eutils.ncbi.nlm.nih.gov/entrez/eutils/'
    L=get(B+f'elink.fcgi?dbfrom=pubmed&linkname=pubmed_pubmed_citedin&id={pm}&retmode=json')['linksets'][0].get('linksetdbs',[])
    ids=L[0]['links'] if L else []; rows=[]
    for k in range(0,len(ids),150):
        s=get(B+'esummary.fcgi?db=pubmed&retmode=json&id='+','.join(map(str,ids[k:k+150])))['result']
        rows+=[dict(title=s[x]['title'],publication_year=int(s[x]['pubdate'][:4]),doi='PMID '+x) for x in s['uids']]
    hit=[r for r in rows if r['title'] and K.search(r['title'])]
    print(f'## {n} 인용 {len(rows)} 걸러 {len(hit)}')
    for r in hit:
        out.write(f"{g}\t{n}\t{r['publication_year']}\t{r['title']}\t{r['doi']}\n")
        if r['publication_year']>=2016: print('  ',r['publication_year'],r['title'][:130],(r['doi'] or '').replace('https://doi.org/',''))
    q=f'PMID {pm}({n})를 인용한 PubMed 논문'
    if q not in done: open(log,'a').write(f'{datetime.date.today()}\t{g}\tpubmed_citedin\t{q}\t{len(rows)}\t\tcite\n')
