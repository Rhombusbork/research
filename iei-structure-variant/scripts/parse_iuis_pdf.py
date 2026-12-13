#!/usr/bin/env python3
"""IUIS 2024 유전형 분류 PDF(pdftotext -layout) → 유전자 CSV. v2.

OMIM(6자리)을 앵커로 잡고 그 왼쪽을 역파싱한다.
  [질환명] [유전자] [유전양식] OMIM ...
유전자·유전양식은 비어 있을 수 있고, 그때는 윗줄에서 찾는다.
"""
import csv
import re
import sys

INH_WORD = (r"AD/AR|AR/AD|AR or AD|AD or AR|AR and AD|AD and AR|"
            r"XL/somatic|GOF/LOF|XLR|XL|AR|AD|"
            r"DN|digenic|somatic|[Ss]poradic")
# 유전양식 + 선택적 수식어(GOF/LOF/DN) + 선택적 괄호 꼬리("XL (females")
INH_RE = re.compile(r"(?:^|\s)((?:" + INH_WORD + r")"
                    r"(?:\s+(?:GOF|LOF|DN))?"
                    r"(?:\s*\([^)]*\)?)?)\s*$")
# 유전자: 대문자/숫자 시작, 별표·괄호별칭 허용
GENE_RE = re.compile(r"(?:^|\s)([A-Z0-9][A-Za-z0-9orf./-]{1,18}"
                     r"(?:\s*\([A-Za-z0-9]+\))?)\*{0,2}\s*$")

TABLE = re.compile(r"^\s*Table (\d+)\.\s*(.+?)(?:\s*\(Continued\))?\s*$")
SUBSEC = re.compile(r"^\s{3,}(\d+[a-z]?\.\s+\S.*?)\s*$")
OMIM_RE = re.compile(r"\b(\d{6})\b")

NOT_GENE = {
    "Normal", "Low", "High", "Very", "Reduced", "Defective", "Decreased",
    "Increased", "Absent", "Table", "Disease", "Genetic", "OMIM", "NK", "Ig",
    "IgA", "IgM", "IgG", "IgE", "Downloaded", "Impaired", "Lack", "Mature",
    "Usually", "Not", "Alveolar", "All", "Some", "Most", "The", "and", "or",
}


def clean(s):
    return re.sub(r"\s+", " ", s).strip()


def parse(path_in):
    lines = open(path_in, encoding="utf-8", errors="replace").read().splitlines()
    rows = []
    table_no = table_name = None
    subsec = ""
    names = {}

    for i, raw in enumerate(lines):
        line = raw.replace("\x0c", "")

        m = TABLE.match(line)
        if m:
            table_no, table_name = m.group(1), clean(m.group(2))
            names[table_no] = table_name
            subsec = ""
            continue
        if table_no is None:
            continue

        # 참고문헌 구간에 들어가면 표 파싱을 멈춘다
        if re.search(r"https?://doi\.org|\bet al\.\s|\bdoi:", line):
            continue

        om = OMIM_RE.search(line)
        if not om:
            s = SUBSEC.match(line)
            if s and len(line.strip()) < 90:
                subsec = clean(s.group(1))
            continue

        left = line[:om.start()]
        # 1) 유전양식
        inh = ""
        mi = INH_RE.search(left)
        if mi:
            inh = clean(mi.group(1))
            left = left[:mi.start(1)]
        # 2) 유전자
        gene = ""
        mg = GENE_RE.search(left.rstrip("* "))
        if mg:
            cand = clean(mg.group(1))
            if cand not in NOT_GENE and not cand.isdigit():
                gene = cand
                left = left[:mg.start(1)]
        # 3) 이 줄에 유전자가 없으면 윗줄에서 (OMIM 없는 줄만)
        if not gene:
            for back in range(1, 5):
                j = i - back
                if j < 0:
                    break
                prev = lines[j].replace("\x0c", "")
                if OMIM_RE.search(prev) or not prev.strip():
                    continue
                seg = prev[:om.start()] if len(prev) > om.start() else prev
                mg2 = GENE_RE.search(seg.rstrip("* "))
                if mg2:
                    c = clean(mg2.group(1))
                    if c not in NOT_GENE and not c.isdigit() and c.upper() == c:
                        gene = c
                        break
        # 4) 병합 셀: 유전자 칸이 비면 "위와 같음" → 같은 표의 직전 행 유전자를 승계
        inherited_gene = False
        if not gene and rows and rows[-1]["iuis_table"] == table_no:
            gene = rows[-1]["gene_raw"]
            inherited_gene = True
        if not gene:
            continue

        disease = clean(left)
        if not disease:
            for back in range(1, 4):
                j = i - back
                if j < 0:
                    break
                p = clean(lines[j][:40])
                if p and not OMIM_RE.search(lines[j]):
                    disease = p
                    break

        g_clean = re.sub(r"\s*\(.*\)$", "", gene).strip().rstrip("/-")
        is_del = bool(re.search(r"del|^[0-9]", g_clean, re.I)) and not re.match(r"^[A-Z]+[0-9]*$", g_clean)
        rows.append({
            "is_gene": "" if is_del else "1",
            "gene": g_clean,
            "gene_raw": gene,
            "disease": disease,
            "inheritance": inh,
            "omim": om.group(1),
            "iuis_table": table_no,
            "iuis_category": table_name,
            "iuis_subsection": subsec,
            "gene_inherited": "1" if inherited_gene else "",
        })
    return rows, names


