"""절차 E5 보조: 언급 논문 본문에서 도구 이름이 나온 문장을 뽑는다 (오픈액세스 PMC 전문만).

사용:  python3 context.py Biomni 2025 15
출력: 논문마다 학술지, 제목, 이름이 든 문장 최대 2개
→ 문장을 읽고 U(사용) / B(비교) / R(언급만) / S(개발팀) / X(오탐)로 분류한다.
"""
import json, re, sys, urllib.parse, urllib.request

name, year, n = sys.argv[1], sys.argv[2], int(sys.argv[3])
UA = {"User-Agent": "tool-evidence-script"}


def get(url, as_json=True):
    req = urllib.request.Request(url, headers=UA)
    with urllib.request.urlopen(req, timeout=60) as r:
        return json.load(r) if as_json else r.read().decode("utf-8", "ignore")


q = f'"{name}" AND PUB_YEAR:[{year} TO 2100] AND OPEN_ACCESS:y AND HAS_FT:y'
d = get("https://www.ebi.ac.uk/europepmc/webservices/rest/search?" + urllib.parse.urlencode(
    {"query": q, "format": "json", "pageSize": n, "resultType": "lite", "sort": "P_PDATE_D desc"}))
print(f"# {name}: 오픈액세스 전문 {d['hitCount']}편 중 {n}편")
pat = re.compile(r"[^.]*\b" + re.escape(name) + r"\b[^.]*\.", re.I)
for x in d["resultList"]["result"]:
    pmcid = x.get("pmcid")
    if not pmcid:
        continue
    try:
        xml = get(f"https://www.ebi.ac.uk/europepmc/webservices/rest/{pmcid}/fullTextXML", as_json=False)
    except Exception:
        continue
    text = re.sub(r"<[^>]+>", " ", xml)
    text = re.sub(r"\s+", " ", text)
    sents = pat.findall(text)[:2]
    print(f"\n- {x.get('journalTitle','')[:30]} | {x.get('title','')[:100]} ({pmcid})")
    for s in sents:
        print("    > " + s.strip()[:300])
