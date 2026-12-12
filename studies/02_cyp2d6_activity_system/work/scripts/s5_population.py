#!/usr/bin/env python3
"""S5: 체계를 바꿀 때 인구집단별 표현형 재분류율을 빈도에서 추정한다.

규칙은 results/2026-12-12_s5_population/RULES.md에 실행 전에 고정했다.

사용 (워크트리 루트에서):
  PYTHONPATH=studies/02_cyp2d6_activity_system/work/scripts \
    /home/neojun6007/research/.venv/bin/python \
    studies/02_cyp2d6_activity_system/work/scripts/s5_population.py
출력: results/2026-12-12_s5_population/{s5_population.tsv, s5_out.txt}, figs/s5_*.png
"""
import collections, csv, pathlib, re
import s3_lib as L

W = pathlib.Path("studies/02_cyp2d6_activity_system/work")
OUT = W / "results/2026-12-12_s5_population"
FIGS = W / "figs"
COV_MIN = 0.80                      # RULES §2 — 결과 보기 전 고정


def load_freq(col="freq_weighted_avg"):
    """인종집단 → ({대립유전자: 빈도}, 피험자 수).

    **CPIC가 집계한 값을 그대로 쓴다**(`/population_frequency_view`). 집단마다 합이 1.0이다.
    직접 평균하면 대립유전자마다 평균에 들어간 연구 집합이 달라 합이 1.15~1.38이 된다(검토 지적).
    """
    out, n = collections.defaultdict(dict), {}
    with (W / "data/cpic_cyp2d6_frequency.tsv").open(encoding="utf-8", errors="replace") as f:
        for r in csv.DictReader(f, delimiter="\t"):
            fr, g = L.num(r[col]), (r["population_group"] or "").strip()
            if fr is None or not g:
                continue
            out[g][r["allele"]] = fr
            n[g] = int(L.num(r["subjectcount"]) or 0)
    return dict(out), n


def phenotypes(freq, apa, av, col):
    """재정규화된 빈도에서 HWE 디플로타입 분포를 만들고 두 체계의 범주를 매긴다.

    반환: (재분류 질량, 방향표, 대립유전자별 기여, coverage)
    """
    # 복제 표기(`*1x2`·`*2x≥3`)는 **CPIC 쪽에는 활성값이 있고 CEPAM 쪽에 없다**(검토 정정).
    # CPIC는 `≥3.0` 꼴 문자열이 섞여 있어 s3_lib.num_ge로 하한을 읽는다.
    # CEPAM은 S3 §5 규칙으로 기본 대립유전자에서 만든다 — 추가 복제가 첫 복제의 68.4%.
    def cpic_value(name):
        """CPIC 활성값. 복제 표기는 표에 값이 있고(`*1x2`=2.0 등) `≥3.0` 꼴은 하한을 쓴다."""
        v = av.get(name)
        if v is not None:
            return v
        m = re.match(r"^(\*\d+)x(?:(\d+)|\u2265(\d+))$", name)
        if m and av.get(m.group(1)) is not None:      # 표에 없을 때만 기본값×복제수
            return av[m.group(1)] * int(m.group(2) or m.group(3))
        return None

    def cepam_value(name):
        """CEPAM APA. 복제 표기는 CEPAM 표에 없으므로 S3 §5 규칙으로 만든다."""
        if name in apa and apa[name].get(col) is not None:
            return apa[name][col]
        m = re.match(r"^(\*\d+)x(?:(\d+)|\u2265(\d+))$", name)
        if m and m.group(1) in apa and apa[m.group(1)].get(col) is not None:
            n = int(m.group(2) or m.group(3))
            return apa[m.group(1)][col] * (1 + L.CNV_EXTRA[col] * (n - 1))
        return None

    scorable, usable, resolved = {}, {}, {}
    for a, p in freq.items():
        cv = cpic_value(a)
        if cv is None:                                 # CPIC도 못 매기면 분모에서 뺀다
            continue
        scorable[a] = p
        ev = cepam_value(a)
        if ev is not None:
            usable[a] = p
            resolved[a] = (cv, ev)
    tot = sum(scorable.values())
    if tot <= 0 or not usable:
        return None
    cov = sum(usable.values()) / tot
    norm = {a: p / sum(usable.values()) for a, p in usable.items()}
    alleles = sorted(norm)
    re_mass, table, contrib, ten = 0.0, collections.Counter(), collections.Counter(), 0.0
    for i, a in enumerate(alleles):
        for b in alleles[i:]:
            m = norm[a] * norm[b] * (1 if a == b else 2)
            if m <= 0:
                continue
            c_cpic = L.category(resolved[a][0] + resolved[b][0])
            c_apa = L.category((resolved[a][1] + resolved[b][1]) / 100)
            table[(c_cpic, c_apa)] += m
            if c_cpic != c_apa:
                re_mass += m
                if "*10" in (a, b) or a.startswith("*10x") or b.startswith("*10x"):
                    ten += m
                if a == b:            # 동형접합: 한 번만 더한다 (두 번 더하면 2배가 된다)
                    contrib[a] += m
                else:
                    contrib[a] += m / 2
                    contrib[b] += m / 2
    return re_mass, table, contrib, cov, ten


