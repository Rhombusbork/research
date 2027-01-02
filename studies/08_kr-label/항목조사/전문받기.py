"""논문목록.tsv에서 PMC 번호가 있는 논문의 전문 XML을 Europe PMC에서 받는다. 3개씩, 있으면 건너뜀. 실패는 data/전문/실패.tsv."""
import csv,pathlib,time,urllib.request as R
from concurrent.futures import ThreadPoolExecutor
h=pathlib.Path(__file__).resolve().parent; D=h/'data/전문'; D.mkdir(parents=True,exist_ok=True)
T=[r['pmcid'] for r in csv.DictReader(open(h/'논문목록.tsv'),delimiter='\t',quoting=csv.QUOTE_NONE) if r['pmcid'] and not (D/(r['pmcid']+'.xml')).exists()]
def one(p):
    for k in range(3):
        try:
            b=R.urlopen(R.Request(f'https://www.ebi.ac.uk/europepmc/webservices/rest/{p}/fullTextXML',headers={'User-Agent':'literature-search-script/1.0'}),timeout=40).read()
            (D/(p+'.xml')).write_bytes(b); time.sleep(.7); return None
        except Exception as e: err=e; time.sleep(2*(k+1)); 
        if '404' in str(err): break
    return f'{p}\t{err}\n'
with ThreadPoolExecutor(3) as P: bad=[x for x in P.map(one,T) if x]
(D/'실패.tsv').write_text(''.join(bad)); print('요청',len(T),'실패',len(bad),'받은 전체',len(list(D.glob('*.xml'))))
