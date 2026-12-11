#!/usr/bin/env python3
"""S4 적격성 조사: 받은 PK-DB 원본 파일에서 연구별로 (1) 유전형-측정값 연결 가능성과
(2) CYP2D6 억제제·유도제 동시투여 여부를 기계적으로 센다.

판정 자체는 사람이 원문을 읽고 내리고(papers_read.md), 이 스크립트는 그 근거 수치를 만든다.

사용 (워크트리 루트에서):
  /home/neojun6007/research/.venv/bin/python \
    studies/02_cyp2d6_activity_system/work/scripts/s4_eligibility.py
"""
import csv, pathlib, re

W = pathlib.Path("studies/02_cyp2d6_activity_system/work")
DATA = W / "data/pkdb_datafiles"

# CYP2D6 활성을 바꾸는 동시투여 약물 (표현형 전환을 일으킨다)
PERTURB = ["quinidine", "paroxetine", "fluoxetine", "bupropion", "terbinafine",
           "cinacalcet", "zuojin", "pre-treatment", "pretreatment"]
GENO_COL = re.compile(r"cyp2d6[_ ]?genotype", re.I)
VALUE_COL = {"value", "mean", "median"}
# 유전형은 전용 열에만 있지 않다. group·name 열에 '*1/*10' 꼴로 들어 있는 경우가 더 흔하다.
DIP = re.compile(r"^\*\d+[A-Za-z]*(?:x[0-9N]+)?/\*?\w+$")
GROUPISH = {"group", "name", "individual", "id", "label", "choice"}


def scan_file(p):
    """한 TSV에서: 유전형(전용 열 또는 group류 열의 디플로타입 문자열), 값 열, 행 수, 교란 약물."""
    try:
        with p.open(encoding="utf-8", errors="replace") as f:
            rdr = csv.reader(f, delimiter="\t")
            head = next(rdr, None)
            if not head:
                return None
            cols = [c.strip().lower() for c in head]
            geno_idx = [i for i, c in enumerate(cols) if GENO_COL.fullmatch(c)]
            group_idx = [i for i, c in enumerate(cols) if c in GROUPISH]
            has_val = any(c in VALUE_COL for c in cols)
            n, found, dip_rows = 0, set(), 0
            for row in rdr:
                n += 1
                line = " ".join(row).lower()
                for d in PERTURB:
                    if d in line:
                        found.add(d)
                vals = [row[i].strip() for i in (geno_idx + group_idx) if i < len(row)]
                if any(DIP.match(v) for v in vals):
                    dip_rows += 1
            return dict(cols=cols, has_geno=bool(geno_idx) or dip_rows > 0,
                        has_val=has_val, rows=n, dip_rows=dip_rows, perturb=found)
    except Exception as e:
        return dict(error=str(e))


def main():
    studies = sorted(d.name for d in DATA.iterdir() if d.is_dir())
    print(f"연구 {len(studies)}개\n")
    print(f"{'연구':<16}{'유전형+값 파일':<32}{'행':>6}  교란 약물")
    print("-" * 92)
    summary = {}
    for s in studies:
        linked, best, perturb = [], 0, set()
        for p in sorted((DATA / s).glob("*.tsv")):
            r = scan_file(p)
            if not r or "error" in r:
                continue
            perturb |= r["perturb"]
            if r["has_geno"] and r["has_val"] and r.get("dip_rows"):
                linked.append((p.name, r["dip_rows"]))
                best = max(best, r["dip_rows"])
        name = ", ".join(f"{n}({c})" for n, c in linked) if linked else "— 없음"
        print(f"{s:<16}{name[:31]:<32}{best:>6}  {' '.join(sorted(perturb)) or '-'}")
        summary[s] = (bool(linked), best, sorted(perturb))

    print("\n== 요약")
    linked_y = [s for s, v in summary.items() if v[0]]
    print(f"유전형과 측정값이 같은 파일에 있는 연구: {len(linked_y)}/{len(studies)} — {' '.join(linked_y)}")
    pert = {s: v[2] for s, v in summary.items() if v[2]}
    print(f"교란 약물이 등장하는 연구: {len(pert)}")
    for s, d in pert.items():
        print(f"   {s}: {' '.join(d)}")


if __name__ == "__main__":
    main()
