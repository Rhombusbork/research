"""2차: 주제를 제목·초록으로 묶고, 공개 코드 신호는 전문에서 찾는다. 날짜순."""
import json, sys, time, urllib.parse, urllib.request
E="https://www.ebi.ac.uk/europepmc/webservices/rest/search?"
OPEN='("github.com" OR "zenodo.org" OR "figshare" OR "osf.io")'
# 리뷰·설문 제외
NOTREV='NOT (TITLE:"review" OR TITLE:"survey" OR TITLE:"scoping" OR TITLE:"umbrella" OR TITLE:"perspective" OR TITLE:"editorial")'
YEAR='(FIRST_PDATE:[2026-01-01 TO 2026-12-31]) AND OPEN_ACCESS:Y'

AXES={
 "pgx_tool":   '(TITLE_ABS:"star allele" OR TITLE_ABS:diplotype OR TITLE_ABS:"pharmacogenomic" OR TITLE_ABS:"pharmacogenetic")',
 "pgx_bench":  '(TITLE_ABS:pharmacogenom* AND (TITLE_ABS:benchmark OR TITLE_ABS:concordance OR TITLE_ABS:"validation" OR TITLE_ABS:comparison))',
 "popPK":      '(TITLE_ABS:"population pharmacokinetic" OR TITLE_ABS:PBPK OR TITLE_ABS:pharmacometric* OR TITLE_ABS:"precision dosing" OR TITLE_ABS:"therapeutic drug monitoring")',
 "pk_method":  '(TITLE_ABS:pharmacokinetic* AND (TITLE_ABS:model OR TITLE_ABS:simulation OR TITLE_ABS:estimation OR TITLE_ABS:software))',
 "causal":     '(TITLE_ABS:"target trial" OR TITLE_ABS:"negative control" OR TITLE_ABS:"causal inference" OR TITLE_ABS:"collider" OR TITLE_ABS:"E-value")',
 "pv_repl":    '(TITLE_ABS:FAERS OR TITLE_ABS:JADER OR TITLE_ABS:VigiBase OR TITLE_ABS:disproportionality)',
 "llm_drug":   '((TITLE_ABS:"large language model*" OR TITLE_ABS:LLM OR TITLE_ABS:agent*) AND (TITLE_ABS:drug OR TITLE_ABS:medication OR TITLE_ABS:pharmac* OR TITLE_ABS:dosing OR TITLE_ABS:prescrib*))',
 "chemtox":    '(TITLE_ABS:QSAR OR TITLE_ABS:nitrosamine OR TITLE_ABS:"read-across" OR TITLE_ABS:"ICH M7" OR TITLE_ABS:mutagenic*)',
 "mimic":      '(TITLE_ABS:"MIMIC-IV" OR TITLE_ABS:"MIMIC-III" OR TITLE_ABS:eICU)',
 "benchmark":  '((TITLE_ABS:benchmark* OR TITLE_ABS:"independent evaluation" OR TITLE_ABS:reproducib*) AND (TITLE_ABS:clinical OR TITLE_ABS:drug OR TITLE_ABS:genom* OR TITLE_ABS:pharmac*))',
 "truthset":   '(TITLE_ABS:"ground truth" OR TITLE_ABS:"reference material" OR TITLE_ABS:"gold standard" OR TITLE_ABS:"benchmark dataset")',
 "bioequiv":   '(TITLE_ABS:bioequivalen* OR TITLE_ABS:"dose optimization" OR TITLE_ABS:"exposure-response" OR TITLE_ABS:dissolution)',
}
def get(u,t=4):
    for i in range(t):
        try:
            r=urllib.request.Request(u,headers={"User-Agent":"lit-sweep"})
            with urllib.request.urlopen(r,timeout=55) as f: return json.load(f)
        except Exception: time.sleep(1.2*(i+1))
    return None
def search(q,n=70):
    out,cur=[],"*"
    while len(out)<n:
        p={"query":q,"format":"json","pageSize":min(100,n-len(out)),"resultType":"core",
           "cursorMark":cur,"sort":"P_PDATE_D desc"}
        d=get(E+urllib.parse.urlencode(p))
        if not d: break
        res=d.get("resultList",{}).get("result",[])
        if not res: break
        out+=res; nc=d.get("nextCursorMark")
        if not nc or nc==cur: break
        cur=nc; time.sleep(0.15)
    return out
if __name__=="__main__":
    print("\t".join(["axis","date","journal","cited","pmid","doi","title"]))
    for ax,q in AXES.items():
        res=search(f'({q}) AND {OPEN} AND {YEAR} {NOTREV}')
        print(f"# {ax}: {len(res)}",file=sys.stderr)
        for r in res:
            ji=r.get("journalInfo",{}) or {}
            print("\t".join([ax, str(r.get("firstPublicationDate","")),
                (ji.get("journal",{}) or {}).get("title","")[:38], str(r.get("citedByCount",0)),
                str(r.get("pmid","")), str(r.get("doi","")),
                (r.get("title","") or "").replace("\t"," ")[:150]]))
        sys.stdout.flush()
