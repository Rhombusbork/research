"""최근 프리프린트를 넓게 쓸어, 내가 재현할 수 있는 조건으로 거른다.

쓰는 것: bioRxiv/medRxiv 공개 API (키 불필요, 전체 목록 제공)
거르는 축: 주제 키워드 × "공개 코드/데이터" 신호
출력: round1/preprints_<날짜>.tsv
"""
import json, sys, time, urllib.request, urllib.parse
from datetime import date, timedelta

API = "https://api.biorxiv.org/details/{server}/{a}/{b}/{cursor}"

# 넓게 잡는다. 분야를 좁히지 않는 것이 이번 목적이다.
TOPICS = {
  "pgx":        ["pharmacogenom","pharmacogenet","star allele","diplotype","CYP2","drug response"],
  "pk_pd":      ["pharmacokinet","pharmacodynam","population PK","precision dosing","PBPK","exposure-response","therapeutic drug monitoring"],
  "causal":     ["mendelian randomi","causal inference","instrumental variable","target trial","negative control"],
  "drugsafety": ["adverse drug","pharmacovigilance","drug-induced","drug interaction","signal detection","FAERS"],
  "benchmark":  ["benchmark","head-to-head","independent evaluation","reproducib","concordance","external validation"],
  "llm_agent":  ["large language model","LLM","agent","foundation model","GPT"],
  "realworld":  ["electronic health record","claims data","real-world","registry","cohort emulation"],
  "chem_tox":   ["QSAR","read-across","impurity","nitrosamine","toxicit","in silico tox"],
  "repurpose":  ["drug repurpos","drug repositioning","target identification"],
  "trial":      ["clinical trial","randomi","dose optimization","Project Optimus","bioequivalence"],
}
CODE = ["github","gitlab","zenodo","code is available","openly available","publicly available",
        "code availability","osf.io","figshare","dryad","huggingface","CRAN","bioconductor"]

def get(url, tries=4):
    for i in range(tries):
        try:
            r = urllib.request.Request(url, headers={"User-Agent":"lit-sweep"})
            with urllib.request.urlopen(r, timeout=60) as f:
                return json.load(f)
        except Exception:
            time.sleep(2*(i+1))
    return None

def pull(server, a, b):
    out, cursor = [], 0
    while True:
        d = get(API.format(server=server, a=a, b=b, cursor=cursor))
        if not d: break
        col = d.get("collection", [])
        if not col: break
        out += col
        m = d.get("messages", [{}])[0]
        total = int(m.get("total", 0) or 0)
        cursor += len(col)
        if cursor >= total or len(col) == 0: break
        time.sleep(0.3)
    return out

def classify(rec):
    blob = (rec.get("title","") + " " + rec.get("abstract","")).lower()
    hits = [k for k,ws in TOPICS.items() if any(w.lower() in blob for w in ws)]
    code = [c for c in CODE if c.lower() in blob]
    return hits, code

if __name__ == "__main__":
    days = int(sys.argv[1]) if len(sys.argv)>1 else 30
    end = date.today(); start = end - timedelta(days=days)
    a, b = start.isoformat(), end.isoformat()
    rows = []
    for server in ("biorxiv","medrxiv"):
        recs = pull(server, a, b)
        print(f"# {server} {a}..{b}: {len(recs)}건", file=sys.stderr)
        for r in recs:
            hits, code = classify(r)
            if not hits: continue
            rows.append([server, r.get("date",""), r.get("category",""),
                         ";".join(hits), ";".join(code[:3]),
                         r.get("doi",""), (r.get("title","") or "").replace("\t"," ")[:160]])
    print("\t".join(["server","date","category","topics","code_signal","doi","title"]))
    for r in sorted(rows, key=lambda x:(-len(x[4]), x[1]), reverse=False):
        print("\t".join(map(str,r)))
    print(f"# 주제 적중 {len(rows)}건", file=sys.stderr)
