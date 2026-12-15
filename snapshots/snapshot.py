#!/usr/bin/env python3
"""보존되지 않는 출처의 주 1회 스냅샷.

sources.tsv 의 URL 을 받아 log/sources.tsv 에 한 줄씩 덧붙인다.
archive=1 인 출처만 본문을 blobs/<sha256>.gz 에 둔다(해시가 같으면 다시 쓰지 않는다).
판단은 하지 않는다. 상태·해시·바이트·헤더만 적는다.

실행: python -I snapshot.py [--dir <snapshots 폴더>]
"""
import argparse, gzip, hashlib, pathlib, sys, time, urllib.error, urllib.request

UA = "research-snapshot/1.0 (+weekly archival of public pages)"
LOG_COLS = ["run_date", "id", "status", "bytes", "sha256", "etag", "last_modified", "elapsed_ms"]


def fetch(url, timeout=60):
    req = urllib.request.Request(url, headers={"User-Agent": UA, "Accept": "*/*"})
    t0 = time.time()
    try:
        with urllib.request.urlopen(req, timeout=timeout) as r:
            body = r.read()
            return r.status, body, r.headers, int((time.time() - t0) * 1000)
    except urllib.error.HTTPError as e:
        return e.code, b"", e.headers, int((time.time() - t0) * 1000)
    except Exception as e:  # DNS, TLS, timeout
        return f"err:{type(e).__name__}", b"", {}, int((time.time() - t0) * 1000)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--dir", default=str(pathlib.Path(__file__).parent))
    ap.add_argument("--only-sources", action="store_true", help="딸린 작업(신생 코호트·동결)을 부르지 않는다")
    a = ap.parse_args()
    d = pathlib.Path(a.dir)
    rows = [l.rstrip("\n").split("\t") for l in (d / "sources.tsv").read_text().splitlines() if l.strip()]
    head, rows = rows[0], rows[1:]
    idx = {c: i for i, c in enumerate(head)}

    (d / "blobs").mkdir(exist_ok=True)
    (d / "log").mkdir(exist_ok=True)
    logp = d / "log" / "sources.tsv"
    if not logp.exists():
        logp.write_text("\t".join(LOG_COLS) + "\n")

    run_date = time.strftime("%Y-%m-%d", time.gmtime())
    out, changed, failed = [], 0, 0
    for r in rows:
        sid, arch, url = r[idx["id"]], r[idx["archive"]], r[idx["url"]]
        status, body, hdr, ms = fetch(url)
        sha = hashlib.sha256(body).hexdigest() if body else ""
        if arch == "1" and body:
            bp = d / "blobs" / f"{sha}.gz"
            if not bp.exists():
                bp.write_bytes(gzip.compress(body))
                changed += 1
        if not body:
            failed += 1
        get = (lambda k: (hdr.get(k) or "").replace("\t", " ")) if hdr else (lambda k: "")
        out.append("\t".join([run_date, sid, str(status), str(len(body)), sha,
                              get("ETag"), get("Last-Modified"), str(ms)]))
        print(f"{sid}\t{status}\t{len(body)}", flush=True)

    with logp.open("a") as f:
        f.write("\n".join(out) + "\n")
    print(f"done {run_date}: {len(rows)} sources, new blobs {changed}, no-body {failed}")

    if not a.only_sources:
        extras(d)
    return 0


def extras(d):
    """나머지 작업을 여기서 부른다. main 의 워크플로는 이 파일과 repo_liveness.py 만 부르고
    **고치지 않는다**(docs/commits.md 6번 예외) — 그래서 새 작업은 YAML 이 아니라 여기에 붙인다."""
    import subprocess
    py = sys.executable

    def run(args, cwd=None, label=""):
        print(f"::group::{label}", flush=True)
        r = subprocess.run([py, "-I", *args], cwd=cwd)
        print(f"::endgroup::", flush=True)
        if r.returncode:
            print(f"{label} failed (exit {r.returncode})")

    run([str(d / "new_repos.py"), "--dir", str(d)], label="new repos")
    run([str(d / "shortages.py"), "--dir", str(d)], label="drug shortages")

    fz = d / "frozen"
    frozen_data = d / "log" / "frozen" / "predictions.tsv.gz"
    if not frozen_data.exists():
        run(["freeze.py"], cwd=fz, label="freeze (한 번만)")
    elif time.strftime("%d", time.gmtime()) <= "07":
        run(["score.py"], cwd=fz, label="score (매달 첫 주)")


if __name__ == "__main__":
    sys.exit(main())
