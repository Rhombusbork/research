#!/usr/bin/env python3
"""S4 입력: PK-DB 큐레이션 원본 파일을 13개 연구에 대해 일괄 수집한다.

사용자 승인: 2026-12-11 대화에서 일괄 수집 허용.
출처: work/data/datafile_index.tsv (PK-DB `_datafiles/` 색인, fetch_datafile_index.py 출력)
대상: 연구 02의 13개 연구 이름으로 시작하는 파일 (숨김 TSV `.Name_*.tsv` 포함) 전 유형.

라이선스: 13개 연구 모두 PK-DB licence=closed → 받은 파일은 저장소에 커밋하지 않는다(.gitignore).
대신 목록·크기·sha256을 results/에 남겨 재현을 확인할 수 있게 한다.

증분 저장: 이미 받은 파일은 건너뛴다. 매 파일마다 로그를 한 줄씩 쓴다.

사용 (워크트리 루트에서):
  /home/neojun6007/research/.venv/bin/python studies/02_cyp2d6_activity_system/work/scripts/fetch_pkdb_datafiles.py
"""
import csv, hashlib, pathlib, re, sys, time, urllib.request

ROOT = pathlib.Path("studies/02_cyp2d6_activity_system/work")
INDEX = ROOT / "data/datafile_index.tsv"
DEST = ROOT / "data/pkdb_datafiles"
OUTDIR = ROOT / "results/2026-12-11_s4_fetch"
STUDIES = ["Abduljalil2010", "Bae2014", "Chen2017", "Donzelli2014", "Dorado2017", "Gaedigk2013",
           "Jin2008", "Molanaei2010", "Qiu2016", "Schoedel2012", "Streetman1999", "Tseng1996", "Wu2014"]
PAT = re.compile(r"^\.?(" + "|".join(STUDIES) + r")(?=[_.])")
UA = {"User-Agent": "research-cyp2d6-s4/1.0"}


def fetch(url, max_rounds=400, max_stalls=6):
    """끊긴 응답(IncompleteRead)이 잦다 — 서버가 48KB 즈음에서 끊는다.
    조각으로 읽어 받은 만큼 보존하고 Range로 이어받는다. 선언 길이에 도달해야 성공으로 본다.
    고정 횟수로 끊으면 큰 파일(~1MB)이 한도에 걸린다 → **진전이 있는 동안은 계속**하고,
    진전 없는 회차가 연속 max_stalls번이면 포기한다."""
    body, declared, last, stalls = b"", None, None, 0
    for i in range(max_rounds):
        before = len(body)
        try:
            h = dict(UA)
            if body:
                h["Range"] = f"bytes={len(body)}-"
            with urllib.request.urlopen(urllib.request.Request(url, headers=h), timeout=120) as r:
                if declared is None and not body:
                    cl = r.headers.get("Content-Length")
                    declared = int(cl) if cl else None
                while True:
                    try:
                        chunk = r.read(65536)
                    except Exception as e:      # IncompleteRead 등: 받은 조각까지 보존한다
                        last, chunk = e, (getattr(e, "partial", b"") or b"")
                        body += chunk
                        chunk = b""
                        break
                    if not chunk:
                        break
                    body += chunk
            if declared is None or len(body) >= declared:
                return 200, body
        except urllib.error.HTTPError as e:
            if e.code == 416 and body:          # 이어받을 것이 없다 = 이미 다 받았다
                return 200, body
            return e.code, b""
        except Exception as e:
            last = e
        if len(body) == before:                 # 진전이 없을 때만 쉰다
            stalls += 1
            if stalls >= max_stalls:
                break
            time.sleep(2)
        else:
            stalls = 0
    print(f"# INCOMPLETE {url} :: {len(body)}/{declared} :: {last}", file=sys.stderr, flush=True)
    return (None, b"") if not body else (206, body)


def main():
    DEST.mkdir(parents=True, exist_ok=True)
    OUTDIR.mkdir(parents=True, exist_ok=True)
    rows = []
    with INDEX.open() as f:
        for r in csv.DictReader(f, delimiter="\t"):
            m = PAT.match(r["basename"])
            if m:
                rows.append((m.group(1), r["basename"], r["file_url"]))
    print(f"대상 파일 {len(rows)}개 / 연구 {len({s for s, _, _ in rows})}개", flush=True)

    log = OUTDIR / "fetch_log.tsv"
    new = not log.exists()
    with log.open("a", buffering=1) as lf:
        if new:
            lf.write("study\tbasename\tstatus\tbytes\tsha256\n")
        for study, base, url in rows:
            out = DEST / study / base.lstrip(".")
            if out.exists() and out.stat().st_size > 0:
                continue
            status, body = fetch(url)
            if status == 200 and body:
                out.parent.mkdir(parents=True, exist_ok=True)
                out.write_bytes(body)
            lf.write(f"{study}\t{base}\t{status}\t{len(body)}\t{hashlib.sha256(body).hexdigest() if body else ''}\n")
            time.sleep(0.5)

    # 최종 목록 (로그와 별개로, 디스크에 있는 것 기준)
    with (OUTDIR / "manifest.tsv").open("w") as mf:
        mf.write("study\tfile\tbytes\tsha256\n")
        n = 0
        for p in sorted(DEST.rglob("*")):
            if p.is_file():
                n += 1
                mf.write(f"{p.parent.name}\t{p.name}\t{p.stat().st_size}\t{hashlib.sha256(p.read_bytes()).hexdigest()}\n")
    print(f"디스크에 있는 파일 {n}개 → {OUTDIR/'manifest.tsv'}", flush=True)


if __name__ == "__main__":
    main()
