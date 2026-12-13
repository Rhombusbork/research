#!/usr/bin/env python3
"""남은 것 7·8 — 표현형 층 릴리스에 **환자 가중**을 붙이고, 활성점수 변경의 정체를 찍는다.

7. `phenotype_all_releases.py`의 표는 **키 개수**다. 2026-06-17 RYR1 2,227건이 희귀 이배체형뿐인지
   사람 다수에게 닿는지 알 수 없다. 여기서 각 릴리스의 변경 이배체형에 인구 빈도를 붙인다
   (HWE, `patient_level_impact.py`와 같은 방식 — 두 측정이 같은 규칙을 쓰게 한다).
8. 2023-03-09 CYP2D6은 표현형 512건과 함께 **활성점수 775건**이 바뀌었다. 표현형보다 큰 수이므로
   그 날의 동인이 활성점수 재배정일 수 있다. 전이(옛 값 → 새 값)를 중복 없이 전부 찍는다.

입력: phenotype_release_changes.tsv (어느 릴리스를 볼지) + dip xlsx 캐시 (이미 받아 둔 것).
       네트워크는 빈도 조회에만 쓴다.

실행: .venv/bin/python -I -W ignore -u scripts/phenotype_release_impact.py \
        --changes results/2026-12-13_phenotype-all-releases/phenotype_release_changes.tsv \
        --cache data/dip_xlsx_all --out <결과폴더>
"""
import argparse, collections, csv, json, os, pathlib, re, sys, urllib.request

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from phenotype_all_releases import read_dip, api, bucket  # noqa: E402


def split_dip(d):
    parts = str(d).split("/")
    return (parts[0].strip(), parts[1].strip()) if len(parts) == 2 else None


def dip_freq(a, b, f):
    pa, pb = f.get(a), f.get(b)
    if pa is None or pb is None:
        return None
    return pa * pa if a == b else 2 * pa * pb


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--changes", required=True)
    ap.add_argument("--cache", required=True)
    ap.add_argument("--out", required=True)
    a = ap.parse_args()
    cache = pathlib.Path(a.cache); out = pathlib.Path(a.out); out.mkdir(parents=True, exist_ok=True)

    rows_in = [r for r in csv.DictReader(open(a.changes), delimiter="\t")]
    targets = [r for r in rows_in if int(r["pheno_changed"]) or int(r["as_changed"])]
    print(f"볼 릴리스 {len(targets)}개 (표현형 또는 활성점수가 바뀐 것)\n")

    fr = api("population_frequency_view?select=genesymbol,name,population_group,freq_weighted_avg")
    F = collections.defaultdict(dict)
    for r in fr:
        if r.get("freq_weighted_avg") is not None:
            F[(r["genesymbol"], r["population_group"])][str(r["name"]).strip()] = \
                float(r["freq_weighted_avg"])
    groups = sorted({g for _, g in F})
    print(f"집단 {len(groups)}개\n")

    impact, as_rows = [], []
    for t in targets:
        gene, d0, d1 = t["gene"], t["from_date"], t["to_date"]
        is_h = t["kind"] == "haplotype"
        o = read_dip(cache / d0 / f"{gene}.xlsx", gene, haplotype=is_h)
        n = read_dip(cache / d1 / f"{gene}.xlsx", gene, haplotype=is_h)
        both = set(o) & set(n)
        ph = sorted(k for k in both if o[k][0] != n[k][0])
        asc = sorted(k for k in both if o[k][1] != n[k][1])
        cov_missing = collections.Counter()
        mass = {}
        for grp in groups:
            f = F.get((gene, grp), {})
            s = 0.0
            for k in ph:
                sp = split_dip(k)
                if not sp:
                    continue
                v = dip_freq(sp[0], sp[1], f)
                if v is None:
                    cov_missing[grp] += 1
                    continue
                s += v
            mass[grp] = 100 * s
        sigma = {grp: sum(F.get((gene, grp), {}).values()) for grp in groups}
        rec = {"gene": gene, "to_date": d1, "n_pheno_changed": len(ph),
               "n_as_changed": len(asc), "n_both": len(both)}
        for grp in groups:
            rec[f"pct_{grp}"] = round(mass[grp], 4)
        rec["max_pct"] = round(max(mass.values()), 4) if mass else 0.0
        rec["sigma_p_min"] = round(min(sigma.values()), 3) if sigma else 0.0
        impact.append(rec)
        print(f"{d1}  {gene:<9} 표현형 {len(ph):>5} · 활성점수 {len(asc):>5} · "
              f"환자 비율 최대 {rec['max_pct']:7.3f}%  (Σp 최소 {rec['sigma_p_min']:.3f}"
              + (f", 빈도 없는 이배체형 {sum(cov_missing.values())}건)" if cov_missing else ")"))
        if mass and max(mass.values()) > 0:
            top = sorted(mass.items(), key=lambda kv: -kv[1])[:3]
            print("      " + " · ".join(f"{g}: {v:.3f}%" for g, v in top))
        # --- 8번: 활성점수 전이 전수 ---
        if asc:
            tr = collections.Counter((o[k][1], n[k][1]) for k in asc)
            ph_too = sum(1 for k in asc if o[k][0] != n[k][0])
            print(f"      활성점수 전이 {len(tr)}종 (그중 표현형도 같이 바뀐 이배체형 {ph_too}개):")
            for (x, y), c in sorted(tr.items(), key=lambda kv: -kv[1]):
                print(f"        {str(x):>8} -> {str(y):<8} {c:>6}개")
                as_rows.append({"gene": gene, "to_date": d1, "as_from": x, "as_to": y,
                                "n_diplotypes": c})
        print()

    p1 = out / "phenotype_release_patient_weight.tsv"
    with p1.open("w", newline="") as f:
        w = csv.DictWriter(f, delimiter="\t", fieldnames=list(impact[0].keys()))
        w.writeheader(); w.writerows(impact)
    print(f"표: {p1}")
    if as_rows:
        p2 = out / "activity_score_transitions.tsv"
        with p2.open("w", newline="") as f:
            w = csv.DictWriter(f, delimiter="\t", fieldnames=list(as_rows[0].keys()))
            w.writeheader(); w.writerows(as_rows)
        print(f"표: {p2}")

    print("\n== 요약: 환자 비율 10% 이상인 (릴리스 × 유전자)")
    big = [r for r in impact if r["max_pct"] >= 10]
    for r in sorted(big, key=lambda x: -x["max_pct"]):
        print(f"  {r['to_date']} {r['gene']:<9} 최대 {r['max_pct']:.3f}%")
    print(f"  → {len(big)}개 / {len(impact)}개" + ("" if big else " — 10%를 넘는 것이 없다"))
    print("\n주의: 이 비율은 **표현형 판정이 바뀐 환자**이지 처방 지시가 바뀐 환자가 아니다. "
          "표현형이 바뀌어도 권고 키가 같으면 지시는 그대로다(권고 층 측정이 따로 있는 이유).")
    return 0


if __name__ == "__main__":
    sys.exit(main())
