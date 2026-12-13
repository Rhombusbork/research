#!/usr/bin/env python3
"""권고 변경이 **어느 릴리스에서** 일어났는지 찾는다.

환자 영향이 큰 약물(citalopram·escitalopram·paroxetine 등)은 권고 xlsx 안의 Change log 시트가
비어 있어 날짜가 없다. 그래서 릴리스를 전부 훑어 권고문·권고등급이 바뀐 지점을 직접 찾는다.
이것이 논지의 마지막 조각이다 — 무엇이, 얼마나, **언제**.

내려받은 xlsx는 외부 파일이다 — 날짜별 빈 폴더, 경로는 인자, 실행은 -I.

실행: .venv/bin/python -I .../rec_change_dates.py --cache <빈폴더> --out <결과폴더> --drugs citalopram ...   (--drugs all = 권고 파일이 있는 전 약물)
"""
import argparse, collections, csv, json, pathlib, re, sys, urllib.error, urllib.request

import openpyxl

CPIC = "https://api.cpicpgx.org/v1"
UA = {"User-Agent": "research-answer-key-drift/1.0"}
SKIP = {"change log", "notes", "generated", "column definitions"}


def api(path, step=5000):
    out, off = [], 0
    sep = "&" if "?" in path else "?"
    while True:
        url = f"{CPIC}/{path}{sep}limit={step}&offset={off}"
        with urllib.request.urlopen(urllib.request.Request(url, headers=UA), timeout=120) as r:
            chunk = json.loads(r.read())
        out += chunk
        if len(chunk) < step:
            return out
        off += step


def squash(s):
    return re.sub(r"\s+", " ", str(s or "")).strip().lower()



def stratum(sn, r, i_al, sq):
    """시트명 + **표현형이 아닌 키 열**(HLA 대립유전자 상태)의 값.

    그 열을 키에서 빼면 같은 (표현형, 활성점수) 키를 여러 행이 가리켜 마지막 행만 남는다.
    phenytoin·fosphenytoin의 'HLA-B Allele Status'가 그 경우로, 2021-06-14에 CPIC가
    'No HLA*B15:02 result' 층을 더하자 마지막 행이 바뀌어 **가짜 변경 2,184건**이 나왔다
    (다섯 번째 키 정규화 결함, 2026-12-13). 층마다 따로 비교한다.
    """
    vals = [sq(r[i] if i < len(r) else "") for i in i_al]
    return sq(sn) + ("" if not any(vals) else " | " + "; ".join(vals))

