#!/usr/bin/env python3
"""전 약물 릴리스 훑기의 **중간 상태**를 읽는다.

`rec_change_dates.py --drugs all`은 끝에서야 집계를 찍는다(109약물 × 90릴리스, 몇 시간).
그 전에 "지금까지 무엇이 보이는가"를 알려면 진행 중 출력문을 파싱해야 한다.
이 스크립트는 **읽기만** 한다 — 네트워크를 쓰지 않고, 끝난 약물 블록만 집계한다.

읽는 형식(rec_change_dates.py가 찍는 그대로):
  ===== <약물>
    <날짜> -> <날짜>: 권고문 N · 등급 M · 키 추가 A 삭제 R
    버전 K개 파싱, 수신 실패 F개        ← 이 줄이 있으면 그 약물은 끝났다

실행: python3 -I scripts/rec_change_dates_interim.py --out-txt <진행 중 출력문>
"""
import argparse, collections, re, sys

RE_DRUG = re.compile(r"^===== (.+)$")
RE_CH = re.compile(r"^  (\d{4}-\d{2}-\d{2}) -> (\d{4}-\d{2}-\d{2}): 권고문 (\d+) · 등급 (\d+) · "
                   r"키 추가 (\d+) 삭제 (\d+)")
RE_DONE = re.compile(r"^  버전 (\d+)개 파싱, 수신 실패 (\d+)개")


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--out-txt", required=True)
    a = ap.parse_args()

    drug = None
    done, pending = [], []
    cls_by_release = collections.defaultdict(dict)     # 날짜 -> {약물: 등급 변경 수}
    rec_by_release = collections.defaultdict(dict)
    miss_tot = ver_tot = 0
    for line in open(a.out_txt, encoding="utf-8", errors="replace"):
        m = RE_DRUG.match(line.rstrip("\n"))
        if m:
            if drug is not None and drug not in done:
                pending.append(drug)
            drug = m.group(1).strip()
            continue
        m = RE_CH.match(line.rstrip("\n"))
        if m and drug:
            d_to, n_rec, n_cls = m.group(2), int(m.group(3)), int(m.group(4))
            if n_cls:
                cls_by_release[d_to][drug] = n_cls
            if n_rec:
                rec_by_release[d_to][drug] = n_rec
            continue
        m = RE_DONE.match(line.rstrip("\n"))
        if m and drug:
            done.append(drug); ver_tot += int(m.group(1)); miss_tot += int(m.group(2))

    print(f"끝난 약물 {len(done)}개 · 진행 중 {len(pending)}개 "
          f"(마지막: {drug})")
    print(f"파싱한 버전 합계 {ver_tot}개 · 수신 실패 합계 {miss_tot}개\n")

    print("== 권고**등급**이 바뀐 릴리스 (지금까지)")
    if not cls_by_release:
        print("  없음")
    for d in sorted(cls_by_release):
        tot = sum(cls_by_release[d].values())
        print(f"  {d}  키 {tot:>4}개 · 약물 {len(cls_by_release[d])}개  "
              f"{dict(sorted(cls_by_release[d].items(), key=lambda kv: -kv[1])[:6])}")

    print("\n== 권고**문구**만 바뀐 릴리스 (등급 변경이 없는 릴리스만)")
    only_txt = {d: v for d, v in rec_by_release.items() if d not in cls_by_release}
    for d in sorted(only_txt):
        print(f"  {d}  키 {sum(only_txt[d].values()):>4}개 · 약물 {len(only_txt[d])}개")
    print(f"\n  등급 변경 릴리스 {len(cls_by_release)}개 · 문구만 바뀐 릴리스 {len(only_txt)}개")
    return 0


if __name__ == "__main__":
    sys.exit(main())
