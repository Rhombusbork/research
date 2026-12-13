#!/usr/bin/env python3
"""다음 단계 — **개체 수준 검증**. 조합 비율·빈도 가중을 사람 단위로 바꾼다.

지금까지의 수치는 둘 다 사람 단위가 아니다.
  · 조합 비율(11.54%)은 희귀 유전형을 흔한 유전형과 똑같이 한 건으로 센다.
  · 빈도 가중(citalopram 96.5%)은 **약물 하나당** 환자 비율이다. 한 사람이 여러 약물에서
    동시에 바뀌는지, 한 사람당 몇 개가 바뀌는지는 답하지 않는다.

선행연구가 보고한 값(Cung 2025: 143명 중 57%가 1개 이상 변경 · PREDICT 2021: 15,619명 중 21%)은
**사람 단위**다. 비교하려면 같은 단위가 있어야 한다. 여기서 둘을 한다.

(A) 몬테카를로: 집단별로 N명을 뽑아(유전자마다 대립유전자 2개를 빈도에서 독립 추출)
    각자를 2022 답지와 최신 답지에 통과시키고, **1개 이상 약물에서 권고등급이 바뀐 사람의 비율**과
    사람당 변경 약물 수 분포를 낸다.
(B) 해석해 대조: 같은 약물에 대해 HWE 유전형 빈도 합으로 구한 값(기존 방식)을 나란히 찍는다.
    (A)가 (B)에 수렴하면 기존 수치의 산술이 맞다는 뜻이고, 어긋나면 어디서 어긋나는지 본다.

(A)는 (B)가 못 주는 것을 준다 — **공변**. 한 사람이 CYP2C19 하나로 여러 SSRI에서 동시에 바뀌므로
"1개 이상" 비율은 약물별 최대값과 가까워야 한다. 그 점검도 출력한다.

가정(기존 한계와 같다): HWE · 유전자 간 독립 · CPIC 수록 빈도. Σp<1인 유전자는 나머지 질량을
`__unknown__` 대립유전자로 두고, 그 사람은 그 유전자에서 **판정 불가**로 센다(0%가 아니라 하한).

실행: .venv/bin/python -I -W ignore -u scripts/individual_level_validation.py \
        --rec-cache data/rec_xlsx_cache --dip-cache data/dip_xlsx_all \
        --out <결과폴더> [--n 50000] [--from 2022-01-28]
"""
import argparse, collections, csv, json, os, pathlib, random, re, sys, urllib.error, urllib.request

import openpyxl

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from cpic_recommendation_drift import read_rec, read_dip, api, fetch  # noqa: E402

