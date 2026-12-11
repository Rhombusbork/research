#!/usr/bin/env python3
"""증거 조회를 파일로 남긴다 (CLAUDE.md 분석 규칙: 호출 코드가 파일로 남아야 한다).

사용:
  .venv/bin/python studies/00_debates/work/scripts/evidence_query.py \
      --run 2026-12-11_주제 --claim C2 --role 반증 \
      --url "https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=...&format=json"

하는 일: URL을 호출해 원본 응답을 run 폴더의 raw/ 에 저장하고, ledger.tsv 에 한 줄 추가한다.
역할(role)은 지지 / 반증 / 교차 중 하나다. 세 역할이 다 없는 명제는 판정하지 않는다(SKILL.md 3단계).
"""
import argparse, csv, datetime, hashlib, json, pathlib, sys, urllib.request, urllib.error

ROOT = pathlib.Path(__file__).resolve().parents[1] / "results"
ROLES = ("지지", "반증", "교차")


def hits(body: bytes):
    """JSON 응답에서 총 히트 수를 찾아본다. 못 찾으면 None."""
    try:
        d = json.loads(body)
    except Exception:
        return None
    for k in ("hitCount", "totalResults", "totalCount", "count", "meta"):
        v = d.get(k) if isinstance(d, dict) else None
        if isinstance(v, int):
            return v
        if isinstance(v, dict) and isinstance(v.get("results"), int):
            return v["results"]
    if isinstance(d, dict) and isinstance(d.get("esearchresult"), dict):
        return d["esearchresult"].get("count")
    return None


def main():
    p = argparse.ArgumentParser()
    p.add_argument("--run", required=True, help="results 아래 폴더 이름: YYYY-MM-DD_주제")
    p.add_argument("--claim", required=True, help="명제 id (예: C2)")
    p.add_argument("--role", required=True, choices=ROLES)
    p.add_argument("--url", required=True)
    p.add_argument("--data", default=None, help="JSON 본문. 주면 POST로 보낸다 (예: MaveDB /score-sets/search)")
    p.add_argument("--note", default="")
    a = p.parse_args()

    run = ROOT / a.run
    (run / "raw").mkdir(parents=True, exist_ok=True)
    stamp = datetime.datetime.now().isoformat(timespec="seconds")
    name = f"{a.claim}_{a.role}_{hashlib.sha1((a.url + (a.data or '')).encode()).hexdigest()[:8]}"

    headers = {"User-Agent": "research-evidence-debate/1.0"}
    payload = None
    if a.data:
        headers["Content-Type"] = "application/json"
        payload = a.data.encode()
    req = urllib.request.Request(a.url, data=payload, headers=headers)
    try:
        with urllib.request.urlopen(req, timeout=60) as r:
            status, body = r.status, r.read()
    except urllib.error.HTTPError as e:
        status, body = e.code, e.read()
    except Exception as e:
        status, body = 0, str(e).encode()

    raw = run / "raw" / f"{name}.txt"
    raw.write_bytes(body)

    ledger = run / "ledger.tsv"
    new = not ledger.exists()
    with ledger.open("a", newline="") as f:
        w = csv.writer(f, delimiter="\t")
        if new:
            w.writerow(["시각", "명제", "역할", "URL", "HTTP", "히트", "원본파일", "비고"])
        w.writerow([stamp, a.claim, a.role, a.url + (" POST " + a.data if a.data else ""), status, hits(body) or "", raw.relative_to(run), a.note])

    print(f"{status}  hits={hits(body)}  -> {raw}")
    return 0 if status == 200 else 1


if __name__ == "__main__":
    sys.exit(main())
