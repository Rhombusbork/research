#!/usr/bin/env python3
"""S3 독립 검증: s3_assign.py의 집계 논리를 쓰지 않고 산출 TSV와 원자료에서 다시 센다.

s3_assign.py가 보고한 수치(83 / 64 / 699 / 17 / 141 …)를 그대로 믿지 않고,
s3_assignments.tsv와 PK-DB 원자료를 따로 읽어 재계산한 뒤 일치 여부를 출력한다.

사용 (워크트리 루트에서):
  PYTHONPATH=studies/02_cyp2d6_activity_system/work/scripts \
    /home/neojun6007/research/.venv/bin/python \
    studies/02_cyp2d6_activity_system/work/scripts/s3_verify.py
"""
import collections, csv, pathlib

W = pathlib.Path("studies/02_cyp2d6_activity_system/work")
ASSIGN = W / "results/2026-12-11_s3_reclassification/s3_assignments.tsv"
GENO = pathlib.Path("resources/lit-sweep/round2/pkdb_genotype_rows.tsv")

ok = []
fail = []


def check(label, got, want):
    (ok if got == want else fail).append(f"{label}: 보고 {want} / 재계산 {got}")


def main():
    rows = list(csv.DictReader(ASSIGN.open(), delimiter="\t"))

    # 0. 산출 TSV가 원자료와 같은 행 집합인가
    src = [r for r in csv.DictReader(GENO.open(encoding="utf-8", errors="replace"), delimiter="\t")
           if (r["measurement_type"] or "").lower() == "cyp2d6 genotype"]
    check("원자료 cyp2d6 genotype 행", len(rows), len(src))
    import s3_lib as _L
    def _pk(r):
        return _L.NESTED_GROUPS[r["group_pk"]][0] if r["group_pk"] in _L.NESTED_GROUPS else r["group_pk"]
    src_key = collections.Counter((r["study_name"], _pk(r), (r["choice"] or "").strip()) for r in src)
    out_key = collections.Counter((r["study"], r["group_pk"], r["diplotype"]) for r in rows)
    check("행 (연구,군,유전형) 다중집합 일치", out_key == src_key, True)

    # 1. 분모들
    usable = [r for r in rows if r["parse_ok"] == "Y" and r["cpic_cat_recomputed"] and r["apa_limited_cat"]]
    check("계산 가능한 행", len(usable), 83)

    by_group = collections.defaultdict(list)
    for r in rows:
        by_group[r["group_pk"]].append(r)
    single = [v[0] for v in by_group.values() if len(v) == 1]
    single_usable = [r for r in single if r in usable]
    check("군 전체", len(by_group), 66)
    check("단일 디플로타입 군(전체)", len(single), 59)
    check("단일 디플로타입 군(계산 가능)", len(single_usable), 58)
    check("단일군 피험자 합", sum(int(r["group_count"]) for r in single_usable), 657)

    # 혼합군 인원: 행마다 군 전체 인원이 적혀 있으므로 군당 1회만 세야 한다
    mixed = [v for v in by_group.values() if len(v) > 1]
    check("혼합군 수", len(mixed), 7)
    check("혼합군 인원(군당 1회)", sum(int(v[0]["group_count"]) for v in mixed), 91)
    for v in mixed:  # 같은 군의 행들이 같은 group_count를 갖는지 (중복 계산 위험 확인)
        if len({r["group_count"] for r in v}) != 1:
            fail.append(f"혼합군 {v[0]['group_pk']}의 group_count가 행마다 다르다: "
                        f"{sorted({r['group_count'] for r in v})}")

    # 2. 재분류 수를 범주에서 직접 다시 센다
    re_rows = [r for r in usable if r["cpic_cat_recomputed"] != r["apa_limited_cat"]]
    check("재분류 행", len(re_rows), 17)
    check("재분류 단일군", sum(1 for r in single_usable if r["cpic_cat_recomputed"] != r["apa_limited_cat"]), 12)
    check("재분류 단일군 피험자",
          sum(int(r["group_count"]) for r in single_usable
              if r["cpic_cat_recomputed"] != r["apa_limited_cat"]), 145)

    # 3. 방향: 상승이 정말 0인가 (범주 순서와 연속값 둘 다로)
    order = {"PM": 0, "IM": 1, "NM": 2, "UM": 3}
    up = [r for r in usable if order[r["apa_limited_cat"]] > order[r["cpic_cat_recomputed"]]]
    check("범주 상승 행", len(up), 0)
    pos = [r for r in rows if r["delta_apa_minus_as"] not in ("", None) and float(r["delta_apa_minus_as"]) > 0]
    check("연속값 상승 행", len(pos), 0)
    check("NM->IM", sum(1 for r in re_rows if (r["cpic_cat_recomputed"], r["apa_limited_cat"]) == ("NM", "IM")), 13)
    check("UM->NM", sum(1 for r in re_rows if (r["cpic_cat_recomputed"], r["apa_limited_cat"]) == ("UM", "NM")), 4)

    # 4. 경계 거리. 보고서는 경계 {1.25, 2.25}만 썼다.
    #    PM 경계(0)가 빠진 것이 타당한지: PM이 걸린 재분류가 있으면 빠뜨린 것이다.
    pm_involved = [r for r in re_rows if "PM" in (r["cpic_cat_recomputed"], r["apa_limited_cat"])]
    check("PM이 걸린 재분류 행 (0이면 PM 경계 생략이 무해)", len(pm_involved), 0)
    near = [r for r in re_rows
            if min(abs(float(r["apa_limited_score"]) - b) for b in (1.25, 2.25)) < 0.10]
    check("경계 0.10 이내 행", len(near), 8)
    check("경계 0.10 이내 단일군 피험자",
          sum(int(r["group_count"]) for r in near if r["group_pk"] in {s["group_pk"] for s in single_usable}), 135)

    # 5. CNV
    cnv = [r for r in rows if r["has_cnv"] == "Y"]
    check("복제 포함 행", len(cnv), 8)
    check("UM->NM 중 복제 행",
          sum(1 for r in re_rows if r["has_cnv"] == "Y" and r["cpic_cat_recomputed"] == "UM"), 4)

    # 6. 경계 규칙을 코드와 독립으로 다시 적용
    def cat(s):
        return "PM" if s == 0 else "IM" if s < 1.25 else "NM" if s <= 2.25 else "UM"
    bad = [r for r in usable if cat(float(r["cpic_as"])) != r["cpic_cat_recomputed"]
           or cat(float(r["apa_limited_score"])) != r["apa_limited_cat"]]
    check("경계 규칙 재적용 불일치", len(bad), 0)

    # 7. CPIC 자체 표현형(generesult)과 재계산 범주의 일치 — 경계 해석이 맞는지
    name = {"Poor Metabolizer": "PM", "Intermediate Metabolizer": "IM",
            "Normal Metabolizer": "NM", "Ultrarapid Metabolizer": "UM"}
    have = [r for r in rows if r["cpic_generesult"]]
    check("CPIC generesult 보유 행", len(have), 83)
    check("generesult vs 재계산 범주 불일치",
          sum(1 for r in have if name.get(r["cpic_generesult"]) != r["cpic_cat_recomputed"]), 0)

    # 8. APA 점수를 RULES §5 공식으로 독립 재계산 (복제 68.4%)
    import s3_lib as L
    apa = L.load_apa()
    diff = []
    for r in rows:
        if r["parse_ok"] != "Y" or r["apa_limited_score"] == "":
            continue
        al = L.parse_diplotype(r["diplotype"])
        tot = 0.0
        for a, tag in al:
            n = 1 if tag is None else 2          # 주 분석: x2도 xN도 복제 2개
            tot += apa[a]["apa_limited"] * (1 + 0.684 * (n - 1)) / 100
        if abs(round(tot, 4) - float(r["apa_limited_score"])) > 1e-9:
            diff.append(f"{r['diplotype']} 보고 {r['apa_limited_score']} / 재계산 {round(tot,4)}")
    check("APA 점수 독립 재계산 불일치", len(diff), 0)
    for d in diff[:5]:
        fail.append("  " + d)

    print(f"일치 {len(ok)}건")
    for s in ok:
        print("  OK  " + s)
    print(f"\n불일치 {len(fail)}건")
    for s in fail:
        print("  !!  " + s)


if __name__ == "__main__":
    main()
