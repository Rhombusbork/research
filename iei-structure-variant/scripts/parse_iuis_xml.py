#!/usr/bin/env python3
"""IUIS 2024 분류표를 PDF 텍스트가 아니라 **논문 XML의 표 구조**에서 읽는다.

왜 필요한가: `parse_iuis_pdf.py`는 OMIM 6자리를 앵커로 쓰기 때문에 **OMIM 없는 행을 구조적으로 못 본다**
(`iei_todo.md` B항). 고유 유전자 476개에서 멈춰 있었다. Europe PMC가 같은 논문의 전문 XML을 공개하므로
표의 `Genetic defect` 열을 직접 읽으면 앵커가 필요 없다.

출처: Poli et al., J Hum Immun 2025, doi:10.70962/jhi.20250003 (PMC12829761, open access)
      https://www.ebi.ac.uk/europepmc/webservices/rest/PMC12829761/fullTextXML

주의: 이 스크립트는 `data/iuis_2024_genes.csv`를 **덮어쓰지 않는다.** 그 파일은 S0·S1·H1의 입력이고,
H1 결과를 본 뒤 패널을 바꾸면 1차 검정의 모집단이 달라진다(설계: 결과를 본 뒤 정의를 바꾸지 않는다).
새 목록은 별도 파일로 내보내고, 차이만 보고한다.

사용:
    python3 scripts/parse_iuis_xml.py --outdir results/2026-12-13_iuis-xml-parse
"""
import argparse
import csv
import html
import os
import re
import urllib.request

PMCID = "PMC12829761"
URL = f"https://www.ebi.ac.uk/europepmc/webservices/rest/{PMCID}/fullTextXML"
UA = "iei-structure-study/0.1 (academic research)"
HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)

# 유전자가 아닌 항목 (염색체 결손, 표현형모사 표의 자가항체·체세포 변이).
NOT_GENE = re.compile(r"del|^Del|^\d+[pq]\d|chromosom|^AutoAb|^Somatic|^Unknown", re.I)
OMIM_CELL = re.compile(r"^\d{6}$")
# 유전양식 표기는 "AR or AD", "AD GOF/LOF", "XL/somatic mutations"처럼 형태가 다양하다.
# 그래서 유전양식을 분류하는 대신 **유전자 기호처럼 생긴 칸**을 찾는다.
GENE_LIKE = re.compile(r"^[A-Z][A-Z0-9]*(orf)?[A-Z0-9.\-]*$")
INH_CELL = re.compile(r"^(AD|AR|XL|XLR|DN|GOF|LOF|somatic|sporadic|digenic|mutations?|"
                      r"or|and|females|may|be|affected|[/,()\s])+$", re.I)


def gene_like(c):
    return bool(GENE_LIKE.match(c)) and 2 <= len(c) <= 18 and not OMIM_CELL.match(c)


