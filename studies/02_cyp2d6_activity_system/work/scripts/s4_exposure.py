#!/usr/bin/env python3
"""S4: 두 활성체계를 실측 노출(요중 대사비)과 대조한다.

규칙은 results/2026-12-11_s4_exposure/RULES.md에 실행 전에 고정했다.
주 분석은 Dorado2017 개인 161명. 보조로 Chen2017·Qiu2016(기저)을 군 수준에서 본다.

사용 (워크트리 루트에서):
  PYTHONPATH=studies/02_cyp2d6_activity_system/work/scripts \
    /home/neojun6007/research/.venv/bin/python \
    studies/02_cyp2d6_activity_system/work/scripts/s4_exposure.py
출력: results/2026-12-11_s4_exposure/{s4_individuals.tsv, s4_out.txt}, figs/s4_*.png
"""
import csv, math, pathlib, random
import s3_lib as L

W = pathlib.Path("studies/02_cyp2d6_activity_system/work")
DF = W / "data/pkdb_datafiles"
OUT = W / "results/2026-12-11_s4_exposure"
FIGS = W / "figs"
BOOT, SEED = 2000, 20261211
DISCRIM = ("*2", "*41")        # RULES §6 — 결과 보기 전 고정


def spearman(xs, ys):
    def rank(v):
        order = sorted(range(len(v)), key=lambda i: v[i])
        r = [0.0] * len(v)
        i = 0
        while i < len(order):
            j = i
            while j + 1 < len(order) and v[order[j + 1]] == v[order[i]]:
                j += 1
            avg = (i + j) / 2 + 1
            for k in range(i, j + 1):
                r[order[k]] = avg
            i = j + 1
        return r
    rx, ry = rank(xs), rank(ys)
    n = len(xs)
    mx, my = sum(rx) / n, sum(ry) / n
    sxy = sum((a - mx) * (b - my) for a, b in zip(rx, ry))
    sxx = sum((a - mx) ** 2 for a in rx)
    syy = sum((b - my) ** 2 for b in ry)
    return sxy / math.sqrt(sxx * syy) if sxx and syy else float("nan")


def r2(xs, ys):
    """y를 x에 선형회귀한 결정계수."""
    n = len(xs)
    mx, my = sum(xs) / n, sum(ys) / n
    sxx = sum((a - mx) ** 2 for a in xs)
    if not sxx:
        return float("nan")
    b = sum((a - mx) * (c - my) for a, c in zip(xs, ys)) / sxx
    a0 = my - b * mx
    ss_res = sum((c - (a0 + b * a)) ** 2 for a, c in zip(xs, ys))
    ss_tot = sum((c - my) ** 2 for c in ys)
    return 1 - ss_res / ss_tot if ss_tot else float("nan")


def load_dorado(cpic, apa):
    """유전형 31종 / 174명. 입력은 s4_dorado_input.py가 만든 표(원논문 Table 2 전체).
    Fig3의 개인 점 디지털화는 13명을 잃어 쓰지 않는다 (s4_input_check_out.txt)."""
    rows, skipped = [], []
    p = OUT / "s4_dorado_genotypes.tsv"
    with p.open(encoding="utf-8", errors="replace") as f:
        for r in csv.DictReader(f, delimiter="\t"):
            dip = (r["genotype"] or "").strip()
            al = L.parse_diplotype(dip)
            mr = L.num(r["mr_mean"])
            if al is None or mr is None or mr <= 0:
                skipped.append((dip, r.get("n"), r.get("mr_mean")))
                continue
            as_, _ = L.cpic_score(al, cpic, 2)
            ap = L.apa_score(al, apa, "apa_limited", 2)
            apn = L.apa_score(al, apa, "apa_nolimit", 2)
            as3, _ = L.cpic_score(al, cpic, 3)
            ap3 = L.apa_score(al, apa, "apa_limited", 3)
            if as_ is None or ap is None:
                skipped.append((dip, r.get("n"), "점수 없음"))
                continue
            rows.append(dict(diplotype=dip, n=int(r["n"]), mr=mr, mr_sd=L.num(r.get("mr_sd")),
                             log_mr=math.log10(mr), cpic_as=as_, apa=ap, apa_nolimit=apn,
                             cpic_as_n3=as3, apa_n3=ap3,
                             discriminating="Y" if any(
                                 a in DISCRIM or t for a, t in al) else "N"))
    return rows, skipped


