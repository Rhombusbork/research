#!/usr/bin/env python3
"""Q26 — Hajto 2026이 정답지로 쓴 PharmVar 기능 배정이 CPIC 기능 등급과 같은 값인가.

왜 묻는가: 8차에서 이 연구를 종료하면서 "종료를 뒤집는 유일한 조건"으로 남긴 질문이다.
Hajto 외(Pharmacogenomics J 2026, PMID 41803106)는 본문에 CPIC를 한 번도 쓰지 않고
PharmVar v6.0.10의 star allele 기능 배정을 정답지로 썼다. 두 라벨이 같다면 그들은 사실상
CPIC 등급으로 예측기를 채점한 것이고, 6차가 내린 "동료심사 3편 중 1편만 CPIC를 썼다"도
다시 써야 한다. 다르다면 그 불일치 자체가 남은 질문이 된다.

입력: Hajto 2026 Supplementary Table (MOESM3, `pharmvar-variants-scores`).
      Europe PMC `PMC12971486/supplementaryFiles`로 받은 zip 안에 있다.
      **내려받은 외부 파일이다** — 경로를 인자로 받고 인터프리터는 -I로 띄운다.
비교 상대: CPIC API `allele.clinicalfunctionalstatus` (라이브 조회).

맞추는 방법: PharmVar의 sub-allele(`CYP2C9*8.003`)을 core allele(`*8`)로 접고,
core 안에서 라벨이 갈리면 그 사실을 따로 센다. CPIC 쪽 이름(`*8`)과 문자열로 맞춘다.

실행:
  .venv/bin/python -I studies/00_debates/work/scripts/pharmvar_vs_cpic.py <MOESM3.xls>
"""
import argparse
import collections
import csv
import json
import pathlib
import re
import sys
import urllib.request

import xlrd

CPIC = "https://api.cpicpgx.org/v1"
UA = {"User-Agent": "research-answer-key-audit/1.0"}

# 두 출처가 쓰는 어휘를 같은 표면형으로 맞춘다 (대소문자·공백만 정규화, 뜻은 바꾸지 않는다)
def norm_label(s):
    s = (s or "").strip().lower()
    return re.sub(r"\s+", " ", s)


def cpic_alleles(gene):
    url = f"{CPIC}/allele?genesymbol=eq.{gene}&select=name,clinicalfunctionalstatus,strength"
    with urllib.request.urlopen(urllib.request.Request(url, headers=UA), timeout=60) as r:
        return url, json.loads(r.read())


