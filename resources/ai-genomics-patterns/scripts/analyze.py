"""표본 코딩(codes.tsv)을 집계한다. 분포, 교차표, 자주 나오는 조합, 95% 신뢰구간(Wilson).

사용: python3 -I analyze.py <codes.tsv> <sample200.tsv>
"""
import collections, csv, math, sys

csv.field_size_limit(10**8)


def wilson(k, n, z=1.96):
    if n == 0:
        return (0, 0)
    p = k / n
    d = 1 + z * z / n
    c = (p + z * z / (2 * n)) / d
    h = z * math.sqrt(p * (1 - p) / n + z * z / (4 * n * n)) / d
    return (100 * (c - h), 100 * (c + h))


def dist(rows, key, title):
    n = len(rows)
    c = collections.Counter(r[key] for r in rows)
    print(f"\n## {title} (n={n})")
    for k, v in c.most_common():
        lo, hi = wilson(v, n)
        print(f"{k:8s} {v:4d}  {100*v/n:5.1f}%  [{lo:4.1f}–{hi:4.1f}]")


def xtab(rows, a, b, title):
    ca = [k for k, _ in collections.Counter(r[a] for r in rows).most_common()]
    cb = sorted({r[b] for r in rows})
    print(f"\n## {title}: {a} × {b}")
    print("        " + " ".join(f"{x:>6s}" for x in cb) + "   계")
    for x in ca:
        line = [sum(1 for r in rows if r[a] == x and r[b] == y) for y in cb]
        print(f"{x:8s}" + " ".join(f"{v:6d}" for v in line) + f"  {sum(line):4d}")


def main(codes, sample):
    rows = list(csv.DictReader(open(codes), delimiter="\t"))
    meta = list(csv.DictReader(open(sample), delimiter="\t"))
    for r in rows:
        m = meta[int(r["idx"])]
        r["year"], r["src"] = m["year"], m["source"]
    off = [r for r in rows if r["study"] == "OFF"]
    print(f"표본 {len(rows)}편, 오탐(OFF) {len(off)}편 → 분석 {len(rows)-len(off)}편")
    a = [r for r in rows if r["study"] != "OFF"]
    for r in a:   # 검증 단계를 묶음으로
        v = r["valid"]
        r["vtier"] = {"V0": "없음", "V1": "자체", "V2": "외부기준", "V3": "직교실측",
                      "V4": "전향실험", "V5": "전문가"}.get(v, "모름")
    dist(a, "study", "연구가 AI로 하는 일 (study)")
    dist(a, "contrib", "기여 유형 (contrib)")
    prim = [r for r in a if r["study"] not in ("DISC", "INCID", "HUMAN")]
    dist(prim, "func", "AI가 계산하는 것 (func) — 1차 연구만")
    dist(prim, "vtier", "검증 단계 (valid) — 1차 연구만")
    dist(prim, "layer", "데이터 층 (layer) — 1차 연구만")
    dist(prim, "model", "모델 종류 (model) — 1차 연구만")
    dist(prim, "org", "생물 (org) — 1차 연구만")
    xtab(prim, "study", "vtier", "연구 유형별 검증 단계")
    xtab(prim, "model", "vtier", "모델 종류별 검증 단계")
    xtab(prim, "func", "study", "AI 기능 × 연구 유형")
    xtab(prim, "layer", "model", "데이터 층 × 모델")
    # 자주 나오는 조합
    print("\n## 조합 빈도 (study, func, 검증 묶음) — 1차 연구")
    g = lambda v: "저(V0-1)" if v in ("없음", "자체") else ("중(V2,V5)" if v in ("외부기준", "전문가") else ("고(V3-4)" if v in ("직교실측", "전향실험") else "모름"))
    c = collections.Counter((r["study"], r["func"], g(r["vtier"])) for r in prim)
    for k, v in c.most_common(25):
        print(f"{v:3d}  {k}")
    # 연도
    print("\n## 연도별: 1차 연구 중 BUILD 비율, LLM+AGENT 비율, 검증 V3-4 비율")
    for y in sorted({r["year"] for r in prim}):
        s = [r for r in prim if r["year"] == y]
        b = sum(r["study"] == "BUILD" for r in s)
        la = sum(r["model"] in ("LLM", "AGENT") for r in s)
        hi = sum(r["valid"] in ("V3", "V4") for r in s)
        print(f"{y}: n={len(s):3d}  BUILD {b:3d} ({100*b/len(s):.0f}%)  LLM+AGENT {la:3d} ({100*la/len(s):.0f}%)  V3-4 {hi:3d} ({100*hi/len(s):.0f}%)")
    # 프리프린트 vs 게재
    print("\n## 출처별 V3-4 비율")
    for s_ in ("PPR", "MED"):
        s = [r for r in prim if r["src"] == s_]
        hi = sum(r["valid"] in ("V3", "V4") for r in s)
        print(f"{s_}: n={len(s)}  V3-4 {hi} ({100*hi/len(s):.0f}%)")


if __name__ == "__main__":
    main(sys.argv[1], sys.argv[2])
