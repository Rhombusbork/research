#!/usr/bin/env python3
"""S10 자료 받기: AF DB 인간 프로테옴 tar(5.18 GB)에서 대상 유전자 조각 pdb.gz만 HTTP Range로 꺼낸다.

tar 구성원이 이름순이라(로컬 부분본 470개로 확인) 512바이트 블록 단위 이분 탐색으로
'AF-<acc>-F' 이상인 첫 헤더를 찾고, 거기서부터 헤더를 차례로 읽는다. 헤더는 ustar 표지와 체크섬으로 검증한다.
Actions의 전체 받기(3시간 제한으로 취소, run 49299413791)를 대신한다. 분석 규칙(RULES.md §2–4)은 바꾸지 않는다.

    python scripts/s10_fetch_range.py --outdir <afdir>
"""
import argparse
import os
import sys
import time
import urllib.request

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from s10_long_proteins import TARGETS  # noqa: E402

URL = "https://ftp.ebi.ac.uk/pub/databases/alphafold/latest/UP000005640_9606_HUMAN_v6.tar"
SIZE = 5_177_506_304
WIN = 1 << 20  # 1 MiB 창: gz 구성원 하나(대개 < 1 MiB)를 넘어 다음 헤더가 들어오게


def get(start, end):
    for k in range(6):
        try:
            req = urllib.request.Request(URL, headers={"Range": f"bytes={start}-{end - 1}"})
            with urllib.request.urlopen(req, timeout=60) as r:
                assert r.status == 206, r.status
                return r.read()
        except Exception as e:  # noqa: BLE001
            print(f"  재시도 {k + 1}: {e}", file=sys.stderr)
            time.sleep(2 * (k + 1))
    raise RuntimeError(f"Range {start}-{end} 실패")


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


def find_first_ge(key):
    lo, hi = 0, SIZE // 512  # 블록 색인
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
        off = h[0] + 512 + -(-h[2] // 512) * 512


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--outdir", required=True)
    a = ap.parse_args()
    os.makedirs(a.outdir, exist_ok=True)
    for acc, gene in TARGETS.items():
        prefix = f"AF-{acc}-F"
        h = find_first_ge(prefix)
        n = 0
        while h and h[1].startswith(prefix):
            off, name, size = h
            if name.endswith(".pdb.gz"):
                data = get(off + 512, off + 512 + size)
                assert len(data) == size
                open(os.path.join(a.outdir, name), "wb").write(data)
                n += 1
            nxt = off + 512 + -(-size // 512) * 512
            hb = get(nxt, nxt + 512)
            ph = parse_header(hb)
            h = (nxt, ph[0], ph[1]) if ph else None
        print(f"{gene} {acc}: 조각 {n}개")


if __name__ == "__main__":
    main()