def run(freqs, nsub, apa, av, col, label):
    print(f"\n== {label}")
    rows, excluded = [], []
    for eth in sorted(freqs):
        res = phenotypes(freqs[eth], apa, av, col)
        if res is None:
            excluded.append((eth, 0.0))
            continue
        re_mass, table, contrib, cov, ten = res
        (rows if cov >= COV_MIN else excluded).append(
            (eth, cov, re_mass, table, contrib, ten) if cov >= COV_MIN else (eth, cov))
    print(f"   인구집단 {len(rows)}개 사용 · coverage < {COV_MIN} 로 제외 {len(excluded)}개")
    for eth, cov in excluded:
        print(f"      제외: {eth} (coverage {cov:.3f})")
    print(f"\n   {'인종집단':<34}{'N':>8}{'cover':>8}{'재분류':>9}{'*10 포함':>9}{'*10 제외':>9}{'하한':>9}")
    agg = collections.Counter()
    for eth, cov, re_mass, table, contrib, ten in sorted(rows, key=lambda x: -x[2]):
        # 하한: 버려진 질량(1-cov)이 전부 "재분류 안 됨"이라고 보면 재분류율은 cov배가 된다
        print(f"   {eth:<34}{nsub.get(eth,0):>8}{cov:>8.3f}{re_mass:>9.3f}{ten:>9.3f}"
              f"{re_mass - ten:>9.3f}{re_mass*cov:>9.3f}")
        for k, v in table.items():
            agg[k] += v
        rows_out.append(dict(estimate=col, ethnicity=eth, coverage=round(cov, 4),
                             n_subjects=nsub.get(eth, 0),
                             reclassified=round(re_mass, 4),
                             reclassified_star10=round(ten, 4),
                             reclassified_ex_star10=round(re_mass - ten, 4),
                             reclassified_lower=round(re_mass * cov, 4),
                             **{f"contrib_{a}": round(m, 4) for a, m in contrib.most_common(6)}))
    if rows:
        vals = [r[2] for r in rows]
        lo = min(rows, key=lambda x: x[2])
        hi = max(rows, key=lambda x: x[2])
        print(f"\n   범위 {min(vals):.3f} ({lo[0]}) ~ {max(vals):.3f} ({hi[0]})")

        order = ["PM", "IM", "NM", "UM"]
        tot = sum(agg.values())
        print(f"\n   방향표 (CPIC → CEPAM, 전체 집단 합의 비율)")
        print("        " + "".join(f"{o:>8}" for o in order))
        for a in order:
            print(f"   {a:<5}" + "".join(f"{agg.get((a,b),0)/tot:>8.3f}" for b in order))

        allc = collections.Counter()
        for *_, contrib, _t in rows:
            for a, m in contrib.items():
                allc[a] += m
        s = sum(allc.values())
        print(f"\n   대립유전자 기여 (재분류 질량의 비율, 집단 합산)")
        for a, m in allc.most_common(8):
            print(f"     {a:<8}{m/s:>8.3f}")
    return rows


rows_out = []


