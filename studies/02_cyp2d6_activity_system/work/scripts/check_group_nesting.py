#!/usr/bin/env python3
"""PK-DB 군이 서로 겹치는지(상위-하위 중첩) 전수 점검한다.

S3은 PK-DB의 `group_pk`가 서로 겹치지 않는다고 가정하고 피험자를 더했다.
Donzelli2014 원문을 읽다가 그 가정이 깨지는 것을 발견했다 — 유전형 군이
상위 군(`parent`) 아래 중첩돼 있고, **하위 군의 `group_count`가 상위 군의 인원**이다.

받은 `*_TabGroups.tsv`의 `parent` 열로 13개 연구를 전수 확인한다.

사용 (워크트리 루트에서):
  /home/neojun6007/research/.venv/bin/python \
    studies/02_cyp2d6_activity_system/work/scripts/check_group_nesting.py
"""
import csv, pathlib

W = pathlib.Path("studies/02_cyp2d6_activity_system/work")
DATA = W / "data/pkdb_datafiles"


def main():
    print(f"{'연구':<16}{'유전형 군':>9}{'상위가 all 아닌 것':>18}  구조")
    print("-" * 86)
    flagged = []
    for d in sorted(p for p in DATA.iterdir() if p.is_dir()):
        f = d / f"{d.name}_TabGroups.tsv"
        if not f.exists():
            print(f"{d.name:<16}{'—':>9}{'—':>18}  TabGroups.tsv 없음")
            continue
        rows = list(csv.DictReader(f.open(encoding="utf-8", errors="replace"), delimiter="\t"))
        geno = [r for r in rows if (r.get("measurement_type") or "").lower() == "cyp2d6 genotype"]
        nested = [r for r in geno if (r.get("parent") or "").strip() not in ("all", "NA", "")]
        # 상위 군의 인원
        size = {r["name"]: r.get("group_count") for r in rows}
        note = ""
        if nested:
            par = {}
            for r in nested:
                par.setdefault(r["parent"], []).append((r["choice"], r.get("group_count")))
            note = " · ".join(f"{p}(n={size.get(p,'?')}) ⊃ " +
                              ",".join(c for c, _ in v) for p, v in par.items())
            flagged.append(d.name)
        print(f"{d.name:<16}{len(geno):>9}{len(nested):>18}  {note[:60]}")
        if nested:
            for p, v in par.items():
                print(f"{'':<16}  상위 {p}: 실제 인원 {size.get(p)} · 하위 {len(v)}개가 각각 "
                      f"{', '.join(str(n) for _, n in v)}명으로 적혀 있다")
    print()
    if flagged:
        print(f"**중첩 있음: {' '.join(flagged)}** → 하위 군의 group_count를 더하면 인원이 부풀려진다")
    else:
        print("중첩 없음")


if __name__ == "__main__":
    main()
