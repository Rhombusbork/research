# ft.py PMCID out.txt : fetch PMC JATS full text (1 external call), write a condensed reading file (not committed).
import sys,re,urllib.request,time,xml.etree.ElementTree as ET
pmc,out=sys.argv[1],sys.argv[2]
u="https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id="+pmc.replace('PMC','')
for i in range(5):
    try: x=urllib.request.urlopen(u,timeout=90).read(); break
    except Exception as e: time.sleep(3*(i+1)); err=e
else: raise err
open(out.replace('.txt','.xml'),'wb').write(x)
r=ET.fromstring(x); a=r.find('.//article') if r.tag!='article' else r
def T(e):
    if e is None: return ''
    t=re.sub(r'\s+',' ',''.join(e.itertext())).strip()
    t=re.sub(r'\\documentclass.*?\\begin\{document\}','',t); t=t.replace('\\end{document}','')
    return t
fm=a.find('.//front'); L=[]
L.append('TITLE: '+T(fm.find('.//article-title')))
L.append('JOURNAL: '+T(fm.find('.//journal-title'))+' | YEAR: '+(T(fm.find('.//pub-date/year')))+' | DOI: '+T(fm.find('.//article-id[@pub-id-type="doi"]')))
au=fm.findall('.//contrib[@contrib-type="author"]'); aff=fm.findall('.//aff')
L.append(f'N_AUTHORS: {len(au)} | N_AFF_ELEMENTS: {len(aff)}')
L.append('AFFS: '+' || '.join(T(x)[:120] for x in aff[:12]))
L.append('ABSTRACT: '+T(fm.find('.//abstract')))
body=a.find('.//body')
KEEP=re.compile(r'method|material|data|code|software|availab|contribut|implement|approach|experiment|design|procedure|limitation|conclu|discussion|result|summary|overview|introduc',re.I)
def secs(e,depth=0):
    for s in e.findall('./sec'):
        t=T(s.find('./title')); txt=' '.join(T(p) for p in s.findall('./p'))
        yield depth,t,txt
        yield from secs(s,depth+1)
if body is None or len(T(body))<500: L.append('BODY: (no body in XML) '+T(body)[:500])
else:
    tot=len(T(body)); L.append(f'BODY_CHARS: {tot}')
    L.append('OUTLINE: '+' / '.join(('-'*d)+t for d,t,_ in secs(body) if t))
    for d,t,txt in secs(body):
        if not txt: continue
        lim=1400 if re.search(r'method|material|data|availab|code|contribut|limitation',t,re.I) else 550
        L.append(f'\n## {t}\n'+txt[:lim]+(' …' if len(txt)>lim else ''))
bk=a.find('.//back')
if bk is not None:
    for s in bk.iter():
        if s.tag in('sec','fn-group','notes','ack'):
            t=T(s.find('./title')) if s.find('./title') is not None else s.tag
            if re.search(r'availab|contribut|code|data|fund|competing|declar',t+T(s)[:80],re.I): L.append(f'\n## BACK {t}\n'+T(s)[:900])
    L.append('N_REFS: '+str(len(bk.findall('.//ref'))))
txt='\n'.join(L); open(out,'w').write(txt); print(len(txt),'chars')
