"""지목한 논문의 초록 전문을 Europe PMC에서 받아 읽는다. 제목만으로 빈 자리를 판단하지 않는다."""
import json, sys, urllib.parse, urllib.request, time
EPMC = "https://www.ebi.ac.uk/europepmc/webservices/rest/search?"
def get(u):
    for i in range(3):
        try:
            r = urllib.request.Request(u, headers={"User-Agent": "pgx-survey-script"})
            with urllib.request.urlopen(r, timeout=90) as f: return json.load(f)
        except Exception: time.sleep(2*(i+1))
    return None
for q in sys.argv[1:]:
    p = {"query": q, "format": "json", "pageSize": 2, "resultType": "core"}
    d = get(EPMC + urllib.parse.urlencode(p))
    for r in (d or {}).get("resultList", {}).get("result", [])[:1]:
        print("="*100)
        print("TITLE:", r.get("title"))
        print("JOURNAL:", r.get("journalInfo", {}).get("journal", {}).get("title"), r.get("pubYear"),
              "| PMID:", r.get("pmid"), "| DOI:", r.get("doi"), "| OA:", r.get("isOpenAccess"),
              "| PMCID:", r.get("pmcid"))
        print("ABSTRACT:", (r.get("abstractText") or "(none)").replace("<h4>","\n").replace("</h4>",": "))