def figure(rows, col, nsub_g):
    try:
        import matplotlib
        matplotlib.use("Agg")
        import matplotlib.pyplot as plt
    except ImportError:
        print("\n(matplotlib 없음 — 그림 생략)")
        return
    FIGS.mkdir(parents=True, exist_ok=True)
    rs = sorted(rows, key=lambda x: x[2])
    names = [r[0] for r in rs]
    vals = [r[2] * 100 for r in rs]
    ten = [r[5] * 100 for r in rs]
    fig, ax = plt.subplots(figsize=(10, 0.42 * len(rs) + 2.6))
    ax.barh(names, vals, color="#5a7fb5", label="all alleles")
    ax.barh(names, ten, color="#c23", label="of which *10")
    for i, r in enumerate(rs):
        ax.text(vals[i] + 0.4, i, f"N={nsub_g.get(r[0],0):,}  cov {r[1]:.2f}",
                va="center", fontsize=7, color="#555")
    ax.set_xlabel("reclassified share of the HWE diplotype mass (%)")
    ax.set_title("S5: switching CPIC activity score -> CEPAM APA\n"
                 f"estimate = {col}; frequency-based HWE, {len(rs)} populations, coverage >= {COV_MIN}\n"
                 "no error bars: deterministic given the frequency table", fontsize=9)
    ax.legend(fontsize=8)
    ax.grid(axis="x", alpha=.3)
    fig.tight_layout()
    p = FIGS / f"s5_reclassification_{col}.png"
    fig.savefig(p, dpi=150)
    print(f"\n그림: {p}")


