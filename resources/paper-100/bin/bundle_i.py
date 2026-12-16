# bundle_i.py -> raw/I.json : 8 fields x 2 fixed queries, PubMed Best Match, pdat 2018-2026,
# first 2 hits per query that have PMC full text (others logged as skipped: no full text reachable)
import sys,os,json,time
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from pm import search,fetch
F={'earth':'(climate[tiab] OR atmospher*[tiab] OR precipitation[tiab] OR "air quality"[tiab] OR seismic*[tiab] OR geolog*[tiab])',
 'astro':'(astronom*[tiab] OR astrophys*[tiab] OR exoplanet*[tiab] OR "solar wind"[tiab] OR "cosmic ray*"[tiab] OR "sky survey*"[tiab])',
 'econ':'(econometric*[tiab] OR macroeconom*[tiab] OR "gross domestic product"[tiab] OR "labor market"[tiab] OR "labour market"[tiab])',
 'lang':'((corpus[tiab] OR corpora[tiab]) AND (linguistic*[tiab] OR "natural language"[tiab] OR lexic*[tiab]))',
 'sport':'(sport*[tiab] OR football[tiab] OR soccer[tiab] OR basketball[tiab] OR athlete*[tiab])',
 'law':'("court decision*"[tiab] OR "case law"[tiab] OR judicial[tiab] OR "legal text*"[tiab] OR "court ruling*"[tiab])',
 'transport':'("road traffic"[tiab] OR "traffic flow"[tiab] OR "public transport*"[tiab] OR "urban mobility"[tiab] OR "transportation network*"[tiab] OR "travel time*"[tiab])',
 'arch':'(archaeolog*[tiab] OR "historical record*"[tiab] OR "historical archive*"[tiab] OR historiograph*[tiab])'}
Q={'re':'("reanalysis"[tiab] OR "re-analysis"[tiab] OR "secondary analysis"[tiab] OR "publicly available data"[tiab] OR "open data"[tiab])',
 'ver':'("data version*"[tiab] OR "dataset version*"[tiab] OR "database version*"[tiab] OR "data revision*"[tiab] OR "revised data"[tiab] OR "data vintage*"[tiab] OR "new version"[tiab] OR "previous version*"[tiab] OR "updated version"[tiab] OR "data release*"[tiab]) AND (discrepan*[tiab] OR changed[tiab] OR differ*[tiab] OR inconsisten*[tiab])'}
out={'rule':'PubMed Best Match, pdat 2018-2026; per (field,query) take first 2 hits with PMC full text','fields':F,'queries':Q,'pools':{}}
for f,ft in F.items():
  for q,qt in Q.items():
    term=f"{ft} AND {qt}"; c,ids=search(term,"2018","2026",20,"relevance"); time.sleep(0.4)
    recs=fetch(ids) if ids else []; o={p:i for i,p in enumerate(ids)}; recs.sort(key=lambda r:o[r['pmid']])
    got,skip=[],[]
    EX=set(os.environ.get('IEX','').split(','))
    for r in recs:
      if len(got)==2: break
      (got if (r['pmcid'] and r['pmid'] not in EX) else skip).append(r)
    out['pools'][f+'-'+q]=dict(term=term,count=c,picked=got,skipped=[dict(pmid=s['pmid'],title=s['title'],why=('topic word coincidence (manual)' if s['pmid'] in EX else 'no PMC full text')) for s in skip])
    print(f,q,c,[ (r['pmid'],r['title'][:60]) for r in got],'skipped',len(skip))
json.dump(out,open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','raw','I.json'),'w'),ensure_ascii=False,indent=1)
