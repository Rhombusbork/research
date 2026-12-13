#!/usr/bin/env python3
"""후보 E2 관문 A, 1부 — CPIC 권고 변경에 **날짜**를 붙인다.

E2의 질문: CPIC가 권고를 바꾼 뒤 미국 라벨은 언제, 얼마나 따라오는가.
그 시작점은 "CPIC가 언제 무엇을 바꿨나"다. 90개 릴리스를 전부 내려받아 diff하면
109파일 x 90버전이 되므로, 두 개의 싼 출처를 쓴다.

  ① 권고 xlsx 안의 `Change log` 시트 — 이미 받아 둔 최신판 109개 파일에 들어 있다(추가 수신 0).
  ② CPIC API `change_log?type=eq.RECOMMENDATION` — 90행.

두 출처가 서로를 교차 확인한다. 날짜가 붙은 변경 사건이 몇 개인지, 약물 몇 개에 걸치는지 센다.

실행: .venv/bin/python -I studies/00_debates/work/scripts/cpic_rec_changelog_dates.py \
        --cache <권고 파일 폴더> --date <최신 릴리스 날짜> --out <results폴더>
"""
import argparse, collections, csv, datetime, json, pathlib, re, sys, urllib.request

import openpyxl

CPIC = "https://api.cpicpgx.org/v1"
UA = {"User-Agent": "research-answer-key-audit/1.0"}


def api(path):
    url = f"{CPIC}/{path}"
    with urllib.request.urlopen(urllib.request.Request(url, headers=UA), timeout=120) as r:
        return url, json.loads(r.read())


def as_date(v):
    if isinstance(v, datetime.datetime):
        return v.date().isoformat()
    if isinstance(v, datetime.date):
        return v.isoformat()
    m = re.search(r"(\d{4})-(\d{2})-(\d{2})", str(v or ""))
    return m.group(0) if m else ""


def read_changelog(path):
    wb = openpyxl.load_workbook(path, read_only=True, data_only=True)
    rows = []
    for sn in wb.sheetnames:
        if "change log" not in sn.strip().lower():
            continue
        cells = list(wb[sn].iter_rows(values_only=True))
        for r in cells:
            if not r or all(v is None for v in r):
                continue
            d = as_date(r[0])
            note = " ".join(str(v).strip() for v in r[1:] if v is not None)
            if d and note:
                rows.append((d, note))
    wb.close()
    return rows


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--cache", required=True)
    ap.add_argument("--date", required=True)
    ap.add_argument("--out", required=True)
    a = ap.parse_args()
    cache = pathlib.Path(a.cache) / a.date
    out = pathlib.Path(a.out); out.mkdir(parents=True, exist_ok=True)

    url, arts = api("file_artifact?select=*&limit=5000")
    recs = [r for r in arts if r["type"] == "RECOMMENDATION"]
    print(f"권고 파일 {len(recs)}개 (출처 {url[:60]}…)\n")

    rows, per_drug = [], {}
    for art in sorted(recs, key=lambda r: r["filename"]):
        drug = art["filename"].replace(" recommendation.xlsx", "")
        p = cache / art["filename"].replace(" ", "_")
        if not p.exists():
            continue
        try:
            cl = read_changelog(p)
        except Exception as e:
            print(f"  {drug}: 읽기 실패 {str(e)[:40]}")
            continue
        per_drug[drug] = cl
        for d, note in cl:
            rows.append({"drug": drug, "date": d, "note": note[:400]})

    with_ev = {d for d, cl in per_drug.items() if cl}
    print(f"== 파일 내 Change log 시트에서 얻은 날짜 있는 변경 사건: {len(rows)}건")
    print(f"  읽은 권고 파일 {len(per_drug)}개 중 **변경 기록이 있는 약물 {len(with_ev)}개**")
    dated = collections.Counter(r["date"][:4] for r in rows)
    print("  연도 분포:", dict(sorted(dated.items())))
    top = sorted(per_drug.items(), key=lambda kv: -len(kv[1]))[:12]
    print("  변경 기록이 많은 약물:")
    for drug, cl in top:
        ds = sorted({d for d, _ in cl})
        print(f"    {drug[:28]:<28} {len(cl):>3}건, 날짜 {len(ds)}개  {ds[0]} ~ {ds[-1]}")

    # 2022-01-28 이후만: 우리가 양 끝점 비교로 확인한 구간이다
    recent = [r for r in rows if r["date"] >= "2022-01-28"]
    rd = collections.Counter(r["drug"] for r in recent)
    print(f"\n  2022-01-28 이후 사건 {len(recent)}건, 약물 {len(rd)}개")

    # ② API 쪽 교차 확인
    url2, cl2 = api("change_log?type=eq.RECOMMENDATION&select=date,entityid,note&limit=5000")
    print(f"\n== API change_log(type=RECOMMENDATION): {len(cl2)}행 ({url2[:70]}…)")
    yr = collections.Counter(str(r.get("date"))[:4] for r in cl2)
    print("  연도 분포:", dict(sorted(yr.items())))
    print("  예시 5건:")
    for r in sorted(cl2, key=lambda x: str(x.get("date")), reverse=True)[:5]:
        print(f"    {r.get('date')}  {str(r.get('entityid'))[:18]:<18} {str(r.get('note'))[:110]}")

    p = out / "cpic_rec_changelog_dates.tsv"
    with p.open("w", newline="") as f:
        w = csv.DictWriter(f, delimiter="\t", fieldnames=["drug", "date", "note"])
        w.writeheader(); w.writerows(sorted(rows, key=lambda r: (r["drug"], r["date"])))
    print(f"\n표: {p}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
