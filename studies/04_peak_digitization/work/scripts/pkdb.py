"""PK-DB 공통 클라이언트. 세 주제가 같이 쓴다.

교훈이 박혀 있다:
 - 증분 저장: 긴 수집은 페이지마다 바로 쓴다 (끝에 한 번 출력하면 시간 초과로 전부 잃는다)
 - 재시도: IncompleteRead가 자주 난다
 - 응답 봉투: {"current_page","last_page","data":{"count","data":[...]}} 형태다
"""
import json, os, sys, time, urllib.parse, urllib.request

BASE = "https://pk-db.com/api/v1/"
UA = {"User-Agent": "pkdb-study-client", "Accept": "application/json"}


def get(url, tries=4, timeout=70):
    last = None
    for i in range(tries):
        try:
            req = urllib.request.Request(url, headers=UA)
            return json.loads(urllib.request.urlopen(req, timeout=timeout).read().decode("utf-8", "replace"))
        except Exception as e:
            last = e
            time.sleep(1.5 * (i + 1))
    print(f"# FAIL {url} :: {last}", file=sys.stderr, flush=True)
    return None


def unwrap(d):
    """응답에서 행 리스트와 전체 건수를 꺼낸다."""
    if not d:
        return [], None
    dat = d.get("data")
    if isinstance(dat, dict):
        return dat.get("data") or [], dat.get("count")
    return dat or [], d.get("last_page")


def page(endpoint, page_size=100, page_no=1, **params):
    q = urllib.parse.urlencode({"format": "json", "page_size": page_size, "page": page_no, **params})
    return get(f"{BASE}{endpoint}/?{q}")


def iter_all(endpoint, page_size=100, max_pages=10_000, **params):
    """페이지를 돌며 행을 내놓는다. 호출자가 받는 즉시 저장해야 한다."""
    for p in range(1, max_pages + 1):
        d = page(endpoint, page_size, p, **params)
        if d is None:
            continue
        rows, _ = unwrap(d)
        if not rows:
            return
        yield p, rows
        if p >= (d.get("last_page") or 0):
            return
        time.sleep(0.1)


def stream_tsv(endpoint, out_path, header, row_fn, page_size=200, **params):
    """증분 저장하며 수집한다. 중단돼도 수집분이 남는다."""
    new = not os.path.exists(out_path)
    with open(out_path, "a", buffering=1) as f:
        if new:
            f.write("\t".join(header) + "\n")
        n = 0
        for p, rows in iter_all(endpoint, page_size=page_size, **params):
            for r in rows:
                for line in row_fn(p, r):
                    f.write("\t".join("" if x is None else str(x) for x in line) + "\n")
                    n += 1
            print(f"# p{p} written={n}", file=sys.stderr, flush=True)
    return n


def nm(v):
    """{'name': ...} 또는 문자열을 이름으로 통일한다."""
    return v.get("name") if isinstance(v, dict) else v


if __name__ == "__main__":
    for ep in ("studies", "groups", "individuals", "pkdata/groups", "outputs", "pkdata/outputs"):
        d = page(ep, page_size=1)
        rows, cnt = unwrap(d)
        print(f"{ep:18s} last_page={(d or {}).get('last_page')} count={cnt} rows={len(rows)}")
