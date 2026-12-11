#!/usr/bin/env python3
"""CPIC의 G6PD 기능 등급이 1985년 WHO 분류(I~V)에 묶여 있는지, 그 구분이 실제 표현형·권고를
바꾸는지 센다.

배경: WHO는 2022년 기술자문단 권고(2024 공표, PMID 39070600 / PMC11276151)로 class II와 III를
단일 class B로 합쳤다. 이유는 두 class를 가르던 활성 10% 문턱을 개인 간 변이가 넘나들고,
두 class의 임상 양상이 같다는 것이다. CPIC의 clinicalfunctionalstatus는 "II/Deficient" 처럼
구(舊) class 번호를 담는다.

묻는 것 셋:
  1. CPIC G6PD 대립유전자가 구 class 번호별로 몇 개인가
  2. 그 번호가 CPIC의 표현형(phenotype)·활성값을 다르게 만드는가  ← 아니면 발견은 표면적이다
  3. 근거 강도(strength) 분포

실행:
  .venv/bin/python studies/00_debates/work/scripts/g6pd_who_class.py
"""
import collections
import json
import sys
import urllib.request

API = "https://api.cpicpgx.org/v1"
UA = {"User-Agent": "research-answer-key-audit/1.0"}


def get(path):
    url = f"{API}/{path}"
    with urllib.request.urlopen(urllib.request.Request(url, headers=UA), timeout=60) as r:
        return url, json.loads(r.read())


def main():
    urls = []
    u, alleles = get(
        "allele?genesymbol=eq.G6PD"
        "&select=name,clinicalfunctionalstatus,activityvalue,functionalstatus,strength,findings,citations,version"
    )
    urls.append(u)

    # 표현형 매핑: CPIC가 디플로타입을 어떤 표현형으로 보내는가.
    # limit을 걸면 1페이지만 와서 분포가 비대표가 된다(이전 판의 "2000건"이 그 artifact였다).
    # 전체를 페이지로 끝까지 받는다.
    pheno, step, off = [], 5000, 0
    while True:
        u = (f"diplotype?genesymbol=eq.G6PD&select=diplotype,generesult"
             f"&order=diplotype.asc&limit={step}&offset={off}")
        u, page = get(u)
        urls.append(u)
        pheno += page
        if len(page) < step:
            break
        off += step

    print("== 조회 URL")
    for x in urls:
        print("  ", x[:160])

    print(f"\n== G6PD 대립유전자 {len(alleles)}개")

    # 1. 구 WHO class 번호별 분포
    def roman(status):
        if not status:
            return "(없음)"
        return status.split("/")[0].strip()

    def phen(status):
        if not status or "/" not in status:
            return status or "(없음)"
        return status.split("/", 1)[1].strip()

    by_roman = collections.Counter(roman(a["clinicalfunctionalstatus"]) for a in alleles)
    print("\n-- 1. clinicalfunctionalstatus의 구 WHO class 번호")
    for k, v in sorted(by_roman.items()):
        print(f"   {k:<12} {v:>4}")

    # 2. 그 번호가 표현형·활성값을 가르는가
    print("\n-- 2. class 번호 → CPIC 표현형 / 활성값 교차표")
    cross = collections.Counter(
        (roman(a["clinicalfunctionalstatus"]), phen(a["clinicalfunctionalstatus"]), a.get("activityvalue"))
        for a in alleles
    )
    for (r, p, av), v in sorted(cross.items(), key=lambda x: (str(x[0][0]), str(x[0][1]))):
        print(f"   {r:<12} -> {p:<26} activityvalue={av!s:<6} {v:>4}개")

    merged = {r: set() for r in by_roman}
    for a in alleles:
        merged[roman(a["clinicalfunctionalstatus"])].add(phen(a["clinicalfunctionalstatus"]))
    ii, iii = merged.get("II", set()), merged.get("III", set())
    print(f"\n   class II의 표현형 집합  = {sorted(ii)}")
    print(f"   class III의 표현형 집합 = {sorted(iii)}")
    print(f"   → II와 III가 같은 표현형으로 가는가: {ii == iii and bool(ii)}")
    print("   (같다면 WHO의 II·III 병합은 CPIC의 실행 가능한 배정을 바꾸지 않는다)")

    # 3. 근거 강도
    print("\n-- 3. 근거 강도(strength) 분포")
    for k, v in collections.Counter(a.get("strength") for a in alleles).most_common():
        print(f"   {k!s:<14} {v:>4}")

    # 4. findings가 WHO/PMID 22293322에 기댄 비율
    whoish = [a for a in alleles if a.get("findings") and "22293322" in a["findings"]]
    cited = [a for a in alleles if "22293322" in (a.get("citations") or [])]
    print(f"\n-- 4. findings 본문이 PMID 22293322을 가리키는 대립유전자: {len(whoish)}/{len(alleles)}")
    print(f"   citations 배열에 22293322이 있는 대립유전자: {len(cited)}/{len(alleles)}")
    print(f"   allele 레코드 version 집합: {sorted({a.get('version') for a in alleles})}")

    # 5. 표현형 쪽에서 구 class 번호가 쓰이는가
    print(f"\n-- 5. diplotype 레코드 {len(pheno)}개 전체의 generesult 분포 (페이지 전부 수신)")
    for k, v in collections.Counter(p.get("generesult") for p in pheno).most_common():
        print(f"   {k!s:<32} {v:>5}")
    uses_roman = [p for p in pheno if p.get("generesult") and any(
        p["generesult"].strip().startswith(x) for x in ("I/", "II/", "III/", "IV/", "V/"))]
    print(f"   generesult가 구 class 번호로 시작하는 레코드: {len(uses_roman)}/{len(pheno)}")

    return 0


if __name__ == "__main__":
    sys.exit(main())
