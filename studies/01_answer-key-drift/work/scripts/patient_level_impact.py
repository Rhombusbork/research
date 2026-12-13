#!/usr/bin/env python3
"""답지 드리프트를 **환자 비율**로 바꾼다.

선별 단계의 수치는 "조합 중 몇 %"였다((유전형×약물×적응증) 161,814건 중 11.54%).
그 수는 희귀 유전형을 흔한 유전형과 똑같이 한 건으로 세므로 임상 크기를 과대/과소 평가한다.
여기서는 각 유전형에 **인구 빈도**를 붙여 "환자 몇 %"로 바꾼다.

방법:
  대립유전자 빈도 p_a (CPIC `population_frequency_view`, population_group별 freq_weighted_avg)
  → Hardy-Weinberg로 유전형 빈도: f(a/a)=p_a^2, f(a/b)=2 p_a p_b
  → 판정이 바뀐 유전형들의 빈도 합 = 그 변화에 해당하는 환자 비율

보고:
  ① 표현형 판정이 바뀐 환자 비율 (유전자 × 집단)
  ② 처방 지시가 바뀐 환자 비율 (약물 × 적응증 × 집단), 넓은 기준과 엄격 기준(권고등급 변경)
  ③ 커버리지 진단: 유전자별 Σp와, 빈도가 붙은 유전형이 차지하는 질량.
     Σp가 1에서 멀면 그 집단·유전자의 수치는 **하한**이다.

입력(선별 단계 산출물): cpic_phenotype_drift_pilot.tsv, cpic_recommendation_drift_B.tsv,
                      cpic_recommendation_transitions.tsv
실행: .venv/bin/python studies/01_answer-key-drift/work/scripts/patient_level_impact.py \
        --in <선별 결과 폴더> --out <결과 폴더>
"""
import argparse, collections, csv, json, pathlib, re, sys, urllib.request

CPIC = "https://api.cpicpgx.org/v1"
UA = {"User-Agent": "research-answer-key-drift/1.0"}


def api(path, step=5000):
    out, off = [], 0
    sep = "&" if "?" in path else "?"
    while True:
        url = f"{CPIC}/{path}{sep}limit={step}&offset={off}"
        with urllib.request.urlopen(urllib.request.Request(url, headers=UA), timeout=120) as r:
            chunk = json.loads(r.read())
        out += chunk
        if len(chunk) < step:
            return out
        off += step


def split_dip(d):
    """'*1/*2' -> ('*1','*2'). 'c.46C>G/Reference' 처럼 슬래시가 하나인 것만 다룬다."""
    parts = str(d).split("/")
    if len(parts) != 2:
        return None
    return parts[0].strip(), parts[1].strip()


