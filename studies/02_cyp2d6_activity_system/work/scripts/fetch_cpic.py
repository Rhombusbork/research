"""CPIC API에서 CYP2D6 대립유전자 활성값과 디플로타입 번역표를 받는다. 증분 저장."""
import json,urllib.request,urllib.parse,time,sys,os
B="https://api.cpicpgx.org/v1/"
def g(u):
    for i in range(3):
        try:
            r=urllib.request.Request(u,headers={"User-Agent":"pgx-study","Accept":"application/json"})
            return json.loads(urllib.request.urlopen(r,timeout=50).read().decode('utf-8','replace'))
        except Exception as e: time.sleep(1.5); err=e
    print(f"# FAIL {u} :: {err}",file=sys.stderr,flush=True); return None

def dump(ep, params, out, cols):
    rows=[]; off=0
    while True:
        q=urllib.parse.urlencode({**params,"limit":1000,"offset":off})
        d=g(f"{B}{ep}?{q}")
        if not d: break
        rows+=d
        print(f"# {ep} +{len(d)} (총 {len(rows)})",file=sys.stderr,flush=True)
        if len(d)<1000: break
        off+=1000; time.sleep(0.2)
    with open(out,"w",buffering=1) as f:
        f.write("\t".join(cols)+"\n")
        for r in rows:
            f.write("\t".join("" if r.get(c) is None else str(r.get(c)).replace("\t"," ") for c in cols)+"\n")
    return len(rows)

if __name__=="__main__":
    os.makedirs("work/data",exist_ok=True)
    n1=dump("allele",{"genesymbol":"eq.CYP2D6"},"work/data/cpic_cyp2d6_allele.tsv",
            ["genesymbol","name","functionalstatus","clinicalfunctionalstatus","clinicalfunctionalsubstrate","activityvalue","findings","citations","strength","version"])
    print(f"allele rows={n1}")
    n2=dump("diplotype",{"genesymbol":"eq.CYP2D6"},"work/data/cpic_cyp2d6_diplotype.tsv",
            ["genesymbol","diplotype","function1","function2","activityvalue1","activityvalue2","totalactivityscore","description","lookupkey","generesult","ehrpriority","consultationtext"])
    print(f"diplotype rows={n2}")
