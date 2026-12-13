#!/usr/bin/env python3
"""S8: 선행 활성표를 채택하면 인구집단별 등급 배정이 CPIC와 얼마나 달라지는가.

규칙은 results/2026-12-14_s8_adoption/RULES.md에 실행 전에 고정했다.

사용 (워크트리 루트에서):
  PYTHONPATH=studies/02_cyp2d6_activity_system/work/scripts \
    /home/neojun6007/research/.venv/bin/python \
    studies/02_cyp2d6_activity_system/work/scripts/s8_adoption.py
출력: results/2026-12-14_s8_adoption/{s8_reclass.tsv, s8_direction.tsv, s8_invariant.tsv, s8_out.txt}
"""
import collections, csv, pathlib, re, statistics
import s3_lib as L

W = pathlib.Path("studies/02_cyp2d6_activity_system/work")
OUT = W / "results/2026-12-14_s8_adoption"
MATRIX = W / "results/2026-12-12_prior_art_activity_systems/activity_matrix.tsv"
BASE = "CPIC_Caudle2020"                      # 기준선 (RULES §2)
CNV_RE = re.compile(r"^(\*\d+)x(2|≥3)$")      # 빈도표의 복제수 표기


def load_tables():
    """(출처 × 기질) → {대립유전자: 값}. 값이 여럿이면 중앙값 (RULES §3)."""
    vals = collections.defaultdict(lambda: collections.defaultdict(list))
    for r in csv.DictReader(MATRIX.open(encoding="utf-8"), delimiter="\t"):
        v = L.num(r["value"])
        if v is None or r["source"] == BASE or not r["allele"].startswith("*"):
            continue
        vals[(r["source"], r["substrate"])][r["allele"]].append(v)
    return {k: {a: statistics.median(vs) for a, vs in d.items()} for k, d in vals.items()}


def load_freq(col="freq_weighted_avg"):
    """인종집단 → {대립유전자: 빈도}, 집단 → 피험자 수. CPIC 집계값 그대로 (S5와 같은 적재)."""
    out, n = collections.defaultdict(dict), {}
    for r in csv.DictReader((W / "data/cpic_cyp2d6_frequency.tsv").open(encoding="utf-8", errors="replace"),
                            delimiter="\t"):
        fr, g = L.num(r[col]), (r["population_group"] or "").strip()
        if fr is None or not g:
            continue
        out[g][r["allele"]] = fr
        n[g] = max(n.get(g, 0), int(L.num(r["subjectcount"]) or 0))
    return out, n


def value_of(allele, table, cpic_av):
    """RULES §3 — 표가 덮으면 그 값, 아니면 CPIC 값. 복제수는 양쪽에 같은 규칙(x2=2배, x≥3=3배)."""
    m = CNV_RE.match(allele)
    base, mult = (m.group(1), 2 if m.group(2) == "2" else 3) if m else (allele, 1)
    v = table.get(base) if table is not None else None
    if v is None:
        v = cpic_av.get(base)
    return None if v is None else v * mult


def dip_mass(freq):
    """{(a, b): 확률질량} — HWE (RULES §5)."""
    al = sorted(freq)
    out = {}
    for i, a in enumerate(al):
        for b in al[i:]:
            p = freq[a] ** 2 if a == b else 2 * freq[a] * freq[b]
            if p > 0:
                out[(a, b)] = p
    return out


def categories(dips, table, cpic_av):
    """{(a, b): 범주} — 값이 없는 대립유전자가 끼면 None."""
    out = {}
    for d in dips:
        va, vb = value_of(d[0], table, cpic_av), value_of(d[1], table, cpic_av)
        out[d] = None if va is None or vb is None else L.category(va + vb)
    return out


