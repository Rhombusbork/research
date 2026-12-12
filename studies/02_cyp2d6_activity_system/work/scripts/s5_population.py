#!/usr/bin/env python3
"""S5: 체계를 바꿀 때 인구집단별 표현형 재분류율을 빈도에서 추정한다.

규칙은 results/2026-12-12_s5_population/RULES.md에 실행 전에 고정했다.

사용 (워크트리 루트에서):
  PYTHONPATH=studies/02_cyp2d6_activity_system/work/scripts \
    /home/neojun6007/research/.venv/bin/python \
    studies/02_cyp2d6_activity_system/work/scripts/s5_population.py
출력: results/2026-12-12_s5_population/{s5_population.tsv, s5_out.txt}, figs/s5_*.png
"""
import collections, csv, pathlib
import s3_lib as L

W = pathlib.Path("studies/02_cyp2d6_activity_system/work")
OUT = W / "results/2026-12-12_s5_population"
FIGS = W / "figs"
COV_MIN = 0.80                      # RULES §2 — 결과 보기 전 고정


def load_freq():
    """인종집단 → {대립유전자: 빈도}. 같은 인종집단에 여러 항목이 있으면 피험자 수로 가중 평균."""
    acc = collections.defaultdict(lambda: collections.defaultdict(list))
    with (W / "data/cpic_cyp2d6_frequency.tsv").open(encoding="utf-8", errors="replace") as f:
        for r in csv.DictReader(f, delimiter="\t"):
            fr, eth = L.num(r["frequency"]), (r["ethnicity"] or "").strip()
            if fr is None or not eth:
                continue
            w = L.num(r["subjectcount"]) or 1.0
            acc[eth][r["allele"]].append((fr, w))
    out = {}
    for eth, d in acc.items():
        out[eth] = {a: sum(f * w for f, w in v) / sum(w for _, w in v) for a, v in d.items()}
    return out


def phenotypes(freq, apa, av, col):
    """재정규화된 빈도에서 HWE 디플로타입 분포를 만들고 두 체계의 범주를 매긴다.

    반환: (재분류 질량, 방향표, 대립유전자별 기여, coverage)
    """
    usable = {a: p for a, p in freq.items() if a in apa and apa[a].get(col) is not None
              and av.get(a) is not None}
    cov = sum(usable.values())
    if cov <= 0:
        return None
    norm = {a: p / cov for a, p in usable.items()}
    alleles = sorted(norm)
    re_mass, table, contrib = 0.0, collections.Counter(), collections.Counter()
    for i, a in enumerate(alleles):
        for b in alleles[i:]:
            m = norm[a] * norm[b] * (1 if a == b else 2)
            if m <= 0:
                continue
            c_cpic = L.category(av[a] + av[b])
            c_apa = L.category((apa[a][col] + apa[b][col]) / 100)
            table[(c_cpic, c_apa)] += m
            if c_cpic != c_apa:
                re_mass += m
                contrib[a] += m / 2
                contrib[b] += m / 2
    return re_mass, table, contrib, cov


def run(freqs, apa, av, col, label):
    print(f"\n== {label}")
    rows, excluded = [], []
    for eth in sorted(freqs):
        res = phenotypes(freqs[eth], apa, av, col)
        if res is None:
            excluded.append((eth, 0.0))
            continue
        re_mass, table, contrib, cov = res
        (rows if cov >= COV_MIN else excluded).append(
            (eth, cov, re_mass, table, contrib) if cov >= COV_MIN else (eth, cov))
    print(f"   인구집단 {len(rows)}개 사용 · coverage < {COV_MIN} 로 제외 {len(excluded)}개")
    for eth, cov in excluded:
        print(f"      제외: {eth} (coverage {cov:.3f})")
    print(f"\n   {'인종집단':<34}{'coverage':>9}{'재분류율':>10}{'*10 기여':>10}{'*10 제외':>10}")
    agg = collections.Counter()
    for eth, cov, re_mass, table, contrib in sorted(rows, key=lambda x: -x[2]):
        ten = contrib.get("*10", 0.0) * 2          # 기여는 절반씩 배분했으므로 질량으로 되돌린다
        print(f"   {eth:<34}{cov:>9.3f}{re_mass:>10.3f}{contrib.get('*10',0.0)*2:>10.3f}"
              f"{max(re_mass - ten, 0):>10.3f}")
        for k, v in table.items():
            agg[k] += v
        rows_out.append(dict(estimate=col, ethnicity=eth, coverage=round(cov, 4),
                             reclassified=round(re_mass, 4),
                             reclassified_ex_star10=round(max(re_mass - ten, 0), 4),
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
        for *_, contrib in rows:
            for a, m in contrib.items():
                allc[a] += m
        s = sum(allc.values())
        print(f"\n   대립유전자 기여 (재분류 질량의 비율, 집단 합산)")
        for a, m in allc.most_common(8):
            print(f"     {a:<8}{m/s:>8.3f}")
    return rows


rows_out = []


def figure(rows, col):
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
    ten = [r[4].get("*10", 0.0) * 2 * 100 for r in rs]
    fig, ax = plt.subplots(figsize=(9, 0.42 * len(rs) + 2.2))
    ax.barh(names, vals, color="#5a7fb5", label="all alleles")
    ax.barh(names, ten, color="#c23", label="of which *10")
    for i, r in enumerate(rs):
        ax.text(vals[i] + 0.4, i, f"cov {r[1]:.2f}", va="center", fontsize=7, color="#555")
    ax.set_xlabel("reclassified share of the HWE diplotype mass (%)")
    ax.set_title("S5: switching CPIC activity score -> CEPAM APA\n"
                 f"frequency-based estimate, {len(rs)} populations, coverage >= {COV_MIN}"
                 " (no error bars: deterministic from frequencies)", fontsize=10)
    ax.legend(fontsize=8)
    ax.grid(axis="x", alpha=.3)
    fig.tight_layout()
    p = FIGS / f"s5_reclassification_{col}.png"
    fig.savefig(p, dpi=150)
    print(f"\n그림: {p}")


def main():
    OUT.mkdir(parents=True, exist_ok=True)
    freqs = load_freq()
    apa = L.load_apa()
    with (W / "data/cpic_cyp2d6_allele.tsv").open() as f:
        av = {r["name"]: L.num(r["activityvalue"]) for r in csv.DictReader(f, delimiter="\t")}
    both = sorted(set(apa) & {a for a, v in av.items() if v is not None})
    print(f"빈도표 인종집단 {len(freqs)}개 · 두 체계에 모두 있는 대립유전자 {len(both)}종")
    print(f"   (CEPAM {len(apa)}종 · CPIC 활성값 보유 {sum(1 for v in av.values() if v is not None)}종)")

    rows = run(freqs, apa, av, "apa_limited", "주 분석 (apa_limited)")
    run(freqs, apa, av, "apa_nolimit", "민감도 (apa_nolimit)")

    if rows_out:
        keys = sorted({k for r in rows_out for k in r})
        with (OUT / "s5_population.tsv").open("w", newline="") as f:
            w = csv.DictWriter(f, fieldnames=keys, delimiter="\t")
            w.writeheader()
            w.writerows(rows_out)
        print(f"\n표: {OUT / 's5_population.tsv'}")
    figure(rows, "apa_limited")


if __name__ == "__main__":
    main()
