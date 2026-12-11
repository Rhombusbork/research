"""S4 재진단 3: 라이브 PK-DB(Django REST)의 전체 엔드포인트를 익명으로 훑는다 (2026-12-11).
라이브는 Zenodo v0.12.20(FastAPI) 소스와 다른 버전이다 — /data/* 는 404.
실행: python3 work/scripts/probe_live_endpoints.py
"""
import json, urllib.request, urllib.error

UA = {"User-Agent": "research-script/1.0"}
B = "https://pk-db.com/api/v1"

def hit(path):
    try:
        req = urllib.request.Request(f"{B}/{path}", headers=UA)
        with urllib.request.urlopen(req, timeout=90) as r:
            return r.status, json.loads(r.read().decode())
    except urllib.error.HTTPError as e:
        return e.code, e.read()[:120].decode(errors="replace")
    except Exception as e:
        return None, repr(e)

paths = [
    "outputs/?format=json&page_size=1",
    "subsets/?format=json&page_size=1",
    "_studies/?format=json&page_size=1",
    "_datafiles/?format=json&page_size=1",
    "pkdata/outputs/?format=json&page_size=1",
    "pkdata/timecourses/?format=json&page_size=1",
    "pkdata/data/?format=json&page_size=1",
    # 연구 단위 지정
    "outputs/?format=json&page_size=1&study_sid=PKDB00111",
    "_studies/?format=json&page_size=1&search=Wu2014",
    "pkdata/outputs/?format=json&page_size=1&study_sid=PKDB00111",
]
for p in paths:
    st, r = hit(p)
    name = p.split("?")[0]
    q = p.split("?",1)[1] if "?" in p else ""
    if isinstance(r, dict):
        cnt = r.get("count", r.get("data", {}).get("count") if isinstance(r.get("data"), dict) else "-")
        print(f"{st}  {name:26s} count={cnt}  keys={list(r)[:6]}  [{q[:45]}]")
    else:
        print(f"{st}  {name:26s} {str(r)[:80]}")