def core(star):
    """CYP2C9*8.003 -> *8 ; CYP2D6*1 -> *1 ; rs114096998.2 -> None(별 이름이 아님)"""
    m = re.match(r"^[A-Z0-9]+\*(\d+)(?:\.\d+)?$", star)
    return f"*{m.group(1)}" if m else None


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("xls", help="Hajto 2026 MOESM3 (pharmvar-variants-scores)")
    ap.add_argument("--out", required=True)
    a = ap.parse_args()
    outdir = pathlib.Path(a.out)
    outdir.mkdir(parents=True, exist_ok=True)

    sheet = xlrd.open_workbook(a.xls).sheet_by_index(0)
    hdr = {str(c.value): n for n, c in enumerate(sheet.row(0))}
    need = ("gene_name", "star_allele", "function")
    for h in need:
        if h not in hdr:
            print(f"열 없음: {h}. 가진 열: {sorted(hdr)}")
            return 2

    # PharmVar 쪽: core allele -> 라벨 집합
    pv = collections.defaultdict(lambda: collections.defaultdict(set))
    rows_used = 0
    for r in range(1, sheet.nrows):
        row = sheet.row(r)
        gene = str(row[hdr["gene_name"]].value).strip()
        star = str(row[hdr["star_allele"]].value).strip()
        fn = norm_label(str(row[hdr["function"]].value))
        c = core(star)
        if not gene or not c:
            continue
        pv[gene][c].add(fn)
        rows_used += 1

    print(f"입력: {a.xls}")
    print(f"행 {sheet.nrows - 1}개 중 star allele로 읽힌 것 {rows_used}개, 유전자 {len(pv)}개\n")

    genes = sorted(pv)
    summary, per_allele = [], []
    urls = []

    for gene in genes:
        try:
            url, alleles = cpic_alleles(gene)
        except Exception as e:
            print(f"== {gene}: CPIC 조회 실패 {e}")
            continue
        urls.append(url)
        cp = {a_["name"].strip(): (a_.get("clinicalfunctionalstatus"), a_.get("strength"))
              for a_ in alleles}

        split = {k: v for k, v in pv[gene].items() if len(v) > 1}
        both, agree, disagree, pv_only, cp_only = 0, 0, [], [], []
        for c, labels in sorted(pv[gene].items()):
            pvl = sorted(labels)[0] if len(labels) == 1 else "|".join(sorted(labels))
            if c in cp:
                both += 1
                cpl = norm_label(cp[c][0])
                if len(labels) == 1 and pvl == cpl:
                    agree += 1
                else:
                    disagree.append((c, pvl, cpl, cp[c][1]))
                per_allele.append([gene, c, pvl, cp[c][0], cp[c][1],
                                   "일치" if (len(labels) == 1 and pvl == cpl) else "불일치"])
            else:
                pv_only.append(c)
                per_allele.append([gene, c, pvl, "", "", "CPIC에 없음"])
        for c in sorted(cp):
            if c.startswith("*") and c not in pv[gene]:
                cp_only.append(c)

        rate = f"{agree}/{both}" + (f" ({100*agree/both:.0f}%)" if both else "")
        print(f"== {gene}: PharmVar core {len(pv[gene])}개 · CPIC {len(cp)}개 · 둘 다 {both}개 "
              f"→ 라벨 일치 {rate}")
        if split:
            print(f"   sub-allele 사이 라벨이 갈리는 core {len(split)}개: "
                  f"{ {k: sorted(v) for k, v in list(split.items())[:3]} }")
        for c, pvl, cpl, st in disagree[:8]:
            print(f"   불일치 {c:<8} PharmVar='{pvl}'  CPIC='{cpl}' (강도 {st})")
        if len(disagree) > 8:
            print(f"   … 불일치 {len(disagree)}개 중 8개만 표시")
        summary.append((gene, len(pv[gene]), len(cp), both, agree, len(disagree),
                        len(pv_only), len(cp_only)))

    # --- 핵심 교차표: "배정 안 함"과 "다르게 배정함"을 가른다 ---
    # 문자열이 다르다고 전부 불일치가 아니다. 한쪽이 라벨을 아예 안 붙인 경우(커버리지 공백)와
    # 양쪽이 서로 다른 기능을 배정한 경우(진짜 불일치)는 다른 사건이다.
    ACTIONABLE = {"normal function", "decreased function", "no function", "increased function"}
    UNCERTAIN = {"uncertain function"}

    def kind(label):
        if label in ACTIONABLE:
            return "배정"
        if label in UNCERTAIN:
            return "불확실"
        return "미배정"   # function not assigned / unknown function / 빈 값

    print("\n== 핵심 교차표 (양쪽 다 있는 대립유전자만, sub-allele 라벨이 갈리는 core는 제외)")
    cross = collections.Counter()
    real_diff, uncertain_gap = [], []
    for gene, c, pvl, cpl_raw, st, verdict in per_allele:
        if verdict == "CPIC에 없음" or "|" in pvl:
            continue
        cpl = norm_label(cpl_raw)
        kp, kc = kind(pvl), kind(cpl)
        cross[(kp, kc)] += 1
        if kp == "배정" and kc == "배정" and pvl != cpl:
            real_diff.append((gene, c, pvl, cpl, st))
        elif {kp, kc} == {"배정", "불확실"}:
            uncertain_gap.append((gene, c, pvl, cpl, st))

    kinds = ["배정", "불확실", "미배정"]
    print(f"{'PharmVar \\\\ CPIC':<16}" + "".join(f"{k:>10}" for k in kinds) + f"{'합':>8}")
    for kp in kinds:
        row = [cross[(kp, kc)] for kc in kinds]
        print(f"{kp:<16}" + "".join(f"{v:>10}" for v in row) + f"{sum(row):>8}")
    tot = sum(cross.values())
    same = sum(cross[(k, k)] for k in kinds)
    print(f"{'합':<16}" + "".join(f"{sum(cross[(kp, kc)] for kp in kinds):>10}" for kc in kinds)
          + f"{tot:>8}")

    both_act = cross[("배정", "배정")]
    print(f"\n양쪽 다 **실행 가능한 기능**을 배정한 대립유전자: {both_act}개")
    print(f"  그중 **서로 다른 기능**: {len(real_diff)}개"
          + (f" ({100*len(real_diff)/both_act:.1f}%)" if both_act else ""))
    for g, c, pvl, cpl, st in real_diff:
        print(f"    {g} {c:<8} PharmVar='{pvl}'  CPIC='{cpl}' (CPIC 강도 {st})")
    print(f"\n한쪽만 '불확실'인 대립유전자: {len(uncertain_gap)}개")
    for g, c, pvl, cpl, st in uncertain_gap[:12]:
        print(f"    {g} {c:<8} PharmVar='{pvl}'  CPIC='{cpl}' (CPIC 강도 {st})")
    if len(uncertain_gap) > 12:
        print(f"    … {len(uncertain_gap)}개 중 12개만 표시")

    print("\n== 유전자별 요약 (거친 문자열 비교 — 위 교차표가 본 수치다)")
    print(f"{'유전자':<10}{'PV core':>9}{'CPIC':>7}{'둘 다':>7}{'일치':>7}{'불일치':>8}"
          f"{'PV만':>7}{'CPIC만':>8}")
    tb = ta = 0
    for g, npv, ncp, both, agree, dis, pvo, cpo in summary:
        print(f"{g:<10}{npv:>9}{ncp:>7}{both:>7}{agree:>7}{dis:>8}{pvo:>7}{cpo:>8}")
        tb += both
        ta += agree
    print(f"{'합계':<10}{'':>9}{'':>7}{tb:>7}{ta:>7}")
    if tb:
        print(f"\n전체 라벨 일치율: {ta}/{tb} = {100*ta/tb:.1f}%")

    path = outdir / "pharmvar_cpic_alleles.tsv"
    with path.open("w", newline="") as f:
        w = csv.writer(f, delimiter="\t")
        w.writerow(["gene", "core_allele", "pharmvar_function", "cpic_clinicalfunctionalstatus",
                    "cpic_strength", "verdict"])
        w.writerows(sorted(per_allele))
    print(f"\n대립유전자별 표: {path}")
    print("조회한 CPIC URL:")
    for u in urls:
        print("  ", u[:140])
    return 0


if __name__ == "__main__":
    sys.exit(main())
