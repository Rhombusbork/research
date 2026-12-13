#!/usr/bin/env python3
"""후보 E1 — CPIC 권고는 **같은 유전형·같은 약물인데 적응증마다 갈리는가**, 얼마나.

왜 묻는가: CPIC 권고 파일은 적응증·집단별로 시트가 나뉘어 있다(clopidogrel은 3개).
같은 표현형에 시트마다 다른 권고가 붙는다면, "유전형이 투약을 정한다"는 서술은
적응증을 고정하지 않으면 성립하지 않는다. 그 분기의 크기를 센다.

이미 받아 둔 권고 파일(최신판)을 읽는다 — 새로 내려받지 않는다.
실행: .venv/bin/python -I studies/00_debates/work/scripts/cpic_indication_divergence.py \
        --cache <cpic_recommendation_drift.py가 쓴 폴더> --date <최신 릴리스 날짜> --out <results폴더>
"""
import argparse, collections, csv, json, pathlib, re, sys, urllib.request

import openpyxl

CPIC = "https://api.cpicpgx.org/v1"
UA = {"User-Agent": "research-answer-key-audit/1.0"}
SKIP = {"change log", "notes", "generated", "column definitions"}


def api(path):
    with urllib.request.urlopen(urllib.request.Request(f"{CPIC}/{path}", headers=UA), timeout=120) as r:
        return json.loads(r.read())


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

def read_rec(path, genes_hint=()):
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
        genes = [hdr[i].replace(" phenotype", "").upper() for i in i_ph]
        for r in rows[1:]:
            if all(v is None for v in r):
                continue
            key = tuple(squash(r[i] if i < len(r) else "") for i in i_ph) + \
                  tuple(squash(r[i] if i < len(r) else "") for i in i_as)
            if not any(key):
                continue
            out.setdefault(key, {})[stratum(sn, r, i_al, squash)] = (
                squash(r[i_rec] if i_rec < len(r) else ""),
                squash(r[i_cls] if i_cls is not None and i_cls < len(r) else ""),
                tuple(genes))
    wb.close()
    return out


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--cache", required=True)
    ap.add_argument("--date", required=True)
    ap.add_argument("--out", required=True)
    a = ap.parse_args()
    cache = pathlib.Path(a.cache) / a.date
    out = pathlib.Path(a.out); out.mkdir(parents=True, exist_ok=True)

    arts = [r for r in api("file_artifact?select=*&limit=5000") if r["type"] == "RECOMMENDATION"]
    rows, summary = [], []
    for art in sorted(arts, key=lambda r: r["filename"]):
        drug = art["filename"].replace(" recommendation.xlsx", "")
        p = cache / art["filename"].replace(" ", "_")
        if not p.exists():
            continue
        try:
            tab = read_rec(p)
        except Exception as e:
            print(f"  {drug}: 읽기 실패 {str(e)[:40]}")
            continue
        sheets = sorted({s for v in tab.values() for s in v})
        if len(sheets) < 2:
            summary.append((drug, len(sheets), 0, 0, 0))
            continue
        multi = {k: v for k, v in tab.items() if len(v) > 1}
        rec_div = [k for k, v in multi.items() if len({x[0] for x in v.values()}) > 1]
        cls_div = [k for k, v in multi.items() if len({x[1] for x in v.values()}) > 1]
        summary.append((drug, len(sheets), len(multi), len(rec_div), len(cls_div)))
        for k in rec_div:
            v = tab[k]
            for sh, (rec, cls, genes) in sorted(v.items()):
                rows.append([drug, ";".join(genes), "|".join(k), sh, cls, rec[:200]])

    print(f"{'약물':<26}{'시트':>5}{'다중시트키':>11}{'권고문 분기':>12}{'권고등급 분기':>13}")
    t = collections.Counter()
    for drug, ns, nm, nr, nc in sorted(summary, key=lambda x: -x[3]):
        if ns >= 2:
            print(f"{drug[:26]:<26}{ns:>5}{nm:>11}{nr:>12}{nc:>13}")
        t["sheets2"] += 1 if ns >= 2 else 0
        t["keys"] += nm; t["rec"] += nr; t["cls"] += nc
    print(f"\n약물 {len(summary)}개 중 적응증 시트가 2개 이상인 것 {t['sheets2']}개")
    print(f"여러 시트에 걸친 표현형 키 {t['keys']}개 중 권고문이 갈리는 것 {t['rec']}개"
          + (f" ({100*t['rec']/t['keys']:.1f}%)" if t["keys"] else "")
          + f", 권고등급이 갈리는 것 {t['cls']}개")

    p = out / "cpic_indication_divergence.tsv"
    with p.open("w", newline="") as f:
        w = csv.writer(f, delimiter="\t")
        w.writerow(["drug", "genes", "phenotype_key", "sheet", "classification", "recommendation"])
        w.writerows(rows)
    print(f"\n표: {p}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