# 파서가 잘못 읽은 행의 보정표 (2026-12-13, iuis_2024_fulltext.txt와 손으로 대조)
#   키: 파서가 낸 gene 토큰 → (실제 유전자, 유전 양식 덮어쓰기 또는 None) / None = 행 삭제
CORRECTIONS = {
    "GOF": ("PIK3CD", "AD GOF"),     # "Activated p110δ syndrome  PIK3CD GOF  AD  615513": 유전자 칸이 'PIK3CD GOF'
    "AD": ("PLCG2", "AD GOF/LOF"),   # "APLAID ... Missense variants PLCG2  AD GOF/LOF  614878"
    "DN": ("PSMB4", "AR or digenic"),  # "PSMB4 AR or digenic  617591" (PRAAS3); 유전 양식 칸이 'digenic'만 남음
    "HMOX": ("HMOX1", None),         # "HMOX  AR  141250" HO-1 결핍
    "IL-1R1": ("IL1R1", None),       # LIRSA/CRMO3, HGNC 기호 IL1R1
    "PSEN": ("PSEN1", None),         # 화농성 한선염 613737 (PSEN1)
    "T178P": ("IRF8", "AR"),         # 'AR 226990'은 IRF8 AR 결핍 행(원문 l.2641); 유전자 칸에 위 행의 CYBB 변이 표기가 잡힘 (검토 지적으로 수정)
    "OTUL": None,                    # 참고문헌 DOI 조각(".3389/fimmu.2024.") → 삭제
}
# OMIM 칸이 'NA'라 앵커를 못 잡는 행을 손으로 추가
MANUAL_ROWS = [
    {"gene": "IKZF1", "gene_raw": "IKZF1", "disease": "IKAROS GOF", "inheritance": "AD GOF", "omim": "NA",
     "iuis_table": "4", "iuis_category": "Diseases of immune dysregulation", "iuis_subsection": "",
     "gene_inherited": ""},   # 원문 l.2025, Table 4 (Continued) 구간
]


def apply_corrections(rows):
    out = []
    for r in rows:
        if r["gene"] in CORRECTIONS:
            c = CORRECTIONS[r["gene"]]
            if c is None:
                continue
            r = dict(r, gene=c[0], is_gene="1")
            if c[1]:
                r["inheritance"] = c[1]
        out.append(r)
    for m in MANUAL_ROWS:
        out.append(dict(m, is_gene="1"))
    # 한 행이 두 줄로 나뉘어 질환명이 쪼개진 경우 (2026-12-13, S0 README에 미룬 결함으로 기록했던 것)
    #   원문 Table 2: "Loeys–Dietz syndrome (TGFBR deficiency)  TGFBR1 / TGFBR2  AD"
    for r in out:
        if r["gene"] in ("TGFBR1", "TGFBR2", "SMAD3") and r["disease"] in ("Loeys–Dietz syndrome (TGFBR", "deficiency)"):
            r["disease"] = "Loeys–Dietz syndrome (TGFBR deficiency)"
            r["inheritance"] = r["inheritance"] or "AD"
    return out


def main(path_in, path_out):
    rows, names = parse(path_in)
    rows = apply_corrections(rows)
    uniq, seen = [], set()
    for r in rows:
        k = (r["gene"], r["omim"], r["inheritance"])   # 같은 OMIM의 GOF·LOF 행을 모두 남긴다
        if k in seen:
            continue
        seen.add(k)
        uniq.append(r)

    cols = ["gene", "is_gene", "gene_raw", "disease", "inheritance", "omim",
            "iuis_table", "iuis_category", "iuis_subsection", "gene_inherited"]
    with open(path_out, "w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=cols)
        w.writeheader()
        w.writerows(uniq)

    genes = {r["gene"] for r in uniq}
    print(f"행 {len(rows)} → 중복제거 {len(uniq)} · 고유 유전자 {len(genes)}")
    print()
    for t in sorted(names, key=int):
        sub = [r for r in uniq if r["iuis_table"] == t]
        print(f"  Table {t:>2}  행 {len(sub):>3}  유전자 {len({r['gene'] for r in sub}):>3}  {names[t][:46]}")


if __name__ == "__main__":
    main(sys.argv[1], sys.argv[2])
