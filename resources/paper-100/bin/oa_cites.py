# oa_cites.py -> raw/openalex_130.json : OpenAlex record per paper in order.tsv (by PMID), for M2 (fwci, citation percentile, cited_by_count)
import json,urllib.request,urllib.parse,time,os
here=os.path.dirname(os.path.abspath(__file__))
rows=[l.rstrip('\n').split('\t') for l in open(os.path.join(here,'..','order.tsv'))][1:]
out={}
for i in range(0,len(rows),50):
    ch=rows[i:i+50]
    f="pmid:"+"|".join(r[2] for r in ch)
    u="https://api.openalex.org/works?"+urllib.parse.urlencode(dict(filter=f,per_page=50,select="id,ids,publication_year,cited_by_count,fwci,citation_normalized_percentile,type,primary_location,authorships"))
    j=json.load(urllib.request.urlopen(u,timeout=60)); time.sleep(1)
    for w in j['results']:
        pm=w['ids'].get('pmid','').rsplit('/',1)[-1]
        inst={x['id'] for a in w['authorships'] for x in a.get('institutions',[])}
        out[pm]=dict(openalex=w['id'],year=w['publication_year'],cited=w['cited_by_count'],fwci=w.get('fwci'),pct=(w.get('citation_normalized_percentile') or {}).get('value'),
          top10=(w.get('citation_normalized_percentile') or {}).get('is_in_top_10_percent'),n_auth=len(w['authorships']),n_inst=len(inst),
          source=((w.get('primary_location') or {}).get('source') or {}).get('display_name'))
json.dump(dict(date="2026-12-17",note="OpenAlex works API, filter by PMID",records=out),open(os.path.join(here,'..','raw','openalex_130.json'),'w'),ensure_ascii=False,indent=1)
print(len(out),'of',len(rows)); print([r[0] for r in rows if r[2] not in out])