def med_abs_resid(xs, ys):
    """RULES §4-3: 점수를 z로 표준화한 뒤 선형적합의 잔차 절대오차 중위."""
    n = len(xs)
    mx = sum(xs) / n
    sd = math.sqrt(sum((a - mx) ** 2 for a in xs) / n) if n > 1 else 0
    if not sd:
        return float("nan")
    z = [(a - mx) / sd for a in xs]
    my = sum(ys) / n
    szz = sum(a * a for a in z)
    b = sum(a * (c - my) for a, c in zip(z, ys)) / szz if szz else 0
    res = sorted(abs(c - (my + b * a)) for a, c in zip(z, ys))
    return res[n // 2] if n % 2 else (res[n // 2 - 1] + res[n // 2]) / 2


def compare(rows, xa="cpic_as", xb="apa", y="log_mr", label="", unit="genotype"):
    """두 점수의 |Spearman|·R²·잔차중위 비교 + 차이의 부트스트랩 구간 (RULES §5).

    unit="genotype": 유전형 31개를 복원추출한다(기본). 군내 분산을 모르므로 보수적이다.
    unit="subject" : 유전형 평균을 인원수만큼 복제해 피험자를 복원추출한다.
                     **군내 분산을 0으로 두므로 정밀도를 과대평가한다.** 민감도로만 쓴다.
    """
    ys = [r[y] for r in rows]
    a = [r[xa] for r in rows]
    b = [r[xb] for r in rows]
    ra, rb = spearman(a, ys), spearman(b, ys)
    r2a, r2b = r2(a, ys), r2(b, ys)
    ea, eb = med_abs_resid(a, ys), med_abs_resid(b, ys)
    pool = list(range(len(rows)))
    if unit == "subject":
        pool = [i for i, r in enumerate(rows) for _ in range(r.get("n", 1))]
    rnd = random.Random(SEED)
    d_rho, d_r2, rho_a, rho_b, cross_a, cross_b = [], [], [], [], 0, 0
    n = len(pool)
    for _ in range(BOOT):
        idx = [pool[rnd.randrange(n)] for _ in range(n)]
        ys_, a_, b_ = [ys[i] for i in idx], [a[i] for i in idx], [b[i] for i in idx]
        ta, tb = spearman(a_, ys_), spearman(b_, ys_)
        if not (math.isnan(ta) or math.isnan(tb)):
            d_rho.append(abs(tb) - abs(ta))
            rho_a.append(ta)
            rho_b.append(tb)
            cross_a += ta > 0
            cross_b += tb > 0
        qa, qb = r2(a_, ys_), r2(b_, ys_)
        if not (math.isnan(qa) or math.isnan(qb)):
            d_r2.append(qb - qa)
    def ci(v):
        v = sorted(v)
        return (round(v[int(0.025 * len(v))], 4), round(v[int(0.975 * len(v))], 4)) if v else (float("nan"),) * 2
    print(f"\n-- {label} (유전형 {len(rows)}종, 피험자 {sum(r.get('n', 1) for r in rows)}명"
          f" · 부트스트랩 단위 = {'유전형' if unit == 'genotype' else '피험자(군내 분산 0 가정)'}, 추출 {n}개)")
    print(f"   Spearman rho   CPIC {ra:+.3f} 95%{ci(rho_a)}   CEPAM {rb:+.3f} 95%{ci(rho_b)}")
    print(f"   R^2            CPIC {r2a:.3f}            CEPAM {r2b:.3f}")
    print(f"   잔차 |e| 중위  CPIC {ea:.3f}            CEPAM {eb:.3f}   (RULES §4-3)")
    lo, hi = ci(d_rho)
    print(f"   차이 |rho_CEPAM| - |rho_CPIC| = {abs(rb)-abs(ra):+.4f}  95% [{lo}, {hi}]"
          f"  {'→ 구별 안 됨 (0 포함)' if lo <= 0 <= hi else '→ 0을 포함하지 않음'}")
    lo2, hi2 = ci(d_r2)
    print(f"   차이 R2_CEPAM - R2_CPIC      = {r2b-r2a:+.4f}  95% [{lo2}, {hi2}]"
          f"  {'→ 구별 안 됨 (0 포함)' if lo2 <= 0 <= hi2 else '→ 0을 포함하지 않음'}")
    if cross_a or cross_b:
        print(f"   ※ 부트스트랩에서 rho 부호가 뒤집힌 횟수: CPIC {cross_a}/{len(rho_a)}"
              f" · CEPAM {cross_b}/{len(rho_b)} → |rho| 차이에 절댓값 접기 인공물이 섞인다")
    return dict(n=len(rows), rho_cpic=ra, rho_apa=rb, r2_cpic=r2a, r2_apa=r2b,
                d_rho=abs(rb) - abs(ra), d_rho_ci=(lo, hi), d_r2=r2b - r2a, d_r2_ci=(lo2, hi2))


def figure(rows):
    try:
        import matplotlib
        matplotlib.use("Agg")
        import matplotlib.pyplot as plt
    except ImportError:
        print("\n(matplotlib 없음 — 그림 생략)")
        return None
    FIGS.mkdir(parents=True, exist_ok=True)
    fig, axes = plt.subplots(1, 2, figsize=(10, 4.4), sharey=True)
    for ax, key, lab_en in ((axes[0], "cpic_as", "CPIC activity score"), (axes[1], "apa", "CEPAM APA score")):
        d = [r for r in rows if r["discriminating"] == "Y"]
        o = [r for r in rows if r["discriminating"] == "N"]
        ax.scatter([r[key] for r in o], [r["log_mr"] for r in o], alpha=.55,
                   s=[8 + 4 * r["n"] for r in o], c="#888", label=f"other (genotypes={len(o)})")
        ax.scatter([r[key] for r in d], [r["log_mr"] for r in d], alpha=.85,
                   s=[8 + 4 * r["n"] for r in d], c="#c23", label=f"*2/*41/CNV (genotypes={len(d)})")
        ax.set_xlabel(f"{lab_en} (dimensionless)")
        ax.set_title(f"{lab_en}\nSpearman rho = "
                     f"{spearman([r[key] for r in rows], [r['log_mr'] for r in rows]):+.3f}"
                     f"  (unweighted, {len(rows)} genotypes)", fontsize=10)
        ax.grid(alpha=.25)
        ax.legend(fontsize=8)
    axes[0].set_ylabel("log$_{10}$ of genotype-group MEAN urinary MR\ntotal DM / total DX  (lower = faster metabolism)")
    fig.suptitle(f"Dorado2017: {len(rows)} genotypes / {sum(r['n'] for r in rows)} subjects"
                 f" - activity systems vs measured exposure"
                 f"  (each point = one genotype group; marker size grows with n, not proportional; no error bars)",
                 fontsize=10)
    fig.tight_layout()
    out = FIGS / "s4_dorado2017_scores_vs_mr.png"
    fig.savefig(out, dpi=150)
    print(f"\n그림: {out}")
    return out


def helper_groups(cpic, apa):
    """보조: Chen2017(요 MR)·Qiu2016(기저 AUC) 군 수준 방향 확인."""
    print("\n== 보조 연구 (군 수준, 주 판정에 넣지 않는다)")
    # Chen2017: Table 2(유전형군별 MR)가 PK-DB에는 **이미지로만** 있다(Chen2017_Tab2.png).
    # TabGroups.tsv에는 인구학 정보와 유전형만 있고 MR 값이 없다 → 기계 판독 불가.
    p = DF / "Chen2017/Chen2017_TabGroups.tsv"
    rows = list(csv.DictReader(p.open(encoding="utf-8", errors="replace"), delimiter="\t"))
    kinds = {(r.get("measurement_type") or "").lower() for r in rows}
    print("   Chen2017 — TabGroups.tsv의 측정 종류: " + ", ".join(sorted(k for k in kinds if k)))
    print("     MR 값 없음. Table 2는 Chen2017_Tab2.png(이미지)뿐이다 → 기계 판독 불가.")
    print("     원문에서 읽은 값은 papers_read.md에 기록했고 계산에는 쓰지 않는다.")
    # Qiu2016: 기저 기간만 (intervention에 zuojin 없는 행)
    p = DF / "Qiu2016/Qiu2016_Tab1.tsv"
    print("   Qiu2016 — 기저 AUC (zuojin 투여 전)")
    for r in csv.DictReader(p.open(encoding="utf-8", errors="replace"), delimiter="\t"):
        if r.get("measurement") == "auc_end" and r.get("substance") == "dextromethorphan" \
                and "zuojin" not in (r.get("intervention") or ""):
            al = L.parse_diplotype(r["group"])
            if not al:
                continue
            as_, _ = L.cpic_score(al, cpic, 2)
            ap = L.apa_score(al, apa, "apa_limited", 2)
            print(f"     {r['group']:<10} AUC={r['mean']:<8} {r['unit']:<12} CPIC={as_}  CEPAM={ap}")


def main():
    OUT.mkdir(parents=True, exist_ok=True)
    cpic, apa = L.load_cpic(), L.load_apa()
    rows, skipped = load_dorado(cpic, apa)
    print(f"== 주 분석: Dorado2017")
    print(f"   유전형 {len(rows)}종 / 피험자 {sum(r['n'] for r in rows)}명 사용 · 제외 {len(skipped)}건")
    for s in skipped:
        print(f"     제외: {s}")
    d = [r for r in rows if r["discriminating"] == "Y"]
    print(f"   판정 가능 집합(*2·*41·복제 보유, RULES §6): 유전형 {len(d)}종 / {sum(r['n'] for r in d)}명")

    with (OUT / "s4_individuals.tsv").open("w", newline="") as f:
        cols = ["diplotype", "n", "mr", "mr_sd", "log_mr", "cpic_as", "apa", "apa_nolimit",
                "cpic_as_n3", "apa_n3", "discriminating"]
        w = csv.DictWriter(f, fieldnames=cols, delimiter="\t")
        w.writeheader()
        w.writerows(rows)

    compare(rows, label="전체")
    if len(d) >= 3:
        res = compare(d, label="판정 가능 집합 (*2·*41·복제)")
        if res["n"] < 20:
            print("   ※ n < 20 → RULES §8에 따라 예비 결과로만 적는다")

    print("\n== 민감도 (RULES §7-4 + 검토 지적 반영)")
    compare(rows, xb="apa_nolimit", label="APA = apa_nolimit")
    compare(rows, xa="cpic_as_n3", xb="apa_n3", label="xN → N>=3")

    print("\n   [검토 A] 부트스트랩 단위를 RULES §5 문구대로 피험자로 바꾸면")
    compare(rows, label="피험자 단위 (군내 분산 0 가정 — 정밀도 과대평가)", unit="subject")

    print("\n   [검토 G] log10(평균 MR) 대신 평균(log10 MR) 근사로 바꾸면")
    print("   적률법 로그정규 보정: E[log10 X] = log10(m) - 0.5*ln(1+CV^2)/ln(10)")
    adj, shown = [], []
    for r in rows:
        q = dict(r)
        sd = r.get("mr_sd")
        if sd:
            cv = sd / r["mr"]
            bias = 0.5 * math.log(1 + cv * cv) / math.log(10)
            q["log_mr"] = r["log_mr"] - bias
            if bias > 0.1:
                shown.append((r["diplotype"], r["n"], round(bias, 3)))
        adj.append(q)
    print("   보정폭 0.1 로그 초과: " + ", ".join(f"{g}(n={n}) {b:+}" for g, n, b in
                                              sorted(shown, key=lambda x: -x[2])) or "   없음")
    compare(adj, label="로그-평균 보정")

    print("\n   [검토 C] PK-DB 전사 오류를 원논문 값으로 되돌리면")
    print("   *1xN/*35 MR 0.004 → 0.003 (원논문 Table 2, 농도 17.83/6787.07 = 0.00263)")
    fix = []
    for r in rows:
        q = dict(r)
        if r["diplotype"] == "*1xN/*35":
            q["mr"] = 0.003
            q["log_mr"] = math.log10(0.003)
        fix.append(q)
    compare(fix, label="전사 오류 보정")

    figure(rows)
    helper_groups(cpic, apa)


if __name__ == "__main__":
    main()
