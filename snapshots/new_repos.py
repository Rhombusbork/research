#!/usr/bin/env python3
"""신생 코호트. 지난 7일에 **만들어진** 저장소만 잡아 출생일이 확실한 집단을 쌓는다.

seed/repos_2026-12-13.tsv 는 이미 살아남은 것들이라 생존분석의 0일을 모른다.
이 파일이 0일을 만든다. 주 1회 GitHub 검색 API(저장소당 1회, 1,000건 상한).

실행: GH_TOKEN=... python -I new_repos.py [--dir .] [--days 7]
"""
import argparse, datetime, gzip, json, os, pathlib, subprocess, sys, time, urllib.error, urllib.parse, urllib.request

QUERIES = ["bioinformatics", "pharmacogenomics", "genomics", "variant-calling",
           "cheminformatics", "pharmacokinetics", "single-cell", "proteomics"]
COLS = ["found_date", "query", "repo", "created", "pushed", "stars", "language", "license", "description"]


def token():
    t = os.environ.get("GH_TOKEN") or os.environ.get("GITHUB_TOKEN")
    if t:
        return t
    try:
        return subprocess.run(["gh", "auth", "token"], capture_output=True, text=True, timeout=10).stdout.strip()
    except Exception:
        return ""


def search(q, tok, page):
    url = "https://api.github.com/search/repositories?" + urllib.parse.urlencode(
        {"q": q, "sort": "updated", "order": "desc", "per_page": 100, "page": page})
    req = urllib.request.Request(url, headers={
        "Accept": "application/vnd.github+json", "User-Agent": "research-snapshot/1.0",
        **({"Authorization": f"Bearer {tok}"} if tok else {})})
    for attempt in range(3):
        try:
            with urllib.request.urlopen(req, timeout=60) as r:
                return json.load(r)
        except urllib.error.HTTPError as e:
            if e.code in (403, 422, 429) and attempt < 2:
                time.sleep(30)
                continue
            return {"items": [], "error": e.code}
        except Exception:
            if attempt < 2:
                time.sleep(10)
                continue
            return {"items": [], "error": "err"}
    return {"items": []}


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--dir", default=str(pathlib.Path(__file__).parent))
    ap.add_argument("--days", type=int, default=7)
    a = ap.parse_args()
    d = pathlib.Path(a.dir)
    tok = token()

    today = datetime.datetime.now(datetime.timezone.utc).date()
    since = (today - datetime.timedelta(days=a.days)).isoformat()
    outdir = d / "log" / "new-repos"
    outdir.mkdir(parents=True, exist_ok=True)
    outp = outdir / f"{today.isoformat()}.tsv.gz"

    rows, seen = [], set()
    for q in QUERIES:
        full_q = f"{q} created:>={since}"
        for page in (1, 2, 3):
            j = search(full_q, tok, page)
            items = j.get("items", [])
            for it in items:
                name = it.get("full_name", "")
                if name in seen:
                    continue
                seen.add(name)
                rows.append("\t".join([
                    today.isoformat(), q, name, (it.get("created_at") or "")[:10],
                    (it.get("pushed_at") or "")[:10], str(it.get("stargazers_count", "")),
                    it.get("language") or "", ((it.get("license") or {}).get("spdx_id") or ""),
                    (it.get("description") or "").replace("\t", " ").replace("\n", " ")[:200],
                ]))
            print(f"{q}\tpage{page}\t{len(items)}", flush=True)
            if len(items) < 100:
                break
            time.sleep(3)
        time.sleep(3)

    with gzip.open(outp, "wt") as f:
        f.write("\t".join(COLS) + "\n")
        f.write("\n".join(rows) + ("\n" if rows else ""))
    print(f"done {today}: {len(rows)} repos born since {since}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
