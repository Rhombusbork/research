#!/usr/bin/env python3
"""단일 유전자 합성과 다중 유전자 합성을 **하나의 분모**로 합친다.

머리 숫자(161,814건 중 11.54%)는 단일 유전자 약물 43개만의 값이었다. 다중 유전자 약물을
`cpic_multigene_drift.py`로 같은 정의 아래 센 뒤, 두 층을 합쳐 전체 분모와 비율을 낸다.

정의를 섞지 않기 위한 규칙:
  · 두 층 모두 분모는 "두 답지에 모두 있는 (유전형 × 약물 × 적응증)"이다.
  · 넓은 기준 = 권고문 또는 등급이 달라진 것. 엄격 기준 = **등급**이 달라진 것.
  · 단일 유전자 층의 합계는 TSV에 없고 출력문에만 있어서, 출력문에서 읽는다(정규식 고정).

실행: .venv/bin/python -I scripts/combine_denominator.py \
        --single <단일 유전자 결과 폴더> --multi <다중 유전자 결과 폴더> --out <결과 폴더>
"""
import argparse, csv, json, pathlib, re, sys


def read_single(folder):
    """cpic_recommendation_drift_out.txt의 '합계' 줄에서 평가·변경·등급 변경 수를 읽는다."""
    p = folder / "cpic_recommendation_drift_out.txt"
    t = p.read_text()
    m = re.search(r"합계: 평가 (\d+)개 중 처방 지시가 달라진 \(유전형x약물x적응증\) (\d+)개", t)
    s = re.search(r"\*\*CPIC 권고등급 자체가 바뀐 것\*\*: (\d+)개", t)
    if not (m and s):
        sys.exit(f"{p}에서 합계 줄을 찾지 못했다 — 출력 형식이 바뀐 것이다")
    cause = {}
    c = re.search(r"원인 분해: (\{.*?\})\n", t)
    if c:
        cause = eval(c.group(1), {"__builtins__": {}})      # 자기 스크립트의 dict 출력
    # 출력문은 **변경이 있는 조합만** 찍는다. 평가한 조합 수는 따로 적힌 줄에서 읽는다.
    n_changed = len(re.findall(r"^    \S.*유전형 .*개 중 지시 변경", t, re.M))
    e = re.search(r"\(약물, 적응증\) 조합 (\d+)개 평가", t)
    if not e:
        sys.exit("'조합 N개 평가' 줄을 찾지 못했다 — 분모를 추측하지 않는다")
    return {"층": "단일 유전자", "조합": int(e.group(1)), "변경조합": n_changed,
            "평가": int(m.group(1)), "변경": int(m.group(2)),
            "등급변경": int(s.group(1)), "원인": cause}


def read_multi(folder):
    rows = list(csv.DictReader((folder / "multigene_summary.tsv").open(), delimiter="\t"))
    ev = df = st = 0
    cause, n_combo, skipped, changed = {}, 0, 0, 0
    for r in rows:
        if not r["n_eval"] or int(r["n_eval"]) == 0:
            skipped += 1
            continue
        n_combo += 1
        changed += 1 if int(r["n_diff"]) else 0
        ev += int(r["n_eval"]); df += int(r["n_diff"]); st += int(r["n_strict"])
        for k, v in json.loads(r["cause"] or "{}").items():
            cause[k] = cause.get(k, 0) + v
    return {"층": "다중 유전자", "조합": n_combo, "변경조합": changed, "평가": ev, "변경": df,
            "등급변경": st, "원인": cause, "제외조합": skipped}


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--single", required=True)
    ap.add_argument("--multi", required=True)
    ap.add_argument("--out", required=True)
    a = ap.parse_args()
    out = pathlib.Path(a.out); out.mkdir(parents=True, exist_ok=True)
    s = read_single(pathlib.Path(a.single))
    m = read_multi(pathlib.Path(a.multi))

    print(f"{'층':<12} {'평가 조합':>9} {'변경 조합':>9} {'평가 유전형':>14} "
          f"{'지시 변경':>14} {'등급 변경':>14}   ← 조합 = (약물×적응증)")
    tot = {"평가": 0, "변경": 0, "등급변경": 0, "조합": 0, "변경조합": 0}
    for r in (s, m):
        print(f"{r['층']:<12} {r['조합']:>9,} {r['변경조합']:>9,} {r['평가']:>14,} "
              f"{r['변경']:>9,} ({100*r['변경']/r['평가'] if r['평가'] else 0:5.2f}%) "
              f"{r['등급변경']:>9,} ({100*r['등급변경']/r['평가'] if r['평가'] else 0:5.2f}%)")
        for k in tot:
            tot[k] += r[k]
    print(f"{'합계':<12} {tot['조합']:>9,} {tot['변경조합']:>9,} {tot['평가']:>14,} "
          f"{tot['변경']:>9,} ({100*tot['변경']/tot['평가'] if tot['평가'] else 0:5.2f}%) "
          f"{tot['등급변경']:>9,} ({100*tot['등급변경']/tot['평가'] if tot['평가'] else 0:5.2f}%)")

    print("\n원인 분해 (유전형 수)")
    keys = sorted(set(s["원인"]) | set(m["원인"]))
    for k in keys:
        a1, b1 = s["원인"].get(k, 0), m["원인"].get(k, 0)
        print(f"  {k:<16} 단일 {a1:>9,} · 다중 {b1:>9,} · 합계 {a1+b1:>9,}")
    if m.get("제외조합"):
        print(f"\n다중 유전자에서 평가하지 못한 (약물×적응증) 조합: {m['제외조합']}개 "
              f"(이배체형 표 없음 또는 권고 키 불일치) → multigene_summary.tsv의 note 열")

    with (out / "combined_denominator.tsv").open("w", newline="") as f:
        w = csv.writer(f, delimiter="\t")
        w.writerow(["layer", "n_drug_indication_eval", "n_drug_indication_changed",
                    "n_genotype_eval", "n_changed", "pct_changed",
                    "n_class_changed", "pct_class_changed", "cause_json"])
        for r in (s, m):
            w.writerow([r["층"], r["조합"], r["변경조합"], r["평가"], r["변경"],
                        f"{100*r['변경']/r['평가']:.4f}" if r["평가"] else "",
                        r["등급변경"],
                        f"{100*r['등급변경']/r['평가']:.4f}" if r["평가"] else "",
                        json.dumps(r["원인"], ensure_ascii=False)])
        w.writerow(["합계", tot["조합"], tot["변경조합"], tot["평가"], tot["변경"],
                    f"{100*tot['변경']/tot['평가']:.4f}" if tot["평가"] else "",
                    tot["등급변경"],
                    f"{100*tot['등급변경']/tot['평가']:.4f}" if tot["평가"] else "", ""])
    print(f"\n표: {out/'combined_denominator.tsv'}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
