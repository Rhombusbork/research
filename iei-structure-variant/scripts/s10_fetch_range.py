#!/usr/bin/env python3
"""S10 자료 받기: AF DB 인간 프로테옴 tar(5.18 GB)에서 대상 유전자 조각 pdb.gz만 HTTP Range로 꺼낸다.

tar 구성원이 이름순이라(로컬 부분본 470개로 확인) 512바이트 블록 단위 이분 탐색으로
'AF-<acc>-F' 이상인 첫 헤더를 찾고, 거기서부터 헤더를 차례로 읽는다. 헤더는 ustar 표지와 체크섬으로 검증한다.
Actions의 전체 받기(3시간 제한으로 취소, run 49299413791)를 대신한다. 분석 규칙(RULES.md §2–4)은 바꾸지 않는다.

견고성(2026-12-15 첫 실행이 HTTPS 연결 거부로 실패한 뒤 추가):
- 같은 파일을 HTTPS → HTTP 순으로 시도한다(이 컴퓨터에서 ftp.ebi.ac.uk:443만 거부, :80은 206 응답).
- 끊긴 응답은 받은 바이트 뒤부터 이어받는다. 재시도는 지수 대기(최대 60초), 요청 사이 0.2초 쉰다.
- 찾은 오프셋은 <outdir>/_index.json에, 받은 파일은 크기가 맞으면 건너뛴다 → 다시 돌리면 이어서 한다.
- 받은 pdb.gz는 gzip CRC로 검증한다(HTTP 경로의 무결성 확인).

    python scripts/s10_fetch_range.py --outdir <afdir>
"""
import argparse
import gzip
import json
import os
import sys
import time
import urllib.request

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from s10_long_proteins import TARGETS  # noqa: E402

PATH = "ftp.ebi.ac.uk/pub/databases/alphafold/latest/UP000005640_9606_HUMAN_v6.tar"
URLS = [f"https://{PATH}", f"http://{PATH}"]
SIZE = 5_177_506_304
WIN = 256 << 10
TRIES = 12
_pref = [0]  # 마지막으로 성공한 URL 색인부터 시도


def _once(url, start, end):
    req = urllib.request.Request(url, headers={"Range": f"bytes={start}-{end - 1}",
                                               "User-Agent": "s10-range-fetch/1.0"})
    with urllib.request.urlopen(req, timeout=60) as r:
        if r.status != 206:
            raise RuntimeError(f"HTTP {r.status}")
        out = bytearray()
        try:
            while True:
                chunk = r.read(1 << 16)
                if not chunk:
                    break
                out += chunk
        except Exception:  # noqa: BLE001  받은 데까지 돌려주고 호출자가 이어받는다
            pass
        return bytes(out)


def get(start, end):
    buf = bytearray()
    for k in range(TRIES):
        url = URLS[(_pref[0] + k) % len(URLS)]
        try:
            part = _once(url, start + len(buf), end)
            buf += part
            if len(buf) >= end - start:
                _pref[0] = URLS.index(url)
                time.sleep(0.2)
                return bytes(buf[: end - start])
            print(f"  이어받기 {len(buf)}/{end - start} ({url.split(':')[0]})", file=sys.stderr)
            time.sleep(1)
        except Exception as e:  # noqa: BLE001
            print(f"  재시도 {k + 1}/{TRIES} ({url.split(':')[0]}): {e}", file=sys.stderr)
            time.sleep(min(60, 2 ** (k // len(URLS))))
    raise RuntimeError(f"Range {start}-{end} 실패 ({TRIES}회)")


def parse_header(b):
    if len(b) < 512 or b[257:262] != b"ustar":
        return None
    chk = sum(b[:148]) + 8 * 32 + sum(b[156:512])
    try:
        if int(b[148:156].split(b"\0")[0].strip() or b"0", 8) != chk:
            return None
        size = int(b[124:136].split(b"\0")[0].strip() or b"0", 8)
    except ValueError:
        return None
    return b[:100].split(b"\0")[0].decode(), size


def first_header_from(off):
    """off(512 정렬) 이후 처음 나오는 헤더 (오프셋, 이름, 크기)."""
    while off < SIZE:
        buf = get(off, min(off + WIN, SIZE))
        for i in range(0, len(buf) - 511, 512):
            h = parse_header(buf[i:i + 512])
            if h:
                return off + i, h[0], h[1]
        off += len(buf) - (len(buf) % 512)
    return None


def nxt(h):
    return h[0] + 512 + -(-h[2] // 512) * 512


def find_first_ge(key, lo_off=0):
    lo, hi = lo_off // 512, SIZE // 512  # 블록 색인
    while hi - lo > (WIN // 512):
        mid = (lo + hi) // 2
        h = first_header_from(mid * 512)
        if h is None or h[1] >= key:
            hi = mid
        else:
            lo = mid
    off = lo * 512
    while True:  # lo 이후 순차로 key 이상인 첫 헤더
        h = first_header_from(off)
        if h is None or h[1] >= key:
            return h
        off = nxt(h)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--outdir", required=True)
    a = ap.parse_args()
    os.makedirs(a.outdir, exist_ok=True)
    ipath = os.path.join(a.outdir, "_index.json")
    index = json.load(open(ipath)) if os.path.exists(ipath) else {}
    lo_off = 0
    for acc in sorted(TARGETS):  # 이름순 → 앞 유전자의 위치를 다음 탐색의 하한으로 쓴다
        gene, prefix = TARGETS[acc], f"AF-{acc}-F"
        if acc in index and index[acc]["done"]:
            print(f"{gene} {acc}: 이미 받음 ({len(index[acc]['files'])}개)")
            lo_off = index[acc]["start"]
            continue
        if acc in index:
            h = first_header_from(index[acc]["start"])
        else:
            h = find_first_ge(prefix, lo_off)
            index[acc] = {"start": h[0], "files": {}, "done": False}
            json.dump(index, open(ipath, "w"), indent=1)
        lo_off = index[acc]["start"]
        while h and h[1].startswith(prefix):
            off, name, size = h
            dest = os.path.join(a.outdir, name)
            if name.endswith(".pdb.gz") and not (os.path.exists(dest) and os.path.getsize(dest) == size):
                data = get(off + 512, off + 512 + size)
                gzip.decompress(data)  # CRC 검증, 깨지면 예외
                open(dest, "wb").write(data)
            if name.endswith(".pdb.gz"):
                index[acc]["files"][name] = size
                json.dump(index, open(ipath, "w"), indent=1)
            hb = get(nxt(h), nxt(h) + 512)
            ph = parse_header(hb)
            h = (nxt(h), ph[0], ph[1]) if ph else None
        index[acc]["done"] = True
        json.dump(index, open(ipath, "w"), indent=1)
        print(f"{gene} {acc}: 조각 {len(index[acc]['files'])}개")


if __name__ == "__main__":
    main()