def read_rec(path):
    wb = openpyxl.load_workbook(path, read_only=True, data_only=True)
    out = {}
    for sn in wb.sheetnames:
        if squash(sn) in SKIP:
            continue
        rows = list(wb[sn].iter_rows(values_only=True))
        if not rows:
            continue
        hdr = [squash(v) for v in rows[0]]
        i_ph = [i for i, h in enumerate(hdr) if h.endswith("phenotype")]
        i_al = [i for i, h in enumerate(hdr) if h.endswith("allele status")]
        i_as = [i for i, h in enumerate(hdr) if "activity score" in h]
        i_rec = next((i for i, h in enumerate(hdr) if "therapeutic recommendation" in h), None)
        i_cls = next((i for i, h in enumerate(hdr) if "classification of recommendation" in h), None)
        if not i_ph or i_rec is None:
            continue
        genes = [hdr[i].replace(" phenotype", "") for i in i_ph]
        for r in rows[1:]:
            if all(v is None for v in r):
                continue
            def cell(i):
                v = squash(r[i] if i < len(r) else "")
                for g in genes:
                    v = re.sub(rf"^{re.escape(g)}\s+", "", v)
                return v
            key = tuple(cell(i) for i in i_ph) + tuple(cell(i) for i in i_as)
            if not any(key):
                continue
            out[(stratum(sn, r, i_al, squash), key)] = (cell(i_rec),
                                      cell(i_cls) if i_cls is not None else "")
    wb.close()
    return out


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--cache", required=True)
    ap.add_argument("--out", required=True)
    ap.add_argument("--drugs", nargs="+", required=True)
    a = ap.parse_args()
    cache = pathlib.Path(a.cache); out = pathlib.Path(a.out); out.mkdir(parents=True, exist_ok=True)

    arts = {r["filename"].replace(" recommendation.xlsx", ""): r
            for r in api("file_artifact?select=*") if r["type"] == "RECOMMENDATION"}
    hist = collections.defaultdict(set)
    for h in api("file_artifact_history?select=*"):
        hist[h["fileid"]].add(h["changedate"][:10])
    drugs = sorted(arts) if a.drugs == ["all"] else a.drugs
    unknown = [d for d in drugs if d not in arts]
    if unknown:
        sys.exit(f"권고 파일이 없는 이름 {len(unknown)}개: {unknown[:10]}\n"
                 f"사용 가능한 이름 {len(arts)}개 중 예: {sorted(arts)[:5]}")
    rec_ids = {arts[d]["id"] for d in drugs}
    dates = sorted({d for i in rec_ids for d in hist.get(i, [])})
    if not dates:
        sys.exit("변경 이력(file_artifact_history)이 비어 있다 — API 응답을 확인하라")
    print(f"약물 {len(drugs)}개 · 권고 릴리스 날짜 {len(dates)}개: {dates[0]} ~ {dates[-1]}\n")

    rows = []
    for drug in drugs:
        art = arts.get(drug)
        if not art:
            print(f"{drug}: 파일 없음"); continue
        cur = re.search(r"/report/(\d{4}-\d{2}-\d{2})/", art["url"]).group(1)
        prev, prev_d, got, miss = None, None, 0, 0
        print(f"===== {drug}")
        for d in dates:
            dest = cache / d / art["filename"].replace(" ", "_")
            dest.parent.mkdir(parents=True, exist_ok=True)
            if not (dest.exists() and dest.stat().st_size > 1000):
                try:
                    with urllib.request.urlopen(urllib.request.Request(
                            art["url"].replace(f"/report/{cur}/", f"/report/{d}/"),
                            headers=UA), timeout=90) as r:
                        dest.write_bytes(r.read())
                except Exception:
                    miss += 1
                    continue
            try:
                tab = read_rec(dest)
            except Exception:
                miss += 1
                continue
            got += 1
            if prev is not None:
                both = set(prev) & set(tab)
                rec_ch = [k for k in both if prev[k][0] != tab[k][0]]
                cls_ch = [k for k in both if prev[k][1] != tab[k][1]]
                add, rm = len(set(tab) - set(prev)), len(set(prev) - set(tab))
                if rec_ch or cls_ch or add or rm:
                    print(f"  {prev_d} -> {d}: 권고문 {len(rec_ch)} · 등급 {len(cls_ch)} · "
                          f"키 추가 {add} 삭제 {rm}")
                    for k in cls_ch[:3]:
                        print(f"     등급 {k[1]}: '{prev[k][1]}' -> '{tab[k][1]}'")
                    rows.append({"drug": drug, "from_date": prev_d, "to_date": d,
                                 "rec_changed": len(rec_ch), "class_changed": len(cls_ch),
                                 "keys_added": add, "keys_removed": rm})
            prev, prev_d = tab, d
        print(f"  버전 {got}개 파싱, 수신 실패 {miss}개\n")

    p = out / "rec_change_dates.tsv"
    with p.open("w", newline="") as f:
        w = csv.DictWriter(f, delimiter="\t", fieldnames=list(rows[0].keys()))
        w.writeheader(); w.writerows(rows)
    print(f"표: {p}")
    print("\n== 릴리스별 집계 (등급 변경이 있던 릴리스)")
    by = collections.defaultdict(lambda: collections.Counter())
    for r in rows:
        if r["class_changed"]:
            by[r["to_date"]][r["drug"]] = r["class_changed"]
    for d in sorted(by):
        print(f"  {d}  {dict(by[d])}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
