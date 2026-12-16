"""PK-DB 유전형 재고 집계 + cyp2d6 기질별 분석단위 재집계 (2026-12-11)."""
import csv, collections, sys
SRC='resources/lit-sweep/round2/pkdb_genotype_rows.tsv'
rows=list(csv.DictReader(open(SRC),delimiter='\t'))
agg=collections.defaultdict(lambda:{'rows':0,'st':set(),'n':0,'ch':set()})
for r in rows:
    a=agg[r['measurement_type']]; a['rows']+=1; a['st'].add(r['study_sid'])
    try:a['n']+=int(r['group_count'])
    except ValueError:pass
    if r['choice'] not in ('None',''): a['ch'].add(r['choice'])
print("measurement_type\tstudies\tgroups\tsubjects\tdistinct")
for k,a in sorted(agg.items(),key=lambda x:-len(x[1]['st'])):
    print(f"{k}\t{len(a['st'])}\t{a['rows']}\t{a['n']}\t{len(a['ch'])}")
SUB={'Streetman1999':'dextromethorphan','Abduljalil2010':'dextromethorphan','Chen2017':'dextromethorphan',
 'Dorado2017':'dextromethorphan','Gaedigk2013':'dextromethorphan','Schoedel2012':'dextromethorphan',
 'Qiu2016':'dextromethorphan','Tseng1996':'codeine','Molanaei2010':'codeine','Wu2014':'codeine',
 'Bae2014':'metoprolol','Jin2008':'metoprolol','Donzelli2014':'metoprolol'}
b=collections.defaultdict(lambda:{'st':set(),'g':0,'n':0,'d':set()})
for r in rows:
    if r['measurement_type']!='cyp2d6 genotype': continue
    a=b[SUB.get(r['study_name'],'?')]; a['st'].add(r['study_name']); a['g']+=1
    try:a['n']+=int(r['group_count'])
    except ValueError:pass
    a['d'].add(r['choice'])
print("\nsubstrate\tstudies\tgroups\tsubjects\tdistinct_diplotypes")
for k,a in b.items(): print(f"{k}\t{len(a['st'])}\t{a['g']}\t{a['n']}\t{len(a['d'])}")