UNK = "__unknown__"


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--rec-cache", required=True)
    ap.add_argument("--dip-cache", required=True)
    ap.add_argument("--out", required=True)
    ap.add_argument("--from", dest="d0", default="2022-01-28")
    ap.add_argument("--dip-to", default="2026-12-11")
    ap.add_argument("--n", type=int, default=50000)
    ap.add_argument("--seed", type=int, default=20261213)
    ap.add_argument("--exclude", nargs="*",
                    default=["citalopram", "escitalopram", "paroxetine", "fluvoxamine",
                             "sertraline", "venlafaxine", "vortioxetine"],
                    help="이 약물들을 뺀 값도 함께 낸다 — 2023-04-12 SSRI 사건의 몫을 보려는 것")
    ap.add_argument("--compare", default="results/2026-12-13_patient-impact/patient_impact_recommendation.tsv",
                    help="해석해(빈도 가중) 표 — 산술 대조용")
    a = ap.parse_args()
    recc = pathlib.Path(a.rec_cache); dipc = pathlib.Path(a.dip_cache)
    out = pathlib.Path(a.out); out.mkdir(parents=True, exist_ok=True)
    rng = random.Random(a.seed)
    excl = {x.lower() for x in (a.exclude or [])}

    # ---------- 빈도 ----------
    rows = api("population_frequency_view?select=genesymbol,name,population_group,"
               "freq_weighted_avg")
    F = collections.defaultdict(dict)
    for r in rows:
        v = r.get("freq_weighted_avg")
        if v is None:
            continue
        F[(r["genesymbol"], r["population_group"])][str(r["name"]).strip()] = float(v)
    groups = sorted({g for _, g in F})
    print(f"집단 {len(groups)}개: {groups}")

    # ---------- 권고표 두 판 ----------
    arts = [r for r in api("file_artifact?select=*") if r["type"] == "RECOMMENDATION"]
    pairs = {}
    for art in sorted(arts, key=lambda r: r["filename"]):
        drug = art["filename"].replace(" recommendation.xlsx", "")
        cur = re.search(r"/report/(\d{4}-\d{2}-\d{2})/", art["url"]).group(1)
        tabs = {}
        for dd in (a.d0, cur):
            dest = recc / dd / art["filename"].replace(" ", "_")
            ok, _ = fetch(art["url"].replace(f"/report/{cur}/", f"/report/{dd}/"), dest)
            if not ok:
                tabs[dd] = None; continue
            try:
                tabs[dd] = read_rec(dest)
            except Exception:
                tabs[dd] = None
        if tabs.get(a.d0) and tabs.get(cur):
            (om, og), (nm, ng) = tabs[a.d0], tabs[cur]
            pairs[drug] = (om, nm, ng)
    print(f"두 판이 모두 있는 약물 {len(pairs)}개")

    # ---------- 이배체형표 두 판 ----------
    dip = {}
    for gene_dir in sorted({p.name for p in (dipc / a.d0).glob("*.xlsx")} &
                           {p.name for p in (dipc / a.dip_to).glob("*.xlsx")}):
        gene = gene_dir[:-5]
        try:
            o = read_dip(dipc / a.d0 / gene_dir, gene)
            n = read_dip(dipc / a.dip_to / gene_dir, gene)
        except Exception:
            continue
        if o and n:
            dip[gene] = (o, n)
    print(f"두 판이 모두 있는 유전자 {len(dip)}개: {sorted(dip)}")

    # 이배체형 키를 대립유전자쌍으로 역색인 (표기 순서가 달라도 맞도록 정렬쌍으로)
    dip_by_pair = {}
    for gene, (o, n) in dip.items():
        idx = {}
        for tab, which in ((o, 0), (n, 1)):
            for dkey, val in tab.items():
                parts = [x.strip() for x in dkey.split("/")]
                if len(parts) != 2:
                    continue
                k = tuple(sorted(parts))
                idx.setdefault(k, [None, None])[which] = val
        dip_by_pair[gene] = idx

    # ---------- 평가할 (약물, 시트) : 유전자 전부에 빈도·이배체형표가 있는 것 ----------
    targets = []
    for drug, (om, nm, genes) in pairs.items():
        if not genes or any(g not in dip for g in genes):
            continue
        sheets = sorted({s for s, _ in om} & {s for s, _ in nm})
        for sh in sheets:
            targets.append((drug, sh, genes))
    print(f"평가 대상 (약물×적응증) {len(targets)}개 · "
          f"유전자 {sorted({g for _, _, gs in targets for g in gs})}\n")

    def rec_of(tab, sheet, phs, ases):
        """표현형만 쓰는 키와 표현형+활성점수 키를 차례로 시도한다."""
        k1 = (sheet, tuple(phs))
        if k1 in tab:
            return tab[k1]
        k2 = (sheet, tuple(phs) + tuple(ases))
        return tab.get(k2)

    # ---------- 몬테카를로 ----------
    summary, per_drug_rows = [], []
    dist_rows = []
    for grp in groups:
        # 유전자별 추출 분포
        draw = {}
        for gene in sorted({g for _, _, gs in targets for g in gs}):
            f = dict(F.get((gene, grp), {}))
            s = sum(f.values())
            if s <= 0:
                draw[gene] = None; continue
            if s < 1.0:
                f[UNK] = 1.0 - s
            names = list(f); weights = [f[x] for x in names]
            draw[gene] = (names, weights)
        if any(v is None for v in draw.values()):
            missing = [g for g, v in draw.items() if v is None]
            print(f"[{grp}] 빈도 없는 유전자 {missing} — 그 유전자를 쓰는 약물은 제외하고 돈다")

        n_changed_any = n_changed_excl = 0
        cnt_dist = collections.Counter()
        per_drug = collections.Counter()
        per_drug_eval = collections.Counter()
        per_drug_all = collections.Counter()
        n_eff = 0
        # 같은 유전형 조합은 같은 답을 준다 — 서명으로 메모해 반복 계산을 없앤다
        memo = {}
        genes_used = sorted(draw)
        for _ in range(a.n):
            # 한 사람의 유전형
            geno, sig = {}, []
            for gene in genes_used:
                dw = draw[gene]
                if dw is None:
                    geno[gene] = None; sig.append((gene, None)); continue
                al = rng.choices(dw[0], weights=dw[1], k=2)
                if UNK in al:
                    geno[gene] = None; sig.append((gene, None)); continue
                pair = tuple(sorted(al))
                v = dip_by_pair.get(gene, {}).get(pair)
                geno[gene] = v if v and v[0] and v[1] else None
                sig.append((gene, pair if geno[gene] else None))
            n_eff += 1
            key = tuple(sig)
            hit = memo.get(key)
            if hit is None:
                ev, ch = [], []
                for drug, sheet, genes in targets:
                    if any(geno.get(g) is None for g in genes):
                        continue
                    phs_o = [geno[g][0][0] for g in genes]
                    as_o = [geno[g][0][1] for g in genes]
                    phs_n = [geno[g][1][0] for g in genes]
                    as_n = [geno[g][1][1] for g in genes]
                    om, nm, _ = pairs[drug]
                    ro = rec_of(om, sheet, phs_o, as_o)
                    rn = rec_of(nm, sheet, phs_n, as_n)
                    if ro is None or rn is None:
                        continue
                    ev.append((drug, sheet))
                    if ro[1] != rn[1]:      # 권고등급 변경 (엄격 기준)
                        ch.append((drug, sheet))
                hit = (tuple(ev), tuple(ch))
                memo[key] = hit
            ev, ch = hit
            for t in ev:
                per_drug_eval[t] += 1
            for t in ch:
                per_drug[t] += 1
            for t in targets:
                per_drug_all[(t[0], t[1])] += 1   # 분모를 전체 인구로 둔 경우
            k = len(ch)
            cnt_dist[k] += 1
            if k:
                n_changed_any += 1
            if any(t[0] not in excl for t in ch):
                n_changed_excl += 1
        pct_any = 100 * n_changed_any / n_eff
        pct_excl = 100 * n_changed_excl / n_eff
        mean_k = sum(k * c for k, c in cnt_dist.items()) / n_eff
        mx = max((100 * per_drug[t] / per_drug_eval[t]) for t in per_drug_eval
                 if per_drug_eval[t]) if per_drug_eval else 0.0
        summary.append({"population_group": grp, "n": n_eff,
                        "pct_ge1_class_changed": round(pct_any, 3),
                        "mean_drugs_changed": round(mean_k, 3),
                        "max_single_drug_pct": round(mx, 3),
                        "pct_ge1_excluding_ssri": round(pct_excl, 3)})
        print(f"[{grp:<14}] N={n_eff}  1개 이상 등급 변경 {pct_any:6.2f}%  "
              f"사람당 평균 {mean_k:5.2f}개  단일 약물 최대 {mx:6.2f}%  "
              f"SSRI 제외 {pct_excl:6.2f}%")
        for k in sorted(cnt_dist):
            dist_rows.append({"population_group": grp, "n_drugs_changed": k,
                              "n_people": cnt_dist[k],
                              "pct": round(100 * cnt_dist[k] / n_eff, 4)})
        for t in sorted(per_drug_eval):
            per_drug_rows.append({"population_group": grp, "drug": t[0], "sheet": t[1],
                                  "n_evaluated": per_drug_eval[t],
                                  "n_class_changed": per_drug[t],
                                  "pct": round(100 * per_drug[t] / per_drug_eval[t], 4),
                                  # 해석해(빈도 가중)는 분모가 **전체 인구**다. 판정 가능한 사람으로
                                  # 나눈 pct와 다르며, 그 차이가 paroxetine 3.54%p의 정체였다.
                                  "pct_of_all": round(100 * per_drug[t] / n_eff, 4),
                                  "evaluable_pct": round(100 * per_drug_eval[t] / n_eff, 4)})

    for name, rws in (("individual_summary.tsv", summary),
                      ("individual_distribution.tsv", dist_rows),
                      ("individual_per_drug.tsv", per_drug_rows)):
        p = out / name
        with p.open("w", newline="") as f:
            w = csv.DictWriter(f, delimiter="\t", fieldnames=list(rws[0].keys()))
            w.writeheader(); w.writerows(rws)
        print(f"표: {p}")

    # ---------- (B) 해석해와의 대조 ----------
    if a.compare and not pathlib.Path(a.compare).exists():
        sys.exit(f"--compare {a.compare} 가 없다 — 대조를 조용히 건너뛰지 않는다 (생략하려면 --compare '')")
    if a.compare:
        ana = {}
        with open(a.compare) as f:
            for r in csv.DictReader(f, delimiter="\t"):
                if r["drug"] == "drug":
                    continue
                try:
                    ana[(r["population_group"], r["drug"], r["sheet"])] = \
                        float(r["pct_patients_grade_changed"])
                except (ValueError, KeyError):
                    continue
        diffs = []
        for r in per_drug_rows:
            k = (r["population_group"], r["drug"], r["sheet"])
            if k in ana:
                diffs.append((abs(r["pct_of_all"] - ana[k]), r["pct_of_all"], ana[k], k))
        if diffs:
            import math
            se = 100 * math.sqrt(0.25 / a.n)      # n당 최악의 표준오차 (p=0.5)
            big = [d for d in diffs if d[0] > 3 * se]
            print(f"\n== (B) 해석해 대조: 짝지은 (집단×약물×적응증) {len(diffs)}개 · "
                  f"최악 표준오차 {se:.2f}%p · |차이| 중앙값 "
                  f"{sorted(d[0] for d in diffs)[len(diffs)//2]:.2f}%p · 최대 {max(d[0] for d in diffs):.2f}%p")
            print(f"   3·SE({3*se:.2f}%p)를 넘는 것 {len(big)}개"
                  + (" — 산술이 어긋나는 지점이다" if big else " → 산술 일치"))
            for d, mc, an, k in sorted(big, reverse=True)[:15]:
                print(f"     {k[0][:20]:<22}{k[1][:22]:<24}{k[2][:18]:<20} "
                      f"MC {mc:6.2f}% vs 해석해 {an:6.2f}%  (차 {d:5.2f}%p)")
    else:
        print("\n== (B) 해석해 대조 생략 (--compare 미지정)")
    print("== 사람 단위 수치를 선행연구와 비교할 때: Cung 2025 는 143명·실제 검사 결과, "
          "PREDICT 2021 은 15,619명·단일 기관이다. 여기 값은 **모의 코호트**이고 "
          "CPIC 수록 빈도·HWE·유전자 독립 가정 위의 값이다.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
