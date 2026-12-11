#!/usr/bin/env python3
"""S4 입력 점검·구성: Dorado2017의 세 가지 디지털화본을 원논문 Table 2와 대조하고,
분석에 쓸 유전형 수준 표를 만든다.

PK-DB에는 같은 Table 2가 세 형태로 들어 있다:
  - `Dorado2017_Tab2Groups.tsv`      n>=2 유전형군 18개 (161명)
  - `Dorado2017_Tab2Individuals.tsv` n=1 개인 13명
  - `Dorado2017_Fig3.tsv`            Figure 3을 점 단위로 디지털화한 개인 161명

점검에서 **결함 둘**을 찾았다(아래 출력으로 확인한다):
  (1) `Fig3.tsv`는 그림에서 겹친 점을 잃었다 → 174명 중 161명, 특히 `*1/*4`가 25명 중 19명
  (2) `Tab2Groups.tsv`의 **n=2 군 8개는 `mean`·`sd` 칸에 개인값 둘이 들어가 있다**
      (원논문 Table 2가 n=2일 때 "0.08; 0.07" 식으로 두 값을 적어 둔 것을 그대로 옮긴 결과)

따라서 분석 입력은 Tab2Groups + Tab2Individuals(= Table 2 전체, 174명)로 하고,
n=2 군은 두 개인값으로 되돌린다.

사용 (워크트리 루트에서):
  /home/neojun6007/research/.venv/bin/python \
    studies/02_cyp2d6_activity_system/work/scripts/s4_dorado_input.py
출력: results/2026-12-11_s4_exposure/s4_dorado_genotypes.tsv
"""
import csv, pathlib, statistics as st

W = pathlib.Path("studies/02_cyp2d6_activity_system/work")
D = W / "data/pkdb_datafiles/Dorado2017"
OUT = W / "results/2026-12-11_s4_exposure"
MR = "cumulative metabolic ratio"


def num(x):
    try:
        return float(x)
    except (TypeError, ValueError):
        return None


def read(p, pred):
    return [r for r in csv.DictReader(p.open(encoding="utf-8", errors="replace"), delimiter="\t")
            if pred(r)]


def main():
    OUT.mkdir(parents=True, exist_ok=True)
    groups = read(D / "Dorado2017_Tab2Groups.tsv", lambda r: r["measurement"] == MR)
    indiv = read(D / "Dorado2017_Tab2Individuals.tsv", lambda r: r["measurement"] == MR)
    fig3 = read(D / "Dorado2017_Fig3.tsv", lambda r: r["measurement"] == MR)

    n_grp = sum(int(r["group_count"]) for r in groups)
    print(f"Tab2Groups {len(groups)}군 / {n_grp}명 · Tab2Individuals {len(indiv)}명 "
          f"· 합 {n_grp + len(indiv)}명 (원논문 174명)")
    print(f"Fig3 개인 점 {len(fig3)}개 — 원논문 대비 {174 - len(fig3)}명 누락\n")

    print("== 결함 (1) Fig3의 유전형별 인원이 Table 2와 맞는가")
    want = {r["cyp2d6_genotype"]: int(r["group_count"]) for r in groups}
    for r in indiv:
        want[r["cyp2d6_genotype"]] = want.get(r["cyp2d6_genotype"], 0) + 1
    got = {}
    for r in fig3:
        got[r["cyp2d6_genotype"]] = got.get(r["cyp2d6_genotype"], 0) + 1
    miss = 0
    for g in sorted(set(want) | set(got)):
        a, b = want.get(g, 0), got.get(g, 0)
        if a != b:
            miss += abs(a - b)
            print(f"   {g:<12} Table2 {a:>3}명 · Fig3 {b:>3}명   차 {b - a:+d}")
    print(f"   누락·과잉 합 {miss}명 → Fig3는 주 분석에 쓰지 않는다\n")

    print("== 결함 (2) n=2 군의 mean/sd가 개인값 둘인가")
    print("   (sd > mean 이거나 sd가 평균과 같은 자릿수면 개인값일 가능성이 크다. 원논문 Table 2 대조로 확정)")
    paper_pairs = {"*4/*41": (0.08, 0.07), "*1/*5": (0.21, 0.15), "*41/*41": (0.06, 0.27),
                   "*17/*35": (0.04, 0.05), "*2/*17": (0.06, 0.02), "*2/*41": (0.14, 0.01),
                   "*2/*2": (0.19, 0.20), "*1/*2xN": (0.02, 0.27)}
    for r in groups:
        if int(r["group_count"]) == 2:
            g = r["cyp2d6_genotype"]
            m, s = num(r["mean"]), num(r["sd"])
            pp = paper_pairs.get(g)
            ok = pp and abs(m - pp[0]) < 1e-9 and abs(s - pp[1]) < 1e-9
            print(f"   {g:<12} mean={m:<6} sd={s:<6} 원논문 \"{pp[0]}; {pp[1]}\"" if pp else
                  f"   {g:<12} mean={m:<6} sd={s:<6} (원논문 대조 없음)", end="")
            print("   → 개인값 둘" if ok else "   → 확인 필요")

    # 분석용 유전형 수준 표
    rows = []
    for r in groups:
        g, n = r["cyp2d6_genotype"], int(r["group_count"])
        m, s = num(r["mean"]), num(r["sd"])
        if n == 2 and g in paper_pairs:
            vals = [m, s]
            rows.append(dict(genotype=g, n=2, mr_mean=round(st.mean(vals), 4),
                             mr_sd="", source="Tab2Groups(개인값 2개 복원)"))
        else:
            rows.append(dict(genotype=g, n=n, mr_mean=m, mr_sd=s, source="Tab2Groups(평균±SD)"))
    for r in indiv:
        rows.append(dict(genotype=r["cyp2d6_genotype"], n=1, mr_mean=num(r["value"]),
                         mr_sd="", source="Tab2Individuals(개인값)"))
    # 같은 유전형이 두 파일에 나뉘어 있으면 합친다 (인원 가중 평균)
    merged = {}
    for r in rows:
        g = r["genotype"]
        if g in merged:
            a = merged[g]
            tot = a["n"] + r["n"]
            a["mr_mean"] = round((a["mr_mean"] * a["n"] + r["mr_mean"] * r["n"]) / tot, 4)
            a["n"] = tot
            a["mr_sd"] = ""
            a["source"] += " + " + r["source"]
        else:
            merged[g] = dict(r)
    out = sorted(merged.values(), key=lambda x: -x["n"])
    with (OUT / "s4_dorado_genotypes.tsv").open("w", newline="") as f:
        w = csv.DictWriter(f, fieldnames=["genotype", "n", "mr_mean", "mr_sd", "source"], delimiter="\t")
        w.writeheader()
        w.writerows(out)
    print(f"\n분석 입력: 유전형 {len(out)}종 / {sum(r['n'] for r in out)}명 "
          f"→ {OUT / 's4_dorado_genotypes.tsv'}")


if __name__ == "__main__":
    main()
