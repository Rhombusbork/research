#!/usr/bin/env python3
"""후보 C4 파일럿 2 — 답지 변화에 **인구 빈도 가중치**를 준다.

개수만으로는 임상적 크기를 모른다. 새로 추가된 대립유전자 487개와 재배정된 60개가
전부 희귀하면 환자에게 닿는 드리프트는 작다. CPIC `population_frequency_view`의
population_group별 freq_weighted_avg 로 가중한다.

보고하는 값: 집단별로
  p_add = 새로 추가된 대립유전자들의 빈도 합
  p_rea = 실질 재배정된 대립유전자들의 빈도 합
  그 대립유전자를 하나 이상 가질 기대 비율 = 1 - (1 - p)^2  (HWE 가정, 근사)

입력: cpic_version_events.tsv (cpic_version_diff.py 출력)
실행: .venv/bin/python studies/00_debates/work/scripts/cpic_drift_frequency_weight.py --out <results폴더>
"""
import argparse, collections, csv, json, pathlib, sys, urllib.request

CPIC = "https://api.cpicpgx.org/v1"
UA = {"User-Agent": "research-answer-key-audit/1.0"}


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


def main():
    ap = argparse.ArgumentParser(); ap.add_argument("--out", required=True)
    a = ap.parse_args()
    out = pathlib.Path(a.out)

    ev = list(csv.DictReader((out / "cpic_version_events.tsv").open(), delimiter="\t"))
    print(f"사건 {len(ev)}건 읽음: {dict(collections.Counter(e['kind'] for e in ev))}")

    # 표본 수와 범위를 함께 받는다 — 머리 숫자가 단일 연구에 기대고 있는지 보이게 한다
    # (검토 지적 13번: CLAUDE.md "수치는 표본 크기·조건과 함께 쓴다").
    freq = api("population_frequency_view?select=genesymbol,name,population_group,"
               "freq_weighted_avg,freq_min,freq_max,subjectcount")
    print(f"population_frequency_view {len(freq)}행")
    F, N = {}, {}
    for r in freq:
        v = r.get("freq_weighted_avg")
        if v is None:
            continue
        k = (r["genesymbol"], str(r["name"]).strip(), r["population_group"])
        F[k] = float(v)
        N[k] = (r.get("subjectcount"), r.get("freq_min"), r.get("freq_max"))
    groups = sorted({k[2] for k in F})
    print(f"집단 {len(groups)}개: {groups}\n")

    sets = {"추가": set(), "기능변경": set(), "강도변경": set()}
    for e in ev:
        if e["kind"] in sets:
            sets[e["kind"]].add((e["gene"], e["allele"].strip()))

    # 대립유전자 빈도는 **유전자 안에서** 1로 합쳐진다. 유전자가 다른 것을 한 덩어리로 더하면
    # p가 1을 넘는다(이전 판의 '보유 100%'가 그 artifact였다).
    # 유전자별로 보유 확률을 구한 뒤 유전자 간 독립을 가정해 합친다.
    genes = sorted({g for s_ in sets.values() for g, _ in s_})
    rows, table = [], {}
    for grp in groups:
        for kind in ("추가", "기능변경", "강도변경"):
            per_gene = {}
            for gene in genes:
                al = [x for gg, x in sets[kind] if gg == gene]
                pg = sum(F.get((gene, x, grp), 0.0) for x in al)
                if pg > 0:
                    per_gene[gene] = min(pg, 1.0)
            # 유전자 하나에서 해당 대립유전자를 하나 이상 가질 확률(HWE): 1-(1-p)^2
            none = 1.0
            for pg in per_gene.values():
                none *= (1 - pg) ** 2
            carrier = 1 - none
            top = sorted(per_gene.items(), key=lambda kv: -kv[1])[:3]
            table[(grp, kind)] = (carrier, per_gene, top)
            rows.append({"population_group": grp, "kind": kind,
                         "carrier_pct_any_gene": round(100 * carrier, 3),
                         "genes_with_freq": len(per_gene),
                         "top_genes": "; ".join(f"{g}:{v:.3f}" for g, v in top),
                         "alleles_total": len(sets[kind])})

    print(f"{'집단':<26}" + "".join(f"{k:>18}" for k in ("추가", "기능변경", "강도변경")))
    for grp in groups:
        cells = [f"{100*table[(grp,k)][0]:7.2f}%" for k in ("추가", "기능변경", "강도변경")]
        print(f"{grp:<26}" + "".join(f"{c:>18}" for c in cells))

    print("\n== 재배정 대립유전자별 기여와 표본 수 (p_allele >= 0.005인 것만)")
    print("  대립유전자 단위로 찍는다 — 집단 순위가 몇 개 연구에 기대는지 보이게 한다.")
    for grp in groups:
        hits = []
        for gene, al in sorted(sets["기능변경"]):
            v = F.get((gene, al, grp))
            if v and v >= 0.005:
                n, lo, hi = N.get((gene, al, grp), (None, None, None))
                hits.append(f"{gene} {al} freq={v:.4f} n={n} 범위={lo}~{hi}")
        if hits:
            print(f"  {grp}:")
            for h in hits:
                print(f"    {h}")

    print("\n== 유전자별 기여 (상위 3개, p = 그 유전자에서 영향받은 대립유전자 빈도 합)")
    for kind in ("추가", "기능변경", "강도변경"):
        print(f"  [{kind}]")
        for grp in groups:
            _, _, top = table[(grp, kind)]
            if top:
                print(f"    {grp:<26} " + ", ".join(f"{g} p={v:.3f}" for g, v in top))

    p = out / "cpic_drift_frequency_weight.tsv"
    with p.open("w", newline="") as f:
        w = csv.DictWriter(f, delimiter="\t", fieldnames=list(rows[0].keys()))
        w.writeheader(); w.writerows(rows)
    print(f"\n표: {p}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
