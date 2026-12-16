"""절차 E5(사용 유형 판독)용 표본 추출.

사용:  python3 sample.py '"Biomni"' 2025 10
출력: 언급 논문 N편 (최근순) — 연도, 학술지, 피인용, 제목, 링크
이 목록을 읽고 각 편을 손으로 분류한다:
  U 실제 분석에 사용 / B 비교 기준선 / R 리뷰·언급만 / S 개발팀 자체 / X 오탐(다른 뜻)
독립 사용률 = (U+B 중 개발팀 밖) / 분류한 편수
"""
import json, sys, urllib.parse, urllib.request

query, year, n = sys.argv[1], sys.argv[2], int(sys.argv[3])
q = f"({query}) AND PUB_YEAR:[{year} TO 2100]"
url = "https://www.ebi.ac.uk/europepmc/webservices/rest/search?" + urllib.parse.urlencode(
    {"query": q, "format": "json", "pageSize": n, "resultType": "lite", "sort": "P_PDATE_D desc"})
req = urllib.request.Request(url, headers={"User-Agent": "tool-evidence-script"})
with urllib.request.urlopen(req, timeout=60) as r:
    d = json.load(r)
print(f"# {query}  hitCount={d['hitCount']}")
for x in d["resultList"]["result"]:
    src, pid = x.get("source"), x.get("id")
    print("\t".join([x.get("pubYear", ""), (x.get("journalTitle") or x.get("bookOrReportDetails", {}).get("publisher", "") or src)[:30],
                     str(x.get("citedByCount", 0)), x.get("title", "")[:110], f"https://europepmc.org/article/{src}/{pid}"]))
