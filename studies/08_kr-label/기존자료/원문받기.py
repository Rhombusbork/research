"""후보 자료의 소개 페이지를 data/원문/에 글로 저장한다. robots.txt가 막으면 건너뛴다. 사용: python3 -I 원문받기.py [이름 주소 ...]"""
import sys, re, html, json, pathlib, urllib.request as R, urllib.parse as U, urllib.robotparser as P
from concurrent.futures import ThreadPoolExecutor
out = pathlib.Path(__file__).resolve().parent/'data/원문'; UA = {'User-Agent': 'literature-search-script/1.0'}
GH = 'https://raw.githubusercontent.com/'
L = {
 'sider': 'http://sideeffects.embl.de/', 'sider_dl': 'http://sideeffects.embl.de/download/',
 'pvlens': GH+'GSK-Global-Safety/pvlens/HEAD/README.md', 'amia2026': GH+'jlpainter/AMIA2026/HEAD/README.md',
 'onsides': GH+'tatonetti-lab/onsides/HEAD/README.md', 'ctade': GH+'ds4dh/CT-ADE/HEAD/README.md',
 'sgml2sql': GH+'YUKI-ENT/SGML2SQL/HEAD/README.md', 'dart': GH+'PRAISELab-PicusLab/DART/HEAD/README.md',
 'sidekick': 'https://zenodo.org/api/records/17779317', 'farmatox': 'https://zenodo.org/api/records/25165131', 'applsci': 'https://zenodo.org/api/records/5336700',
 'eu2026': 'https://arxiv.org/abs/2603.26544', 'eu2026_html': 'https://arxiv.org/html/2603.26544',
 'dur': 'https://www.data.go.kr/data/15059486/openapi.do', 'eyak': 'https://www.data.go.kr/data/15075057/openapi.do',
 'kids_raw': 'https://www.data.go.kr/data/15167358/fileData.do', 'kids_year': 'https://www.data.go.kr/data/15089543/fileData.do',
 'adrecs': 'http://bioinf.xmu.edu.cn/ADReCS/', 'protect': 'https://www.ema.europa.eu/en/news/protect-project-pharmacovigilance-achieves-key-objectives',
 'snd': 'https://snd.se/en/catalogue/dataset/2022-157-1/1', 'kaersbert_gh': 'https://api.github.com/search/repositories?q=KAERS-BERT',
}
def go(x):
    n, u = x
    try:
        s = U.urlsplit(u)
        if 'api.' not in s.netloc and 'raw.' not in s.netloc and '/api/' not in u:
            r = P.RobotFileParser()
            try: r.parse(R.urlopen(R.Request(f'{s.scheme}://{s.netloc}/robots.txt', headers=UA), timeout=15).read().decode('utf-8','replace').splitlines())
            except Exception: r.allow_all = True
            if not r.can_fetch(UA['User-Agent'], u): return n, 'robots 막음'
        t = R.urlopen(R.Request(u, headers=UA), timeout=40).read().decode('utf-8', 'replace')
        if t.lstrip()[:1] == '<':
            t = re.sub(r'(?is)<(script|style)\b.*?</\1>', ' ', t); t = re.sub(r'(?i)</(p|tr|li|h\d|div)>|<br[^>]*>', '\n', t)
            t = html.unescape(re.sub(r'<[^>]+>', ' ', t)); t = re.sub(r'[ \t\r\xa0]+', ' ', t); t = re.sub(r'\n\s*\n+', '\n', t)
        elif t.lstrip()[:1] == '{':
            d = json.loads(t); t = json.dumps(d, ensure_ascii=False, indent=1)
        (out/(n+'.txt')).write_text(t); return n, len(t)
    except Exception as e: return n, f'!! {e}'
a = sys.argv[1:]; items = list(zip(a[::2], a[1::2])) or list(L.items())
for r in ThreadPoolExecutor(8).map(go, items): print(*r)