def dip_freq(a, b, f):
    """HWE. 빈도를 모르는 대립유전자가 하나라도 있으면 None(커버리지 밖)."""
    pa, pb = f.get(a), f.get(b)
    if pa is None or pb is None:
        return None
    return pa * pa if a == b else 2 * pa * pb


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--in", dest="src", required=True)
    ap.add_argument("--out", required=True)
    a = ap.parse_args()
    src = pathlib.Path(a.src); out = pathlib.Path(a.out); out.mkdir(parents=True, exist_ok=True)

    rows = api("population_frequency_view?select=genesymbol,name,population_group,"
               "freq_weighted_avg,subjectcount")
    F = collections.defaultdict(dict)      # (gene, group) -> {allele: freq}
    N = collections.defaultdict(dict)
    for r in rows:
        v = r.get("freq_weighted_avg")
        if v is None:
            continue
        F[(r["genesymbol"], r["population_group"])][str(r["name"]).strip()] = float(v)
        N[(r["genesymbol"], r["population_group"])][str(r["name"]).strip()] = r.get("subjectcount")
    groups = sorted({g for _, g in F})
    print(f"population_frequency_view {len(rows)}행 · 집단 {len(groups)}개\n")

    # ---------- ③ 커버리지 진단 먼저 ----------
    print("== 커버리지: 유전자별 대립유전자 빈도 합 Σp (1에서 멀면 그 수치는 하한)")
    genes = sorted({g for g, _ in F})
    print(f"{'유전자':<10}" + "".join(f"{g[:12]:>13}" for g in groups))
    cover = {}
    for gene in genes:
        cells = []
        for grp in groups:
            s = sum(F.get((gene, grp), {}).values())
            cover[(gene, grp)] = s
            cells.append(f"{s:13.3f}")
        print(f"{gene:<10}" + "".join(cells))

    # ---------- ① 표현형 판정이 바뀐 환자 비율 ----------
    ph = list(csv.DictReader((src / "cpic_phenotype_drift_pilot.tsv").open(), delimiter="\t"))
    print(f"\n== ① 표현형 판정이 바뀐 유전형 {len(ph)}개에 빈도를 붙인다")
    ph_rows, ph_mass = [], collections.defaultdict(float)
    ph_cov = collections.defaultdict(lambda: [0, 0])
    for r in ph:
        gene, d = r["gene"], r["diplotype"]
        sp = split_dip(d)
        if not sp:
            continue
        for grp in groups:
            f = F.get((gene, grp), {})
            v = dip_freq(sp[0], sp[1], f)
            ph_cov[(gene, grp)][1] += 1
            if v is None:
                continue
            ph_cov[(gene, grp)][0] += 1
            ph_mass[(gene, grp)] += v
    print(f"{'유전자':<10}" + "".join(f"{g[:12]:>13}" for g in groups))
    for gene in sorted({r["gene"] for r in ph}):
        cells = []
        for grp in groups:
            m = ph_mass.get((gene, grp), 0.0)
            cells.append(f"{100*m:12.2f}%")
        print(f"{gene:<10}" + "".join(cells))
        for grp in groups:
            got, tot = ph_cov[(gene, grp)]
            ph_rows.append({"gene": gene, "population_group": grp,
                            "pct_patients_phenotype_changed": round(100 * ph_mass.get((gene, grp), 0.0), 4),
                            "diplotypes_with_freq": got, "diplotypes_total": tot,
                            "allele_freq_sum": round(cover.get((gene, grp), 0.0), 4)})

    # ---------- ② 처방 지시가 바뀐 환자 비율 ----------
    tr = {r["transition_id"]: r for r in
          csv.DictReader((src / "cpic_recommendation_transitions.tsv").open(), delimiter="\t")}
    rb = list(csv.DictReader((src / "cpic_recommendation_drift_B.tsv").open(), delimiter="\t"))
    print(f"\n== ② 처방 지시가 바뀐 (유전형×약물×적응증) {len(rb)}건에 빈도를 붙인다")
    mass = collections.defaultdict(float)        # (drug, sheet, grp) -> 넓은 기준
    mass_s = collections.defaultdict(float)      # 엄격(권고등급 변경)
    seen = collections.defaultdict(set)
    for r in rb:
        gene, d = r["gene"], r["diplotype"]
        sp = split_dip(d)
        if not sp:
            continue
        strict = tr.get(r["transition_id"], {}).get("class_changed") == "Y"
        for grp in groups:
            v = dip_freq(sp[0], sp[1], F.get((gene, grp), {}))
            if v is None:
                continue
            key = (r["drug"], r["sheet"], grp)
            if d in seen[key]:
                continue
            seen[key].add(d)
            mass[key] += v
            if strict:
                mass_s[key] += v

    combos = sorted({(k[0], k[1]) for k in mass})
    print(f"{'약물':<20}{'적응증':<22}" + "".join(f"{g[:10]:>11}" for g in groups))
    rec_rows = []
    for drug, sheet in combos:
        cells = []
        for grp in groups:
            cells.append(f"{100*mass.get((drug, sheet, grp), 0.0):10.2f}%")
            rec_rows.append({"drug": drug, "sheet": sheet, "population_group": grp,
                             "pct_patients_instruction_changed": round(100 * mass.get((drug, sheet, grp), 0.0), 4),
                             "pct_patients_grade_changed": round(100 * mass_s.get((drug, sheet, grp), 0.0), 4)})
        print(f"{drug[:20]:<20}{sheet[:22]:<22}" + "".join(cells))

    # 머리 숫자는 **엄격 기준**(CPIC 권고등급이 바뀐 경우)으로 쓴다.
    # 넓은 기준에는 뜻이 같은 문구 손질이 섞인다 — simvastatin이 그 예다
    # (넓게 100%, 엄격 0.05%. 다수인 normal function 환자에게 간 변화는
    #  "adjust doses of simvastatin" -> "adjust doses" 뿐이다).
    print("\n== 약물별 '권고등급이 바뀐 환자 비율' (엄격 기준). 넓은 기준은 괄호 안")
    print(f"{'약물':<16}{'적응증':<22}" + "".join(f"{g[:9]:>18}" for g in groups))
    for drug, sheet in combos:
        cells = []
        for grp in groups:
            b = 100 * mass.get((drug, sheet, grp), 0.0)
            t = 100 * mass_s.get((drug, sheet, grp), 0.0)
            cells.append(f"{t:7.2f}% ({b:5.1f}%)")
        print(f"{drug[:16]:<16}{sheet[:22]:<22}" + "".join(f"{c:>18}" for c in cells))

    print("\n== 요약: 집단별 분포 (약물×적응증 조합 기준)")
    print(f"{'집단':<26}{'엄격 중앙값':>11}{'엄격 최대':>10}{'엄격≥10%':>10}"
          f"{'넓게 중앙값':>12}{'넓게≥10%':>10}")
    summ = []
    for grp in groups:
        vs = sorted(100 * mass.get((d_, s_, grp), 0.0) for d_, s_ in combos)
        ss = sorted(100 * mass_s.get((d_, s_, grp), 0.0) for d_, s_ in combos)
        if not vs:
            continue
        row = dict(population_group=grp,
                   strict_median=round(ss[len(ss)//2], 3), strict_max=round(ss[-1], 3),
                   strict_ge10=sum(1 for v in ss if v >= 10),
                   broad_median=round(vs[len(vs)//2], 3), broad_ge10=sum(1 for v in vs if v >= 10),
                   n_combos=len(vs))
        summ.append(row)
        print(f"{grp:<26}{row['strict_median']:10.2f}%{row['strict_max']:9.2f}%"
              f"{row['strict_ge10']:>10}{row['broad_median']:11.2f}%{row['broad_ge10']:>10}")
    with (out / "patient_impact_summary.tsv").open("w", newline="") as f:
        w = csv.DictWriter(f, delimiter="\t", fieldnames=list(summ[0].keys()))
        w.writeheader(); w.writerows(summ)

    for name, rws in (("patient_impact_phenotype.tsv", ph_rows),
                      ("patient_impact_recommendation.tsv", rec_rows)):
        p = out / name
        with p.open("w", newline="") as f:
            w = csv.DictWriter(f, delimiter="\t", fieldnames=list(rws[0].keys()))
            w.writeheader(); w.writerows(rws)
        print(f"표: {p}")
    print("\n주의: Σp가 1보다 작은 유전자·집단에서는 빈도를 모르는 대립유전자를 0으로 센 것이므로 **하한**이다.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
