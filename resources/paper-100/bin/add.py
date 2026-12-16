# add.py < spec : spec = "key: value" lines for papers.tsv columns, a line '---', then the note (notes/<id>.md). Appends one TSV row.
import sys,os
here=os.path.dirname(os.path.abspath(__file__)); base=os.path.join(here,'..')
txt=sys.stdin.read(); head,note=txt.split('\n---\n',1)
kv={}
for l in head.strip().split('\n'):
    k,v=l.split(':',1); kv[k.strip()]=v.strip().replace('\t',' ')
cols=open(os.path.join(base,'papers.tsv')).readline().rstrip('\n').split('\t')
miss=[c for c in cols if c not in kv]
if miss: sys.exit('missing: '+','.join(miss))
ids=[l.split('\t')[0] for l in open(os.path.join(base,'papers.tsv'))][1:]
if kv['id'] in ids: sys.exit('duplicate id')
open(os.path.join(base,'papers.tsv'),'a').write('\t'.join(kv[c] for c in cols)+'\n')
os.makedirs(os.path.join(base,'notes'),exist_ok=True)
n=note.strip('\n')+'\n'
if n.count('\n')>40: sys.exit('note > 40 lines')
open(os.path.join(base,'notes',kv['id']+'.md'),'w').write(n); print('ok',kv['id'],n.count('\n'),'lines')