def main():
    OUT.mkdir(parents=True, exist_ok=True)
    freqs, nsub = load_freq()
    apa = L.load_apa()
    with (W / "data/cpic_cyp2d6_allele.tsv").open() as f:
        av = {r["name"]: L.num(r["activityvalue"]) for r in csv.DictReader(f, delimiter="\t")}
    n_apa = sum(1 for v in apa.values() if v.get("apa_limited") is not None)
    n_av = sum(1 for v in av.values() if v is not None)
    print(f"빈도표 인종집단 {len(freqs)}개 · CEPAM APA 보유 {n_apa}종 · CPIC 활성값 보유 {n_av}종 "
          f"· 둘 다 {len(set(a for a,v in apa.items() if v.get('apa_limited') is not None) & set(a for a,v in av.items() if v is not None))}종")
    print("   coverage = (CEPAM도 매길 수 있는 대립유전자의 빈도 질량) / (CPIC가 매길 수 있는 질량)")
    print("   빈도는 CPIC 집계(/population_frequency_view)이고 집단마다 합이 1.0이다")
    print("   '하한' = 버려진 질량(1-cover)을 전부 '재분류 안 됨'으로 둔 값")

    rows = run(freqs, nsub, apa, av, "apa_limited", "주 분석 (apa_limited)")
    run(freqs, nsub, apa, av, "apa_nolimit", "민감도 (apa_nolimit)")

    if rows_out:
        keys = sorted({k for r in rows_out for k in r})
        with (OUT / "s5_population.tsv").open("w", newline="") as f:
            w = csv.DictWriter(f, fieldnames=keys, delimiter="\t")
            w.writeheader()
            w.writerows(rows_out)
        print(f"\n표: {OUT / 's5_population.tsv'}")
    print("\n== [검토 2] `*10` APA를 S3의 95% CI 양끝으로 바꾸면 (CI 18.8–28.2, 점추정 23.2)")
    print("   `*1/*10`은 CPIC 1.25로 NM 경계에 정확히 올라앉아 있다 → APA≥25.0이면 NM(재분류 없음)")
    for v, lab in ((18.8, "CI 하한"), (23.2, "점추정"), (25.0, "경계"), (28.2, "CI 상한")):
        apa2 = {k: dict(x) for k, x in apa.items()}
        apa2["*10"]["apa_limited"] = v
        out = []
        for eth in ("East Asian", "Oceanian", "Central/South Asian", "European"):
            r = phenotypes(freqs[eth], apa2, av, "apa_limited")
            out.append(f"{eth.split('/')[0][:14]} {r[0]:.3f}")
        print(f"   APA(*10) = {v:<5} ({lab:<6}) → " + " · ".join(out))

    raw = W / "data/cpic_cyp2d6_frequency_raw.tsv"
    if raw.exists():
        print("\n== [검토 1] 연구(population id) 단위 집계로 바꾸면")
        acc = collections.defaultdict(lambda: collections.defaultdict(list))
        with raw.open(encoding="utf-8", errors="replace") as f:
            for r in csv.DictReader(f, delimiter="\t"):
                fr, eth = L.num(r["frequency"]), (r["ethnicity"] or "").strip()
                if fr is None or not eth:
                    continue
                acc[eth][r["population_id"]].append((r["allele"], fr,
                                                     L.num(r["subjectcount"]) or 1.0))
        alt = {}
        for eth, studies in acc.items():
            num, den = collections.Counter(), 0.0
            for pid, items in studies.items():
                tot = sum(f for _, f, _ in items)
                if not (0.9 <= tot <= 1.1):        # 연구 안에서 합이 1이 아니면 부분 보고다 → 제외
                    continue
                w = items[0][2]
                den += w
                for a, f_, _ in items:
                    num[a] += f_ * w
            if den:
                alt[eth] = {a: v / den for a, v in num.items()}
        print(f"   합이 1±0.1인 연구만 씀 · 집단 {len(alt)}개")
        print(f"   {'인종집단':<32}{'재분류':>9}{'*10 포함':>9}{'*10 제외':>9}   cover")
        cmp_rows = []
        for eth in sorted(alt, key=lambda e: -(phenotypes(alt[e], apa, av, "apa_limited") or [0])[0]):
            r = phenotypes(alt[eth], apa, av, "apa_limited")
            if not r:
                continue
            print(f"   {eth:<34}{r[0]:>9.3f}{r[4]:>9.3f}{r[0]-r[4]:>9.3f}  (cover {r[3]:.3f})")
            m = phenotypes(freqs[eth], apa, av, "apa_limited") if eth in freqs else None
            if m:
                cmp_rows.append((eth, m[0], r[0], m[0] - m[4], r[0] - r[4]))

        # 주 분석(CPIC 집계) 대비 변화. 판정의 방향이 집계 방식에 견디는지 보는 것이 목적이다
        print("\n   주 분석(CPIC 집계) 대비 — 집계 방식을 바꾸면 크기는 움직이고 방향은 남는가")
        print(f"   {'인종집단':<32}{'주':>7}{'연구단위':>9}{'변화':>8}   |  *10 제외: 주 → 연구단위")
        for eth, main_v, alt_v, main_ex, alt_ex in sorted(cmp_rows, key=lambda x: -x[1]):
            d = (alt_v - main_v) / main_v * 100 if main_v else float("nan")
            print(f"   {eth:<34}{main_v:>7.3f}{alt_v:>9.3f}{d:>+7.0f}%   |  "
                  f"{main_ex:.3f} → {alt_ex:.3f}")
        if cmp_rows:
            top_m = max(cmp_rows, key=lambda x: x[1])[0]
            top_a = max(cmp_rows, key=lambda x: x[2])[0]
            ex_m = max(cmp_rows, key=lambda x: x[3])[0]
            ex_a = max(cmp_rows, key=lambda x: x[4])[0]
            lo_m = min(cmp_rows, key=lambda x: x[3])[0]
            lo_a = min(cmp_rows, key=lambda x: x[4])[0]
            print(f"\n   전체 1위:      주 {top_m} / 연구단위 {top_a}  "
                  f"{'(동일)' if top_m == top_a else '(**바뀜**)'}")
            print(f"   *10 제외 1위:  주 {ex_m} / 연구단위 {ex_a}  "
                  f"{'(동일)' if ex_m == ex_a else '(**바뀜**)'}")
            print(f"   *10 제외 꼴찌: 주 {lo_m} / 연구단위 {lo_a}  "
                  f"{'(동일)' if lo_m == lo_a else '(**바뀜**)'}")
            print("   → 판정 문장('전체 1위는 동아시아, *10을 빼면 꼴찌')이 집계 방식에 견디는지가 이것이다")

    figure(rows, "apa_limited", nsub)


if __name__ == "__main__":
    main()
