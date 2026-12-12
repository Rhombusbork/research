#!/usr/bin/env python3
"""S3: PK-DB CYP2D6 디플로타입에 CPIC 활성점수와 CEPAM APA를 적용하고 재분류를 센다.

규칙: results/2026-12-11_s3_reclassification/RULES.md (실행 전 고정)
사용 (워크트리 루트에서):
  /home/neojun6007/research/.venv/bin/python studies/02_cyp2d6_activity_system/work/scripts/s3_assign.py
출력: results/2026-12-11_s3_reclassification/s3_assignments.tsv (+ 표준출력을 s3_out.txt로 받는다)
"""
import collections, csv
import s3_lib as L

OUT = L.W / "results/2026-12-11_s3_reclassification"
COLS = ["study", "substrate", "group_pk", "group_count", "diplotype", "parse_ok", "has_cnv",
        "cpic_lookup_key", "cpic_as", "cpic_generesult", "cpic_cat_recomputed", "apa_limited_score", "apa_limited_cat",
        "apa_nolimit_score", "apa_nolimit_cat", "cpic_as_n3", "apa_limited_score_n3",
        "delta_apa_minus_as", "reclassified"]


def build():
    geno, cpic, apa = L.load_geno(), L.load_cpic(), L.load_apa()
    rows = []
    for g in geno:
        dip = (g["choice"] or "").strip()
        al = L.parse_diplotype(dip)
        r = {c: "" for c in COLS}
        pk, cnt = g["group_pk"], g["group_count"]
        if pk in L.NESTED_GROUPS:          # 중첩 보정 (s3_lib.NESTED_GROUPS)
            pk, cnt = L.NESTED_GROUPS[pk][0], str(L.NESTED_GROUPS[pk][1])
        r.update(study=g["study_name"], substrate=L.SUBSTRATE.get(g["study_name"], "?"),
                 group_pk=pk, group_count=cnt, diplotype=dip,
                 parse_ok="Y" if al else "N", has_cnv="Y" if al and any(t for _, t in al) else "N")
        if al:
            r["cpic_lookup_key"] = L.cpic_key(al, cpic, 2) or ""
            as_, gr = L.cpic_score(al, cpic, 2)
            r["cpic_as"] = "" if as_ is None else as_
            r["cpic_generesult"] = gr or ""
            r["cpic_cat_recomputed"] = L.category(as_) or ""
            for col, pre in (("apa_limited", "apa_limited"), ("apa_nolimit", "apa_nolimit")):
                sc = L.apa_score(al, apa, col, 2)
                r[pre + "_score"] = "" if sc is None else sc
                r[pre + "_cat"] = L.category(sc) or ""
            as3, _ = L.cpic_score(al, cpic, 3)
            r["cpic_as_n3"] = "" if as3 is None else as3
            s3 = L.apa_score(al, apa, "apa_limited", 3)
            r["apa_limited_score_n3"] = "" if s3 is None else s3
            if as_ is not None and r["apa_limited_score"] != "":
                r["delta_apa_minus_as"] = round(r["apa_limited_score"] - as_, 4)
            c1, c2 = r["cpic_cat_recomputed"], r["apa_limited_cat"]
            if c1 and c2:
                r["reclassified"] = "Y" if c1 != c2 else "N"
        rows.append(r)
    return rows


def pct(a, b):
    return f"{100*a/b:.1f}%" if b else "n/a"