def main():
    OUT.mkdir(parents=True, exist_ok=True)
    tables = load_tables()
    freqs, nsub = load_freq()
    cpic_av = {r["name"]: L.num(r["activityvalue"])
               for r in csv.DictReader((W / "data/cpic_cyp2d6_allele.tsv").open(), delimiter="\t")}

    lines = [f"활성표 {len(tables)}개 (CPIC 기준선 제외) · 인구집단 {len(freqs)}개",
             "   교체 질량 = 그 표가 값을 준 대립유전자의 빈도 질량. 재분류율은 이보다 클 수 없다",
             "   빈도는 CPIC 집계(freq_weighted_avg), HWE 가정 위의 가상 디플로타입 분포다", ""]
    for (src, sub), t in sorted(tables.items()):
        lines.append(f"   {src} · {sub}: 대립유전자 {len(t)}종 — {', '.join(sorted(t))}")
    lines.append("")

    reclass, direction = [], []
    # 집단별: 모든 표에서 CPIC와 같은 범주였던 디플로타입 질량 / 한 번이라도 바뀐 대립유전자
    inv_mass = collections.defaultdict(float)
    moved_allele = collections.defaultdict(set)
    tot_mass = {}

    for g, freq in freqs.items():
        s = sum(freq.values())
        if abs(s - 1) > 0.02:
            lines.append(f"   [{g}] 빈도 합 {s:.3f} — 1.0에서 0.02 넘게 벗어나 재정규화한다 (RULES §5)")
            freq = {a: v / s for a, v in freq.items()}
        dips = dip_mass(freq)
        tot_mass[g] = sum(dips.values())
        base_cat = categories(dips, None, cpic_av)
        changed_any = collections.defaultdict(bool)
        for (src, sub), t in sorted(tables.items()):
            cat = categories(dips, t, cpic_av)
            cover = sum(p for d, p in dips.items()
                        for a in d if CNV_RE.match(a) and CNV_RE.match(a).group(1) in t or a in t) / 2
            m_ch = m_na = 0.0
            cross = collections.Counter()
            for d, p in dips.items():
                b, n = base_cat[d], cat[d]
                if b is None or n is None:
                    m_na += p
                    continue
                cross[(b, n)] += p
                if b != n:
                    m_ch += p
                    changed_any[d] = True
            reclass.append({"source": src, "substrate": sub, "population_group": g,
                            "n_subjects": nsub.get(g, ""), "mass_total": round(tot_mass[g], 6),
                            "mass_substituted": round(cover, 6), "mass_unscorable": round(m_na, 6),
                            "pct_reclassified": round(m_ch, 6),
                            "n_alleles_table": len(t)})
            for (b, n), p in sorted(cross.items()):
                direction.append({"source": src, "substrate": sub, "population_group": g,
                                  "cpic": b, "adopted": n, "mass": round(p, 6)})
        inv_mass[g] = sum(p for d, p in dips.items() if not changed_any[d])
        for d in dips:
            if changed_any[d]:
                for a in d:
                    moved_allele[g].add(a)

    for name, rows in (("s8_reclass.tsv", reclass), ("s8_direction.tsv", direction)):
        with (OUT / name).open("w", newline="") as f:
            w = csv.DictWriter(f, list(rows[0].keys()), delimiter="\t")
            w.writeheader(); w.writerows(rows)

    lines.append("\n== 표 × 집단 재분류율 (괄호 안은 교체 질량)")
    pops = sorted(freqs, key=lambda g: -nsub.get(g, 0))
    lines.append("   " + f"{'표':<42}" + "".join(f"{g[:14]:>16}" for g in pops))
    for (src, sub), _ in sorted(tables.items()):
        row = {r["population_group"]: r for r in reclass if r["source"] == src and r["substrate"] == sub}
        cells = "".join(f"{row[g]['pct_reclassified']:>8.3f}({row[g]['mass_substituted']:.2f})" for g in pops)
        lines.append(f"   {(src + ' · ' + sub)[:40]:<42}{cells}")

    lines.append("\n== 어느 표를 써도 CPIC와 범주가 같은 질량 (RULES §6-3)")
    for g in pops:
        lines.append(f"   {g:<34} 불변 {inv_mass[g]:.3f} / 전체 {tot_mass[g]:.3f}"
                     f"  재분류에 관여한 대립유전자 {len(moved_allele[g])}종")
    allm = set().union(*moved_allele.values()) if moved_allele else set()
    allf = set().union(*(set(f) for f in freqs.values()))
    lines.append(f"\n   어느 집단에서도 재분류에 관여하지 않은 대립유전자 {len(allf - allm)}/{len(allf)}종:")
    lines.append("   " + ", ".join(sorted(allf - allm)))
    lines.append(f"   관여한 대립유전자 {len(allm)}종: " + ", ".join(sorted(allm)))

    with (OUT / "s8_invariant.tsv").open("w", newline="") as f:
        w = csv.DictWriter(f, ["population_group", "mass_invariant", "mass_total", "alleles_moved"], delimiter="\t")
        w.writeheader()
        for g in pops:
            w.writerow({"population_group": g, "mass_invariant": round(inv_mass[g], 6),
                        "mass_total": round(tot_mass[g], 6),
                        "alleles_moved": ";".join(sorted(moved_allele[g]))})

    cep = [r for r in reclass if r["source"] == "CEPAM_Klima2026"]
    if cep:
        lines.append("\n== 일치 검사: CEPAM 행 대 S5 (S5 주 분석 0.085~0.411) — RULES §7-5")
        lines.append("   " + ", ".join(f"{r['population_group'][:12]} {r['pct_reclassified']:.3f}"
                                       for r in sorted(cep, key=lambda r: -r["pct_reclassified"])))
        lines.append("   S5는 CEPAM이 덮지 않는 대립유전자를 버리고 재정규화했고, 여기서는 CPIC 값으로 채운다."
                     " 두 값이 다르면 그 차이가 처리 방식의 몫이다 (RULES §3).")

    txt = "\n".join(lines)
    (OUT / "s8_out.txt").write_text(txt + "\n", encoding="utf-8")
    print(txt)


if __name__ == "__main__":
    main()
