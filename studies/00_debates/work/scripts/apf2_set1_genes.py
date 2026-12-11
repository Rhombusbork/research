#!/usr/bin/env python3
"""APF2(Pharmacogenomics J 2024, 10.1038/s41397-024-00338-x)의 보충자료에서
Set 1 — "CPIC 표현형 주석이 있는 미스센스 변이 145개, 10유전자" — 의 유전자 구성을 센다.

왜: 6차 판정문의 후보 E("CPIC↔APF2 라벨 의존 고리")의 첫 관문이다.
CPIC가 기능 등급 근거에 예측기 투표를 인용하는 유전자(TPMT·NUDT15·CYP2C9)가
APF2의 CPIC 라벨 집합에 들어 있으면 고리가 그 유전자에서 조인다.

입력은 내려받은 외부 파일이다(신뢰하지 않는 데이터). 경로를 인자로 받고,
인터프리터는 -I 로 띄운다.

실행:
  .venv/bin/python -I studies/00_debates/work/scripts/apf2_set1_genes.py \
      studies/00_debates/work/results/2026-12-11_ground-truth-sources/raw/Q16_지지_3ecf3369.txt
"""
import collections
import sys

import openpyxl

# CPIC findings 본문이 예측기 투표를 인용하는 유전자 (4·5차 수동 판독 결과)
VEP_CITING = {"TPMT": "26/26", "NUDT15": "6/6", "CYP2C9": "1/26"}


def main(path):
    wb = openpyxl.load_workbook(path, read_only=True, data_only=True)
    print(f"시트: {wb.sheetnames}\n")

    for name in wb.sheetnames:
        ws = wb[name]
        rows = list(ws.iter_rows(values_only=True))
        if not rows:
            print(f"-- {name}: 빈 시트")
            continue
        # 머리글 행 찾기: 'gene'을 담은 첫 행
        hdr_i, hdr = None, None
        for i, r in enumerate(rows[:10]):
            cells = [str(c).strip().lower() if c is not None else "" for c in r]
            if any(c == "gene" or c.startswith("gene") for c in cells):
                hdr_i, hdr = i, cells
                break
        print(f"-- 시트 '{name}': {len(rows)}행")
        if hdr is None:
            print(f"   머리글에 gene 열 없음. 첫 행: {rows[0]}")
            continue
        gi = next(i for i, c in enumerate(hdr) if c == "gene" or c.startswith("gene"))
        body = [r for r in rows[hdr_i + 1:] if r and r[gi] not in (None, "")]
        genes = collections.Counter(str(r[gi]).strip() for r in body)
        print(f"   머리글({hdr_i + 1}행): {hdr}")
        print(f"   데이터 {len(body)}행, 유전자 {len(genes)}개")
        for g, n in genes.most_common():
            mark = f"  ← CPIC가 VEP 투표 인용 ({VEP_CITING[g]})" if g in VEP_CITING else ""
            print(f"     {g:<12} {n:>4}{mark}")
        hit = sorted(set(genes) & set(VEP_CITING))
        print(f"   교차: VEP 투표 인용 유전자 중 이 시트에 있는 것 = {hit or '없음'}")
        if hit:
            print(f"   그 유전자들의 변이 수 합 = {sum(genes[g] for g in hit)} / {len(body)}")
        print()
    return 0


if __name__ == "__main__":
    if len(sys.argv) != 2:
        print(__doc__)
        sys.exit(2)
    sys.exit(main(sys.argv[1]))
