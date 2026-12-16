"""S4 재진단 2: 소스에서 찾은 /data/* 경로를 익명으로 시험 (2026-12-11).
근거: backend/src/pkdb_server/api/data.py — list_measurements, query_data 가
principal(required=False)로 동작한다.
실행: python3 work/scripts/probe_data_api.py
"""
import json, urllib.request, urllib.error

UA = {"User-Agent": "research-script/1.0"}

def hit(url, method="GET", body=None):
    data = json.dumps(body).encode() if body else None
    h = dict(UA)
    if data: h["Content-Type"] = "application/json"
    req = urllib.request.Request(url, headers=h, data=data, method=method)
    try:
        with urllib.request.urlopen(req, timeout=90) as r:
            return r.status, json.loads(r.read().decode())
    except urllib.error.HTTPError as e:
        return e.code, e.read()[:300].decode(errors="replace")
    except Exception as e:
        return None, repr(e)

B = "https://pk-db.com/api/v1"
tests = [
    ("GET", f"{B}/data/statistics", None),
    ("GET", f"{B}/data/measurements?page_size=2", None),
    ("GET", f"{B}/data/measurements?page_size=2&study_sid=PKDB00111", None),
    ("GET", f"{B}/data/studies?page_size=1", None),
    ("POST", f"{B}/data/query", {"page_size": 2}),
]
for m, u, b in tests:
    st, r = hit(u, m, b)
    tag = u.replace(B, "")
    if isinstance(r, dict):
        n = r.get("count", r.get("total", "-"))
        rows = r.get("data") or r.get("items") or r.get("results") or []
        nrows = len(rows) if isinstance(rows, list) else "obj"
        print(f"{m:4s} {tag:55s} {st}  count={n} rows={nrows} keys={list(r)[:7]}")
        if isinstance(rows, list) and rows:
            print("     샘플 키:", list(rows[0])[:14])
    else:
        print(f"{m:4s} {tag:55s} {st}  {str(r)[:140]}")
