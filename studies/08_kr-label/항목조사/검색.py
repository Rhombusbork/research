"""검색어를 API에 넣고 결과를 data/검색/에, 기록을 검색기록.tsv에 남긴다. 사용: python3 검색.py 검색어.tsv
검색어.tsv 한 줄: 묶음<TAB>곳<TAB>검색어. 이미 기록된 (곳, 검색어)는 건너뛴다."""
import sys, json, re, time, datetime, html, urllib.parse as U, urllib.request as R, pathlib
here = pathlib.Path(__file__).parent; log = here/'검색기록.tsv'; out = here/'data/검색/결과.tsv'
UA = {'User-Agent': 'literature-search-script/1.0'}
def get(u):
    time.sleep(1)
    return R.urlopen(R.Request(u, headers=UA), timeout=25).read().decode('utf-8', 'replace')
def pubmed(q):
    b = 'https://eutils.ncbi.nlm.nih.gov/entrez/eutils/'
    d = json.loads(get(b+'esearch.fcgi?db=pubmed&retmode=json&retmax=25&sort=relevance&term='+U.quote(q)))['esearchresult']
    ids = d['idlist']
    if not ids: return int(d['count']), []
    s = json.loads(get(b+'esummary.fcgi?db=pubmed&retmode=json&id='+','.join(ids)))['result']
    return int(d['count']), [(s[i]['title'], s[i]['pubdate'][:4], 'https://pubmed.ncbi.nlm.nih.gov/'+i) for i in ids]
def github(q):
    d = json.loads(get('https://api.github.com/search/repositories?per_page=15&q='+U.quote(q)))
    time.sleep(6)
    return d['total_count'], [(r['full_name']+' — '+(r['description'] or ''), r['pushed_at'][:4], r['html_url']) for r in d['items']]
def huggingface(q):
    d = json.loads(get('https://huggingface.co/api/datasets?limit=25&search='+U.quote(q)))
    return len(d), [(r['id'], (r.get('lastModified') or r.get('createdAt') or '')[:4], 'https://huggingface.co/datasets/'+r['id']) for r in d]
def zenodo(q):
    d = json.loads(get('https://zenodo.org/api/records?size=15&q='+U.quote(q)))['hits']
    return d['total'], [(r['metadata']['title'], r['metadata'].get('publication_date', '')[:4], r['links'].get('self_html', '')) for r in d['hits']]
def datagokr(q):
    t = get('https://www.data.go.kr/tcs/dss/selectDataSetList.do?perPage=20&keyword='+U.quote(q))
    it = re.findall(r'href="(/data/\d+/[a-zA-Z]+\.do)[^"]*"[^>]*>(.*?)</a>', t, re.S)
    n = re.search(r'총\s*(?:<[^>]+>\s*)*([\d,]+)', t)
    seen = {}
    for h, x in it:
        x = re.sub(r'\s+', ' ', html.unescape(re.sub('<[^>]+>', ' ', x))).strip()
        if x: seen.setdefault('https://www.data.go.kr'+h, x)
    return int(n[1].replace(',', '')) if n else len(seen), [(x, '', u) for u, x in seen.items()]
def cinii(q):
    d = json.loads(get('https://cir.nii.ac.jp/opensearch/all?format=json&count=20&q='+U.quote(q)))
    return int(d.get('opensearch:totalResults', 0)), [(r['title'], (r.get('prism:publicationDate') or '')[:4], r['link']['@id']) for r in d.get('items', [])]
F = dict(cinii=cinii, pubmed=pubmed, github=github, huggingface=huggingface, zenodo=zenodo, datagokr=datagokr)
if not log.exists(): log.write_text('날짜\t묶음\t곳\t검색어\t결과수\t남긴것\t차수\n')
done = {tuple(l.split('\t')[2:4]) for l in log.read_text().splitlines()}
seen = {l.split('\t')[-1] for l in out.read_text().splitlines()} if out.exists() else set()
# 곳마다 스레드 하나: 서로 다른 서버는 동시에, 같은 서버는 차례로 (요청 간격 유지)
import threading, collections
lock = threading.Lock(); jobs = collections.defaultdict(list)
for l in open(sys.argv[1], encoding='utf-8'):
    if l.strip():
        g, p, q = l.rstrip('\n').split('\t')
        if (p, q) not in done: jobs[p].append((g, q))
def work(p):
    for g, q in jobs[p]:
        try: n, rows = F[p](q)
        except Exception as e: print(f'!! {p} {q}: {e}', flush=True); continue
        with lock:
            print(f'## {g} {p} | {q} | {n}')
            with log.open('a') as f: f.write(f'{datetime.date.today()}\t{g}\t{p}\t{q}\t{n}\t\t{pathlib.Path(sys.argv[1]).stem}\n')
            with out.open('a') as f:
                for t, y, u in rows:
                    t = re.sub(r'\s+', ' ', t)
                    f.write(f'{g}\t{p}\t{q}\t{t}\t{y}\t{u}\n')
                    if u not in seen: print(f'  {y} {t[:120]} {u.split("//")[1].replace("pubmed.ncbi.nlm.nih.gov/","PMID ")}', flush=True)
                    seen.add(u)
ts = [threading.Thread(target=work, args=(p,)) for p in jobs]
[t.start() for t in ts]; [t.join() for t in ts]