def strip(x):
    return re.sub(r"\s+", " ", html.unescape(re.sub(r"<[^>]+>", " ", x))).strip()


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--outdir", required=True)
    ap.add_argument("--xml", help="미리 받아 둔 XML (없으면 내려받는다)")
    a = ap.parse_args()
    os.makedirs(a.outdir, exist_ok=True)

    if a.xml and os.path.exists(a.xml):
        s = open(a.xml, encoding="utf-8").read()
    else:
        req = urllib.request.Request(URL, headers={"User-Agent": UA})
        with urllib.request.urlopen(req, timeout=120) as r:
            s = r.read().decode("utf-8", "replace")
        open(os.path.join(a.outdir, "iuis_fulltext.xml"), "w", encoding="utf-8").write(s)

    rows, tables = [], 0
    for tw in re.findall(r"<table-wrap\b.*?</table-wrap>", s, re.S):
        cap = strip(re.search(r"<caption>.*?</caption>", tw, re.S).group(0)) if "<caption>" in tw else ""
        # 머리글은 <thead>의 마지막 행에서만 읽는다. 표 전체에서 <th>를 긁으면
        # 다단 머리글이 섞여 열 번호가 어긋난다(표마다 열 순서가 다르다).
        th = re.search(r"<thead>(.*?)</thead>", tw, re.S)
        hrows = re.findall(r"<tr>(.*?)</tr>", th.group(1), re.S) if th else []
        hdr = [strip(h) for h in re.findall(r"<th[^>]*>(.*?)</th>", hrows[-1], re.S)] if hrows else []
        if not any(h.lower().startswith("genetic defect") for h in hdr):
            continue
        tables += 1
        gi = next(i for i, h in enumerate(hdr) if h.lower().startswith("genetic defect"))
        di = next((i for i, h in enumerate(hdr) if h.lower() == "disease"), None)
        ii = next((i for i, h in enumerate(hdr) if h.lower().startswith("inherit")), None)
        oi = next((i for i, h in enumerate(hdr) if h.lower().startswith("omim")), None)
        sub = ""
        for tr in re.findall(r"<tr>(.*?)</tr>", tw, re.S):
            cells = [strip(c) for c in re.findall(r"<td[^>]*>(.*?)</td>", tr, re.S)]
            if not cells:
                continue
            if len(cells) == 1:                       # 소절 제목 행
                sub = cells[0]
                continue
            # 질환명 칸이 rowspan으로 묶이면 연속 행은 열이 밀린다(NCF1 행은 칸 2개).
            # 그래서 고정 색인 대신 OMIM(6자리)·유전양식 칸을 찾아 유전자 칸을 역산한다.
            oj = next((j for j, c in enumerate(cells) if OMIM_CELL.match(c)), None)
            cand = cells[:oj] if oj is not None else cells
            cand = [re.sub(r"[*†‡]+$", "", c).strip() for c in cand]       # 각주 표시 제거
            k = next((j for j in range(len(cand) - 1, -1, -1)
                      if gene_like(cand[j]) and not INH_CELL.match(cand[j])), None)
            if k is None:
                # "Missense variants PLCG2 Small intragenic deletions"처럼 설명문에 섞인 경우
                toks = [w for c in cand for w in re.findall(r"\b[A-Z][A-Z0-9]{1,17}\b", c)
                        if gene_like(w) and not INH_CELL.match(w)]
                if not toks:
                    continue
                gene, k = toks[0], len(cand) - 1
            else:
                gene = cand[k]

            if not gene or gene in ("-", "--", "NA", "Unknown"):
                continue
            # 열이 어긋난 행만 버린다. 접두사 매칭을 쓰면 ADA·ADAM17·ARF1·ARPC1B처럼
            # AD/AR로 시작하는 진짜 유전자가 유전양식으로 오인돼 사라진다.
            if OMIM_CELL.match(gene) or INH_CELL.match(gene):
                continue
            rows.append({
                "gene_raw": gene,
                "is_gene": int(not NOT_GENE.search(gene)),
                "disease": cells[0] if k > 0 else "",
                "inheritance": next((c for c in cells[k + 1:k + 3] if INH_CELL.match(c)), ""),
                "omim": cells[oj] if oj is not None else "",
                "n_cells": len(cells), "gene_col": k,
                "table_caption": cap[:120], "subsection": sub,
            })

    out = os.path.join(a.outdir, "iuis_2024_genes_from_xml.csv")
    with open(out, "w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=list(rows[0].keys()))
        w.writeheader(); w.writerows(rows)

    genes = {r["gene_raw"] for r in rows if r["is_gene"]}
    # 한 칸에 여러 유전자가 적힌 경우를 분리해 센다
    split = set()
    for g in genes:
        for x in re.split(r"[,/;]| and ", g):
            x = re.sub(r"[*†‡]+$", "", x).strip()
            if x and not re.fullmatch(r"\d{6}", x):
                split.add(x)
    print(f"[XML] 표 {tables}개 · 행 {len(rows)} · 유전자 칸 {len(genes)} · 분리 후 {len(split)}")

    old = os.path.join(ROOT, "data", "iuis_2024_genes.csv")
    if os.path.exists(old):
        og = {r["gene"] for r in csv.DictReader(open(old, encoding="utf-8")) if r.get("gene")}
        new_only = sorted(split - og)
        gone = sorted(og - split)
        print(f"[비교] 기존 CSV 유전자 {len(og)} · XML에만 {len(new_only)} · 기존에만 {len(gone)}")
        print(f"[비교] XML에만 있는 것: {', '.join(new_only)}")
        print(f"[비교] 기존에만 있는 것: {', '.join(gone[:40])}" + (" …" if len(gone) > 40 else ""))
        with open(os.path.join(a.outdir, "diff_vs_pdf_parse.tsv"), "w", newline="") as f:
            w = csv.writer(f, delimiter="\t"); w.writerow(["gene", "where"])
            w.writerows([[g, "xml_only"] for g in new_only] + [[g, "pdf_only"] for g in gone])
    print(f"저장: {out}")


if __name__ == "__main__":
    main()
