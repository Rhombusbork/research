"""S4 재진단: PK-DB 관측값(outputs/subsets) 익명 접근 가능성 재확인 (2026-12-11).
실행: python3 work/scripts/probe_outputs.py
"""
import json, urllib.request, urllib.error, sys

BASE = "https://pk-db.com/api/v1"
UA = {"User-Agent": "research-script/1.0"}

def get(path, timeout=60):
    req = urllib.request.Request(f"{BASE}/{path}", headers=UA)
    try:
        with urllib.request.urlopen(req, timeout=timeout) as r:
            return r.status, json.loads(r.read().decode())
    except urllib.error.HTTPError as e:
        return e.code, e.read()[:200].decode(errors="replace")
    except Exception as e:
        return None, repr(e)

# 1단계: uuid 발급
st, filt = get("filter/?format=json&concise=false")
print("filter/:", st)
if st != 200:
    sys.exit(f"filter 실패: {filt}")
print("  건수:", {k: v for k, v in filt.items() if k != "uuid"})
uuid = filt["uuid"]

# 2단계: 관측값 엔드포인트 후보들
probes = [
    f"outputs/?uuid={uuid}&page=1&page_size=2&format=json",
    f"measurements/?uuid={uuid}&page=1&page_size=2&format=json",
    f"subsets/?uuid={uuid}&data_type=timecourse&page=1&page_size=2&format=json",
    f"pkdata/outputs/?uuid={uuid}&page_size=2&format=json",
    f"groups/?uuid={uuid}&page=1&page_size=2&format=json",   # 대조군(열려 있어야 함)
]
for p in probes:
    st, body = get(p)
    label = p.split("/?")[0]
    if isinstance(body, dict):
        n = body.get("count", "no-count")
        got = len(body.get("data", {}).get("data", []) or body.get("results", []) or [])
        print(f"  {label:20s} HTTP {st}  count={n}  rows={got}  keys={list(body)[:6]}")
    else:
        print(f"  {label:20s} HTTP {st}  {str(body)[:120]}")
