#!/usr/bin/env python3
"""저장소 생존 시계열. seed/repos_*.tsv 의 저장소를 GitHub API 로 다시 재고
log/repos/<날짜>.tsv.gz 에 한 판을 남긴다.

소멸·보관·마지막 푸시는 **관측해야만 생기는 기록**이다. 과거는 되살 수 없다.
Mangul 2019(28% URL 소실)은 단면 하나였다 — 이 파일이 그 단면을 시계열로 만든다.

실행: GH_TOKEN=... python -I repo_liveness.py [--dir <snapshots>] [--deadline-min 300]
재개: 같은 날짜 파일이 있으면 이미 적은 저장소는 건너뛴다.
"""
import argparse, gzip, json, os, pathlib, subprocess, sys, time, urllib.error, urllib.request

COLS = ["repo", "status", "archived", "stars", "pushed", "license", "disabled", "visibility"]


def token():
    t = os.environ.get("GH_TOKEN") or os.environ.get("GITHUB_TOKEN")
    if t:
        return t
    try:
        return subprocess.run(["gh", "auth", "token"], capture_output=True, text=True, timeout=10).stdout.strip()
    except Exception:
        return ""


def api(path, tok, timeout=30):
    req = urllib.request.Request(
        "https://api.github.com" + path,
        headers={"Accept": "application/vnd.github+json", "User-Agent": "research-snapshot/1.0",
                 **({"Authorization": f"Bearer {tok}"} if tok else {})},
    )
    for attempt in range(3):
        try:
            with urllib.request.urlopen(req, timeout=timeout) as r:
                return r.status, json.load(r), r.headers
        except urllib.error.HTTPError as e:
            if e.code in (403, 429) and attempt < 2:          # rate limit
                reset = e.headers.get("X-RateLimit-Reset")
                wait = max(5, min(900, int(reset) - int(time.time()))) if reset else 60
                time.sleep(wait)
                continue
            return e.code, {}, e.headers
        except Exception as e:
            if attempt < 2:
                time.sleep(5)
                continue
            return f"err:{type(e).__name__}", {}, {}
    return "err:retry", {}, {}


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--dir", default=str(pathlib.Path(__file__).parent))
    ap.add_argument("--deadline-min", type=float, default=float(os.environ.get("DEADLINE_MIN", "300")))
    a = ap.parse_args()
    d = pathlib.Path(a.dir)
    tok = token()

    repos, seen = [], set()
    for sp in sorted((d / "seed").glob("repos_*.tsv")):
        for line in sp.read_text().splitlines()[1:]:
            full = line.split("\t")[0].strip()
            if full.startswith("github.com/"):
                full = full[len("github.com/"):]
            if full and full.count("/") == 1 and full not in seen:
                seen.add(full)
                repos.append(full)

    outdir = d / "log" / "repos"
    outdir.mkdir(parents=True, exist_ok=True)
    run_date = time.strftime("%Y-%m-%d", time.gmtime())
    outp = outdir / f"{run_date}.tsv.gz"

    done, lines = set(), []
    if outp.exists():                                   # 재개
        with gzip.open(outp, "rt") as f:
            for i, line in enumerate(f):
                if i == 0:
                    continue
                lines.append(line.rstrip("\n"))
                done.add(line.split("\t")[0])

    t0, deadline = time.time(), time.time() + a.deadline_min * 60

    def flush():
        with gzip.open(outp, "wt") as f:
            f.write("\t".join(COLS) + "\n")
            f.write("\n".join(lines) + ("\n" if lines else ""))

    n = 0
    for full in repos:
        if full in done:
            continue
        if time.time() > deadline:
            flush()
            print(f"deadline: {len(lines)}/{len(repos)} — 다음 실행에서 이어 적는다")
            return 3
        status, j, _ = api("/repos/" + full, tok)
        if status == 200:
            lic = (j.get("license") or {}).get("spdx_id") or ""
            lines.append("\t".join([full, "ok", str(j.get("archived")), str(j.get("stargazers_count")),
                                    (j.get("pushed_at") or "")[:10], lic, str(j.get("disabled")),
                                    j.get("visibility") or ""]))
        else:
            lines.append("\t".join([full, str(status), "", "", "", "", "", ""]))
        n += 1
        time.sleep(0.12)                                # 2차 속도 제한 회피
        if n % 200 == 0:
            flush()
            print(f"{len(lines)}/{len(repos)} · {int(time.time() - t0)}s", flush=True)

    flush()
    gone = sum(1 for l in lines if l.split("\t")[1] == "404")
    print(f"done {run_date}: {len(lines)} repos, 404 {gone}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
