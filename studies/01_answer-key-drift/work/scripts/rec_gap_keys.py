#!/usr/bin/env python3
"""남은 것 11 — 권고 층 인접 비교가 **중간 버전 결손 키** 때문에 놓치는 몫을 센다.

표현형 층에서 이 몫은 양끝 변경 1,640건 중 **65건(4.0%)**이었다(전부 CYP2D6, 전부 중간 버전에
키가 없던 경우) [`../2026-12-13_phenotype-all-releases/phenotype_endpoint_reconcile.tsv`].
권고 층의 릴리스 추적(`rec_change_dates.py`)도 같은 인접 비교이므로 같은 맹점이 있다.
그 몫을 재지 않으면 "등급이 바뀐 약물 9개 · 릴리스 11개"가 하한인지 정확한 값인지 말할 수 없다.

방법: 약물마다 첫 버전과 끝 버전을 직접 비교(양끝)하고, 인접 비교가 그 변경을 잡았는지 본다.
      잡지 못한 키는 중간 버전에 그 키가 없었던 횟수를 함께 센다.
      캐시(rec_xlsx_cache)에 이미 받아 둔 xlsx만 쓴다 — 네트워크는 이력 조회에만.

실행: .venv/bin/python -I -W ignore -u scripts/rec_gap_keys.py \
        --cache data/rec_xlsx_cache --out <결과폴더> [--drugs all]
"""
import argparse, collections, csv, json, os, pathlib, re, sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from rec_change_dates import read_rec, api  # noqa: E402


def norm_sheet(tab):
    """시트 이름이 2022-01-28에 `general` -> `population general`로 바뀌었다. 키에 시트명이 들어가므로
    정규화하지 않으면 그 릴리스에서 **공통 키가 0**이 되고, 양끝 비교도 인접 비교도 아무 변경을 못 본다.
    (정규화 없이 109약물 양끝 공통 키 합계 0 → 정규화 후 1,645.)"""
    return {(re.sub(r"^population\s+", "", k[0]), k[1]): v for k, v in tab.items()}


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--cache", required=True)
    ap.add_argument("--out", required=True)
    ap.add_argument("--drugs", nargs="+", default=["all"])
    a = ap.parse_args()
    cache = pathlib.Path(a.cache); out = pathlib.Path(a.out); out.mkdir(parents=True, exist_ok=True)

    arts = {r["filename"].replace(" recommendation.xlsx", ""): r
            for r in api("file_artifact?select=*") if r["type"] == "RECOMMENDATION"}
    hist = collections.defaultdict(set)
    for h in api("file_artifact_history?select=*"):
        hist[h["fileid"]].add(h["changedate"][:10])
    drugs = sorted(arts) if a.drugs == ["all"] else a.drugs
    dates_all = sorted({d for dr in drugs for d in hist.get(arts[dr]["id"], [])})
    print(f"약물 {len(drugs)}개 · 날짜 {len(dates_all)}개 ({dates_all[0]} ~ {dates_all[-1]})\n")

    rows, tot = [], collections.Counter()
    for drug in drugs:
        art = arts[drug]
        fname = art["filename"].replace(" ", "_")
        versions = []
        for d in dates_all:
            p = cache / d / fname
            if not (p.exists() and p.stat().st_size > 1000):
                continue
            try:
                versions.append((d, norm_sheet(read_rec(p))))
            except Exception:
                continue
        if len(versions) < 2:
            continue
        first_d, first = versions[0]
        last_d, last = versions[-1]
        seen = collections.Counter()
        for _, tab in versions:
            for k in tab:
                seen[k] += 1
        # 인접 비교가 잡은 변경 키
        adj_rec, adj_cls = set(), set()
        for (d0, t0), (d1, t1) in zip(versions, versions[1:]):
            for k in set(t0) & set(t1):
                if t0[k][0] != t1[k][0]:
                    adj_rec.add(k)
                if t0[k][1] != t1[k][1]:
                    adj_cls.add(k)
        both = set(first) & set(last)
        ends_rec = {k for k in both if first[k][0] != last[k][0]}
        ends_cls = {k for k in both if first[k][1] != last[k][1]}
        miss_rec = ends_rec - adj_rec
        miss_cls = ends_cls - adj_cls
        gap_rec = sum(1 for k in miss_rec if seen[k] < len(versions))
        gap_cls = sum(1 for k in miss_cls if seen[k] < len(versions))
        rows.append({"drug": drug, "versions": len(versions), "first": first_d, "last": last_d,
                     "ends_both": len(both),
                     "ends_rec_changed": len(ends_rec), "adj_rec_changed": len(adj_rec & both),
                     "missed_rec": len(miss_rec), "missed_rec_gap": gap_rec,
                     "ends_cls_changed": len(ends_cls), "adj_cls_changed": len(adj_cls & both),
                     "missed_cls": len(miss_cls), "missed_cls_gap": gap_cls})
        for k in ("ends_rec_changed", "missed_rec", "missed_rec_gap",
                  "ends_cls_changed", "missed_cls", "missed_cls_gap"):
            tot[k] += rows[-1][k]
        if miss_rec or miss_cls:
            print(f"  {drug[:28]:<30} 버전 {len(versions):>3} · 양끝 권고문 {len(ends_rec):>4} "
                  f"(놓침 {len(miss_rec):>3}, 결손 {gap_rec:>3}) · 양끝 등급 {len(ends_cls):>4} "
                  f"(놓침 {len(miss_cls):>3}, 결손 {gap_cls:>3})")

    p = out / "rec_gap_keys.tsv"
    with p.open("w", newline="") as f:
        w = csv.DictWriter(f, delimiter="\t", fieldnames=list(rows[0].keys()))
        w.writeheader(); w.writerows(rows)

    def pct(n, d):
        return f" ({100*n/d:.1f}%)" if d else ""
    print(f"\n== 합계 (약물 {len(rows)}개)")
    print(f"  권고문: 양끝 변경 {tot['ends_rec_changed']}건 · 인접이 놓친 것 {tot['missed_rec']}건"
          f"{pct(tot['missed_rec'], tot['ends_rec_changed'])} · "
          f"그중 중간 버전 결손 {tot['missed_rec_gap']}건")
    print(f"  등급:   양끝 변경 {tot['ends_cls_changed']}건 · 인접이 놓친 것 {tot['missed_cls']}건"
          f"{pct(tot['missed_cls'], tot['ends_cls_changed'])} · "
          f"그중 중간 버전 결손 {tot['missed_cls_gap']}건")
    print("\n이 수가 0이면 '등급이 바뀐 약물 9개 · 릴리스 11개'는 하한이 아니라 정확한 값이다.")
    print(f"표: {p}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
