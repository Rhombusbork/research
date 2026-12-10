"""유형별 대표 논문을 Europe PMC 제목 검색으로 확인한다 (존재·DOI·학술지·피인용).

사용: python3 -I exemplars.py <질의 TSV: key<TAB>query> > <결과 TSV>
"""
import csv, json, sys, time, urllib.parse, urllib.request
E = "https://www.ebi.ac.uk/europepmc/webservices/rest/search?"
def get(q):
    p = {"query": q, "format": "json", "pageSize": 3, "resultType": "lite", "sort": "CITED desc"}
    for i in range(2):
        try:
            r = urllib.request.Request(E + urllib.parse.urlencode(p), headers={"User-Agent": "lit-scan"})
            with urllib.request.urlopen(r, timeout=20) as f:
                return json.load(f)
        except Exception:
            time.sleep(2 * (i + 1))
    return {}
print("key\tyear\tsource\tjournal\tcited\tpmid\tdoi\ttitle")
for key, q in csv.reader(open(sys.argv[1]), delimiter="\t"):
    d = get(q)
    res = d.get("resultList", {}).get("result", [])
    if not res:
        print(f"{key}\t-\t-\t-\t-\t-\t-\tNOT FOUND: {q}")
    for r in res[:2]:
        print("\t".join([key, str(r.get("pubYear", "")), r.get("source", ""), (r.get("journalTitle") or r.get("bookOrReportDetails", {}).get("publisher", "") or "")[:35],
                         str(r.get("citedByCount", "")), r.get("pmid", "") or "", r.get("doi", "") or "", r.get("title", "")[:110]]))
    time.sleep(0.2)
