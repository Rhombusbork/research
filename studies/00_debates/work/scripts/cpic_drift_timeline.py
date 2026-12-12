#!/usr/bin/env python3
"""후보 C4의 뒤집히는 조건 ③을 직접 검사한다 — 드리프트는 **지속적인가 몇 번의 개정인가**.

"답지가 계속 흐른다"와 "몇 번 크게 바뀌었다"는 다른 주장이다. 뒤쪽이면 C4의 논지가
"주기적 재해석이 필요하다"에서 "특정 개정 때 재해석이 필요하다"로 좁아진다.
사건 표(cpic_version_events.tsv)만 읽으므로 새로 내려받는 것이 없다.

세는 것: 릴리스 쌍(to_date)별로 사건 수, 그리고 사건의 몇 %가 상위 몇 개 릴리스에 몰리는지.

실행: .venv/bin/python studies/00_debates/work/scripts/cpic_drift_timeline.py --out <results폴더>
"""
import argparse, collections, csv, json, pathlib, sys, urllib.request

CPIC = "https://api.cpicpgx.org/v1"
UA = {"User-Agent": "research-answer-key-audit/1.0"}


def allele_status_terms():
    """CPIC term 표에서 **대립유전자 기능 상태** 카테고리의 정의만 고른다.
    같은 용어가 수송체 표현형 카테고리에도 있어 그대로 담으면 섞인다."""
    url = f"{CPIC}/term?select=category,term,functionaldef&limit=5000"
    with urllib.request.urlopen(urllib.request.Request(url, headers=UA), timeout=90) as r:
        rows = json.loads(r.read())
    out = {}
    for r in rows:
        if "allele functional status" in str(r.get("category", "")).lower():
            out[str(r["term"]).strip().lower()] = str(r.get("functionaldef", ""))
    return url, out


def main():
    ap = argparse.ArgumentParser(); ap.add_argument("--out", required=True)
    a = ap.parse_args()
    out = pathlib.Path(a.out)
    ev = list(csv.DictReader((out / "cpic_version_events.tsv").open(), delimiter="\t"))
    kinds = collections.Counter(e["kind"] for e in ev)
    print(f"사건 {len(ev)}건: {dict(kinds)}\n")

    url, terms = allele_status_terms()
    print(f"== CPIC term 표, '대립유전자 기능 상태' 카테고리의 정의 ({url[:60]}…)")
    for t in sorted(terms):
        print(f"  {t:<22} {terms[t]}")
    print("  → unknown 과 uncertain 은 다른 상태다. 둘 사이의 이동을 '용어 통일'로 묶지 않는 근거.\n")

    print("== 종류 x 유전자 (상위 8개)")
    for kind, n in kinds.most_common():
        g = collections.Counter(e["gene"] for e in ev if e["kind"] == kind)
        top = dict(g.most_common(8))
        rest = n - sum(top.values())
        print(f"  {kind:<16}{n:>5}건  {top}" + (f" + 그 외 {rest}건" if rest else ""))
    print()

    for kind in ("기능변경", "추가", "강도최초기입", "분류체계이주", "불확실상태간변경"):
        sub = [e for e in ev if e["kind"] == kind]
        if not sub:
            continue
        by_date = collections.Counter(e["to_date"] for e in sub)
        n_dates = len(by_date)
        top = by_date.most_common()
        print(f"== {kind}: {len(sub)}건이 릴리스 {n_dates}개에 분포")
        cum = 0
        for i, (d, c) in enumerate(top, 1):
            cum += c
            genes = collections.Counter(e["gene"] for e in sub if e["to_date"] == d)
            print(f"   {d}  {c:>4}건 (누적 {100*cum/len(sub):5.1f}%)  {dict(genes)}")
            if i >= 10 and cum / len(sub) > 0.9:
                print(f"   … 나머지 릴리스 {n_dates - i}개에 {len(sub) - cum}건")
                break
        half = 0
        for i, (_, c) in enumerate(top, 1):
            half += c
            if half >= len(sub) / 2:
                print(f"   → 사건의 절반이 릴리스 **{i}개**에 들어 있다 (전체 74개 릴리스 중)")
                break
        print()
    return 0


if __name__ == "__main__":
    sys.exit(main())
