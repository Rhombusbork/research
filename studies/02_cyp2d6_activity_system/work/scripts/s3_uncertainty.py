#!/usr/bin/env python3
"""S3 사후 분석: CEPAM 자신의 신뢰구간을 디플로타입으로 전파해, 재분류가 추정 불확실성을
넘어서는지 센다. (검토에서 지적된 누락 — RULES.md에 불확실성 조항이 없었다.)

CEPAM Table 2는 대립유전자마다 APA 점추정치와 95% CI를 준다(`activity_tables.tsv`의
`apa_limited_lo/hi`). S3 주 분석은 점추정치만 썼다. 여기서는:

  1) 대립유전자 수준: CPIC 활성값(×100)이 그 대립유전자의 APA 95% CI 안에 드는가
     → 들면 두 체계는 그 대립유전자에서 **구별되지 않는다**
  2) 디플로타입 수준: 두 대립유전자의 CI를 더해 구간을 만든다(양끝 합 = 경계 구간).
     상관을 모르므로 이것은 보수적 범위이지 정식 CI가 아니다. 그렇게 표기한다
  3) 재분류된 행마다: (a) CPIC 활성점수가 그 구간 안에 드는가
                      (b) 넘었다는 범주 경계가 그 구간 안에 드는가
     둘 중 하나라도 참이면 그 재분류는 **추정 불확실성 안에 있다**

사용 (워크트리 루트에서):
  PYTHONPATH=studies/02_cyp2d6_activity_system/work/scripts \
    /home/neojun6007/research/.venv/bin/python \
    studies/02_cyp2d6_activity_system/work/scripts/s3_uncertainty.py
"""
import csv, pathlib
import s3_lib as L

W = pathlib.Path("studies/02_cyp2d6_activity_system/work")
ASSIGN = W / "results/2026-12-11_s3_reclassification/s3_assignments.tsv"
BOUNDS = (1.25, 2.25)


def load_ci():
    """대립유전자 -> (점추정, lo, hi). CI가 없는 값(0·100 등 고정값)은 폭 0으로 둔다."""
    out = {}
    with (W / "data/activity_tables.tsv").open() as f:
        for r in csv.DictReader(f, delimiter="\t"):
            p = L.num(r["apa_limited"])
            if p is None:
                continue
            lo, hi = L.num(r["apa_limited_lo"]), L.num(r["apa_limited_hi"])
            out[r["allele"]] = (p, lo if lo is not None else p, hi if hi is not None else p)
    return out


def dip_interval(alleles, ci):
    """디플로타입 점수의 보수적 범위. 복제는 RULES §5와 같은 68.4% 규칙."""
    pt = lo = hi = 0.0
    for a, tag in alleles:
        n = 1 if tag is None else 2
        f = (1 + 0.684 * (n - 1)) / 100
        p, l, h = ci[a]
        pt += p * f
        lo += l * f
        hi += h * f
    return round(pt, 4), round(lo, 4), round(hi, 4)


def main():
    ci = load_ci()

    print("== 1. 대립유전자 수준: CPIC 활성값이 CEPAM 95% CI 안에 드는가")
    print(f"{'대립유전자':<10}{'CPIC AV×100':>12}{'APA':>8}{'95% CI':>18}   판정")
    rows = list(csv.DictReader(ASSIGN.open(), delimiter="\t"))
    used = set()
    for r in rows:
        for a, _ in (L.parse_diplotype(r["diplotype"]) or []):
            used.add(a)
    with (W / "data/activity_tables.tsv").open() as f:
        av = {x["allele"]: L.num(x["cpic_activityvalue"]) for x in csv.DictReader(f, delimiter="\t")}
    inside = []
    for a in sorted(used, key=lambda x: int(x[1:])):
        p, lo, hi = ci[a]
        v = (av.get(a) or 0) * 100
        ins = lo <= v <= hi
        if ins and lo != hi:
            inside.append(a)
        band = f"[{lo}–{hi}]" if lo != hi else "(CI 없음)"
        print(f"{a:<10}{v:>12.1f}{p:>8}{band:>18}   {'**구별 안 됨**' if ins and lo != hi else ('동일값' if lo == hi and v == p else '구별됨')}")
    print(f"\n   CI가 CPIC 값을 포함하는 대립유전자: {len(inside)}종 — {' '.join(inside) or '없음'}")

    print("\n== 2. 재분류된 행: 추정 불확실성 안인가")
    re_rows = [r for r in rows if r["reclassified"] == "Y"]
    robust, fragile = [], []
    print(f"{'연구':<15}{'유전형':<12}{'명':>4}  {'AS':>5}  {'APA (보수적 범위)':<26} AS 포함  경계 포함")
    for r in sorted(re_rows, key=lambda x: x["diplotype"]):
        al = L.parse_diplotype(r["diplotype"])
        pt, lo, hi = dip_interval(al, ci)
        as_ = float(r["cpic_as"])
        as_in = lo <= as_ <= hi
        b = min(BOUNDS, key=lambda x: abs(pt - x))
        b_in = lo <= b <= hi
        (fragile if (as_in or b_in) else robust).append(r)
        print(f"{r['study']:<15}{r['diplotype']:<12}{r['group_count']:>4}  {as_:>5}  "
              f"{pt} [{lo}–{hi}]".ljust(26) + f"  {'예' if as_in else '아니오':<8}{'예' if b_in else '아니오'}")

    print(f"\n   불확실성 안 (재분류가 유지되지 않을 수 있다): {len(fragile)}/{len(re_rows)}행")
    print(f"   불확실성 밖 (재분류가 유지된다): {len(robust)}/{len(re_rows)}행")
    if robust:
        print("   유지되는 행: " + ", ".join(f"{r['study']}/{r['diplotype']}({r['group_count']}명)" for r in robust))

    # 단일군 피험자 기준
    from collections import defaultdict
    bg = defaultdict(list)
    for r in rows:
        bg[r["group_pk"]].append(r)
    single = {v[0]["group_pk"] for v in bg.values() if len(v) == 1}
    sr = sum(int(r["group_count"]) for r in robust if r["group_pk"] in single)
    sf = sum(int(r["group_count"]) for r in fragile if r["group_pk"] in single)
    print(f"   단일군 피험자: 유지 {sr}명 / 불확실 {sf}명 (합 {sr+sf} = 재분류 단일군 피험자)")

    print("\n== 3. apa_nolimit(민감도 추정치)에서 방향이 뒤집히는 행")
    flip = []
    for r in rows:
        if r["parse_ok"] != "Y" or r["apa_nolimit_score"] == "":
            continue
        d = float(r["apa_nolimit_score"]) - float(r["cpic_as"])
        if d > 0:
            flip.append((r["diplotype"], round(d, 4)))
    agg = {}
    for d, v in flip:
        agg.setdefault((d, v), 0)
        agg[(d, v)] += 1
    print(f"   연속값이 CPIC보다 높아지는 행: {len(flip)}건")
    for (d, v), n in sorted(agg.items()):
        print(f"     {d:<12} +{v}  ({n}행)")
    print("   → 주 분석(apa_limited)의 '상승 0행'은 추정치 선택에 달려 있다.")


if __name__ == "__main__":
    main()
