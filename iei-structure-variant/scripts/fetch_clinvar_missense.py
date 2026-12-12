#!/usr/bin/env python3
"""ClinVar에서 유전자별 미스센스 변이와 임상 분류를 모은다. 표준 라이브러리만.

- 유전자의 ClinVar 레코드 전체를 esummary로 받아 로컬에서 거른다
  (ClinVar esearch의 consequence 필터는 [All Fields] 문자열 매칭이라 믿지 않는다).
- 남기는 것: 단일 유전자 레코드, molecular_consequence에 "missense variant",
  제목의 p.Xxx###Yyy 표기(기준 전사체의 단백질 변화).
- 분류 묶음: P/LP → "pathogenic", B/LB → "benign", 나머지(VUS, conflicting 등) → "other".

사용:
    python3 fetch_clinvar_missense.py RAG1 RAG2 --out results/<날짜>_<주제>/clinvar_missense.tsv
"""
import argparse
import csv
import json
import os
import re
import time
import urllib.parse
import urllib.request

UA = "iei-structure-study/0.1 (academic research)"
EUTILS = "https://eutils.ncbi.nlm.nih.gov/entrez/eutils"
PAUSE = 0.4          # API 키 없이 초당 3회 이하
AA3 = {"Ala": "A", "Arg": "R", "Asn": "N", "Asp": "D", "Cys": "C", "Gln": "Q",
       "Glu": "E", "Gly": "G", "His": "H", "Ile": "I", "Leu": "L", "Lys": "K",
       "Met": "M", "Phe": "F", "Pro": "P", "Ser": "S", "Thr": "T", "Trp": "W",
       "Tyr": "Y", "Val": "V"}
PCHANGE = re.compile(r"\(p\.([A-Z][a-z]{2})(\d+)([A-Z][a-z]{2})\)")


def get_json(url, retries=5):
    for a in range(retries):
        try:
            req = urllib.request.Request(url, headers={"User-Agent": UA})
            with urllib.request.urlopen(req, timeout=60) as r:
                return json.loads(r.read().decode())
        except Exception:
            if a == retries - 1:
                raise
            time.sleep(2 * 2 ** a)


def search_ids(gene):
    term = urllib.parse.quote(f"{gene}[gene]")
    d = get_json(f"{EUTILS}/esearch.fcgi?db=clinvar&retmode=json&retmax=10000&term={term}")
    return d["esearchresult"]["idlist"]


def summaries(ids, chunk=200):
    for i in range(0, len(ids), chunk):
        time.sleep(PAUSE)
        d = get_json(f"{EUTILS}/esummary.fcgi?db=clinvar&retmode=json&id="
                     + ",".join(ids[i:i + chunk]))
        for uid in d["result"]["uids"]:
            yield d["result"][uid]


def bucket(desc):
    s = desc.lower()
    if "conflicting" in s:
        return "other"
    if s in ("pathogenic", "likely pathogenic", "pathogenic/likely pathogenic"):
        return "pathogenic"
    if s in ("benign", "likely benign", "benign/likely benign"):
        return "benign"
    return "other"


def collect(gene):
    ids = search_ids(gene)
    rows, n_all = [], 0
    for r in summaries(ids):
        n_all += 1
        syms = {g["symbol"] for g in r.get("genes", [])}
        if syms != {gene}:
            continue
        if "missense variant" not in r.get("molecular_consequence_list", []):
            continue
        m = PCHANGE.search(r.get("title", ""))
        if not m or m.group(1) not in AA3 or m.group(3) not in AA3:
            continue
        gc = r.get("germline_classification", {}) or {}
        desc = gc.get("description", "")
        rows.append({
            "gene": gene,
            "clinvar_uid": r["uid"],
            "accession": r.get("accession", ""),
            "title": r["title"],
            "transcript": r["title"].split("(")[0],
            "wt": AA3[m.group(1)],
            "pos": int(m.group(2)),
            "mut": AA3[m.group(3)],
            "classification": desc,
            "review_status": gc.get("review_status", ""),
            "class_group": bucket(desc),
        })
    return rows, len(ids), n_all


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("genes", nargs="+")
    ap.add_argument("--out", required=True)
    a = ap.parse_args()
    os.makedirs(os.path.dirname(os.path.abspath(a.out)), exist_ok=True)

    allrows = []
    for g in a.genes:
        rows, n_ids, n_sum = collect(g)
        cnt = {}
        for r in rows:
            cnt[r["class_group"]] = cnt.get(r["class_group"], 0) + 1
        print(f"{g}: ClinVar 레코드 {n_ids} (요약 {n_sum}) → 단일유전자 미스센스 {len(rows)} {cnt}")
        allrows += rows

    with open(a.out, "w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=list(allrows[0].keys()), delimiter="\t")
        w.writeheader()
        w.writerows(allrows)
    print(f"저장: {a.out} ({len(allrows)}행)")


if __name__ == "__main__":
    main()
