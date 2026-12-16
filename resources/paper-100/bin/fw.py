import json,sys
rec=json.load(open('raw/openalex_130.json'))['records']
rows={l.split('\t')[0]:l.rstrip('\n').split('\t') for l in open('order.tsv') if l.startswith('P')}
for pid in sys.argv[1:]:
    r=rows[pid]; pm=r[2]; o=rec.get(pm)
    print(pid, pm, json.dumps(o,ensure_ascii=False) if o else 'NO-OA')