def report(rows):
    print(f"행 {len(rows)}개 / 연구 {len({r['study'] for r in rows})}개\n")

    bad = [r for r in rows if r["parse_ok"] == "N"]
    print(f"== 파싱 실패 {len(bad)}건 (RULES §3)")
    for r in bad:
        print(f"   {r['study']:<15} {r['diplotype']}  (군 {r['group_pk']}, {r['group_count']}명)")

    no_as = [r for r in rows if r["parse_ok"] == "Y" and r["cpic_as"] == ""]
    no_apa = [r for r in rows if r["parse_ok"] == "Y" and r["apa_limited_score"] == ""]
    print(f"\n== CPIC 표에 없는 디플로타입 {len(no_as)}건" +
          (": " + ", ".join(f"{r['study']}/{r['diplotype']}" for r in no_as) if no_as else ""))
    print(f"== APA 없는 대립유전자 포함 {len(no_apa)}건" +
          (": " + ", ".join(f"{r['study']}/{r['diplotype']}" for r in no_apa) if no_apa else ""))

    # 경계 해석 확인: 다시 계산한 범주와 CPIC generesult 비교
    chk = [r for r in rows if r["cpic_generesult"]]
    mism = [r for r in chk if L.CPIC_CAT.get(r["cpic_generesult"]) != r["cpic_cat_recomputed"]]
    print(f"\n== 경계 검사: CPIC generesult와 재계산 범주 불일치 {len(mism)}/{len(chk)}건 (RULES §6)")
    for r in mism[:10]:
        print(f"   {r['diplotype']:<12} AS={r['cpic_as']} CPIC={r['cpic_generesult']} 재계산={r['cpic_cat_recomputed']}")

    # 혼합군
    by_group = collections.defaultdict(list)
    for r in rows:
        by_group[r["group_pk"]].append(r)
    mixed = {k: v for k, v in by_group.items() if len(v) > 1}
    mixed_n = sum(int(v[0]["group_count"]) for v in mixed.values())
    single = [v[0] for v in by_group.values() if len(v) == 1]
    print(f"\n== 단위 (RULES §2)")
    print(f"   군 {len(by_group)}개 = 단일 디플로타입 {len(single)} + 혼합 {len(mixed)}({mixed_n}명)")
    print(f"   혼합군: " + ", ".join(f"{v[0]['study']}/{k}({len(v)}종)" for k, v in mixed.items()))

    print(f"\n== 기질별 재고 (행 / 군 / 피험자). 피험자는 군당 1회만 센다")
    sub_rows = collections.Counter()
    sub_groups = collections.defaultdict(set)
    sub_subj = collections.defaultdict(int)
    sub_dip = collections.defaultdict(set)
    seen_pk = set()
    for r in rows:
        sb = r["substrate"]
        sub_rows[sb] += 1
        sub_groups[sb].add(r["group_pk"])
        sub_dip[sb].add(r["diplotype"])
        if r["group_pk"] not in seen_pk:
            seen_pk.add(r["group_pk"])
            sub_subj[sb] += int(r["group_count"])
    print(f"   {'기질':<18}{'행':>5}{'군':>5}{'피험자':>7}{'고유 디플로타입':>14}")
    for sb in ("dextromethorphan", "metoprolol", "codeine"):
        print(f"   {sb:<18}{sub_rows[sb]:>5}{len(sub_groups[sb]):>5}{sub_subj[sb]:>7}{len(sub_dip[sb]):>14}")
    print(f"   {'합':<18}{sum(sub_rows.values()):>5}{sum(len(v) for v in sub_groups.values()):>5}"
          f"{sum(sub_subj.values()):>7}{len({r['diplotype'] for r in rows}):>14}")

    usable = [r for r in rows if r["reclassified"] in ("Y", "N")]
    us_single = [r for r in single if r["reclassified"] in ("Y", "N")]
    subj = sum(int(r["group_count"]) for r in us_single)
    subj_re = sum(int(r["group_count"]) for r in us_single if r["reclassified"] == "Y")
    print(f"\n== 재분류율 (주 분석: apa_limited, xN=2)")
    print(f"   행      {sum(1 for r in usable if r['reclassified']=='Y')}/{len(usable)} "
          f"= {pct(sum(1 for r in usable if r['reclassified']=='Y'), len(usable))}")
    print(f"   단일군  {sum(1 for r in us_single if r['reclassified']=='Y')}/{len(us_single)} "
          f"= {pct(sum(1 for r in us_single if r['reclassified']=='Y'), len(us_single))}")
    print(f"   피험자  {subj_re}/{subj} = {pct(subj_re, subj)}")

    print(f"\n== 기질별 (행 기준)")
    for sub in ("dextromethorphan", "metoprolol", "codeine"):
        s = [r for r in usable if r["substrate"] == sub]
        y = sum(1 for r in s if r["reclassified"] == "Y")
        print(f"   {sub:<18} {y}/{len(s)} = {pct(y, len(s))}")

    print(f"\n== 방향표 (CPIC 범주 -> APA 범주, 행 수)")
    order = ["PM", "IM", "NM", "UM"]
    tab = collections.Counter((r["cpic_cat_recomputed"], r["apa_limited_cat"]) for r in usable)
    print("        " + "".join(f"{o:>6}" for o in order))
    for a in order:
        print(f"   {a:<5}" + "".join(f"{tab.get((a,b),0):>6}" for b in order))

    re_rows = [r for r in usable if r["reclassified"] == "Y"]
    print(f"\n== 재분류된 행 {len(re_rows)}건의 내역")
    for r in sorted(re_rows, key=lambda x: (x["cpic_cat_recomputed"], x["diplotype"])):
        print(f"   {r['study']:<15} {r['diplotype']:<12} {r['group_count']:>3}명  "
              f"AS={r['cpic_as']}({r['cpic_cat_recomputed']}) -> APA={r['apa_limited_score']}({r['apa_limited_cat']})"
              f"{'  [CNV]' if r['has_cnv']=='Y' else ''}")
    # 경계 취약성: 재분류가 경계선을 간신히 넘은 것인지 (사후 추가 지표, RULES에 없던 것)
    # 피험자 수는 단일 디플로타입 군만 센다 (혼합군은 행마다 군 전체 인원이 적혀 있어 중복된다)
    single_pks = {v[0]["group_pk"] for v in by_group.values() if len(v) == 1}
    print("   경계와의 거리 (APA 점수에서 가장 가까운 경계까지. 이 표본에서는 8행 모두 "
          "최근접 경계 = 실제 넘은 경계다):")
    for lim, lab in ((0.05, "<0.05"), (0.1, "<0.10"), (0.25, "<0.25")):
        n = 0
        subj_l = 0
        for r in re_rows:
            sc = float(r["apa_limited_score"])
            d = min(abs(sc - b) for b in (1.25, 2.25))
            if d < lim:
                n += 1
                if r["group_pk"] in single_pks:
                    subj_l += int(r["group_count"])
        print(f"     {lab}: {n}/{len(re_rows)}행, 단일군 피험자 {subj_l}명")
    cnv_re = sum(1 for r in re_rows if r["has_cnv"] == "Y")
    print(f"   그중 복제 포함 {cnv_re}건, UM->NM {sum(1 for r in re_rows if r['cpic_cat_recomputed']=='UM')}건")
    al_cnt = collections.Counter()
    for r in re_rows:
        for a, _ in (L.parse_diplotype(r["diplotype"]) or []):
            al_cnt[a] += 1
    print("   재분류 행에 등장한 대립유전자: " +
          " ".join(f"{a}×{n}" for a, n in al_cnt.most_common()))

    keep = [r for r in usable if r["reclassified"] == "N"]
    nearN = [r for r in keep if min(abs(float(r["apa_limited_score"]) - b) for b in (1.25, 2.25)) < 0.05]
    print(f"   (대칭 확인) 재분류되지 **않은** {len(keep)}행 중 경계 0.05 이내: {len(nearN)}행"
          + (" — " + " ".join(sorted({r["diplotype"] for r in nearN})) if nearN else ""))

    print(f"\n== 복제(CNV) 포함 행 {sum(1 for r in rows if r['has_cnv']=='Y')}건 (RULES §7-4)")
    for r in [r for r in rows if r["has_cnv"] == "Y"]:
        print(f"   {r['study']:<13} {r['diplotype']:<12} AS={r['cpic_as']}({r['cpic_cat_recomputed']}) "
              f"APA={r['apa_limited_score']}({r['apa_limited_cat']}) "
              f"| N>=3: AS={r['cpic_as_n3']} APA={r['apa_limited_score_n3']}")

    print(f"\n== 민감도 (RULES §7-5)")
    for col, lab in (("apa_nolimit_cat", "apa_nolimit"),):
        s = [r for r in rows if r["cpic_cat_recomputed"] and r[col]]
        y = sum(1 for r in s if r["cpic_cat_recomputed"] != r[col])
        print(f"   {lab:<12} 행 재분류 {y}/{len(s)} = {pct(y, len(s))}")
    cnv = [r for r in rows if r["has_cnv"] == "Y" and r["cpic_as_n3"] != "" and r["apa_limited_score_n3"] != ""]
    y = sum(1 for r in cnv if L.category(float(r["cpic_as_n3"])) != L.category(float(r["apa_limited_score_n3"])))
    print(f"   xN->N>=3     복제 행 재분류 {y}/{len(cnv)} = {pct(y, len(cnv))}")

    d = [r["delta_apa_minus_as"] for r in rows if r["delta_apa_minus_as"] != ""]
    print(f"\n== 연속값 차이 APA-AS (행 {len(d)}개): "
          f"중위 {sorted(d)[len(d)//2]:+.3f} / 최소 {min(d):+.3f} / 최대 {max(d):+.3f} / "
          f"음수 {sum(1 for x in d if x<0)}개, 0 {sum(1 for x in d if x==0)}개, 양수 {sum(1 for x in d if x>0)}개")
    try:
        from scipy.stats import spearmanr
        pairs = [(float(r["cpic_as"]), float(r["apa_limited_score"])) for r in rows
                 if r["cpic_as"] != "" and r["apa_limited_score"] != ""]
        rho, _ = spearmanr([a for a, _ in pairs], [b for _, b in pairs])
        print(f"   Spearman rho(AS, APA) = {rho:.3f} (행 {len(pairs)}개, 기술 통계·검정 없음)")
    except ImportError:
        print("   scipy 없음 — 순위상관 생략")


def main():
    OUT.mkdir(parents=True, exist_ok=True)
    rows = build()
    with (OUT / "s3_assignments.tsv").open("w", newline="") as f:
        w = csv.DictWriter(f, fieldnames=COLS, delimiter="\t")
        w.writeheader()
        w.writerows(rows)
    report(rows)


if __name__ == "__main__":
    main()
