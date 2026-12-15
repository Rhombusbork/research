#!/usr/bin/env python3
"""미국 의약품 품절 상태의 주 1회 단면. openFDA 는 **현재 상태만** 서빙한다.

2026-12-15 기준 레코드 1,600건 중 status=Resolved 는 60건뿐이다 — 해소된 품절은 목록에서 빠진다.
즉 "언제 품절이 시작돼 언제 풀렸는가"의 시계열은 받아 두지 않으면 생기지 않는다.
판단은 하지 않는다. 받은 값을 그대로 적는다.

실행: python -I shortages.py [--dir <snapshots>]
"""
import argparse, gzip, json, pathlib, sys, time, urllib.error, urllib.request

API = "https://api.fda.gov/drug/shortages.json?limit={limit}&skip={skip}"
COLS = ["run_date", "generic_name", "package_ndc", "status", "availability", "update_type",
        "initial_posting_date", "change_date", "update_date", "reason", "company_name",
        "therapeutic_category", "presentation", "dosage_form", "strength"]


def pick(rec, key):
    v = rec.get(key, "")
    if isinstance(v, list):
        v = ";".join(str(x) for x in v)
    return str(v).replace("\t", " ").replace("\n", " ")[:300]


def fetch(skip, limit=1000):
    url = API.format(limit=limit, skip=skip)
    req = urllib.request.Request(url, headers={"User-Agent": "research-snapshot/1.0"})
    for attempt in range(3):
        try:
            with urllib.request.urlopen(req, timeout=90) as r:
                return json.load(r)
        except urllib.error.HTTPError as e:
            if e.code == 404:          # skip 이 총계를 넘었다
                return {"results": []}
            if attempt < 2:
                time.sleep(20)
                continue
            raise
        except Exception:
            if attempt < 2:
                time.sleep(20)
                continue
            raise
    return {"results": []}


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--dir", default=str(pathlib.Path(__file__).parent))
    a = ap.parse_args()
    d = pathlib.Path(a.dir)
    run_date = time.strftime("%Y-%m-%d", time.gmtime())
    outdir = d / "log" / "shortages"
    outdir.mkdir(parents=True, exist_ok=True)

    rows, skip, total = [], 0, None
    while True:
        j = fetch(skip)
        res = j.get("results", [])
        if total is None:
            total = (j.get("meta", {}).get("results", {}) or {}).get("total")
        for rec in res:
            rows.append("\t".join([run_date] + [pick(rec, c) for c in COLS[1:]]))
        skip += len(res)
        print(f"{skip}/{total}", flush=True)
        if len(res) < 1000 or (total and skip >= total):
            break
        time.sleep(2)

    with gzip.open(outdir / f"{run_date}.tsv.gz", "wt") as f:
        f.write("\t".join(COLS) + "\n")
        f.write("\n".join(rows) + ("\n" if rows else ""))
    print(f"done {run_date}: {len(rows)} records (openFDA total {total})")
    return 0


if __name__ == "__main__":
    sys.exit(main())
