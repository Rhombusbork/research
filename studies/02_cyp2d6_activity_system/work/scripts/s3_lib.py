"""S3 공통: 입력 적재, 디플로타입 파싱, 두 체계 점수 계산.

규칙 원문은 results/2026-12-11_s3_reclassification/RULES.md (실행 전 고정).
"""
import csv, pathlib, re

W = pathlib.Path("studies/02_cyp2d6_activity_system/work")
GENO = pathlib.Path("resources/lit-sweep/round2/pkdb_genotype_rows.tsv")

# RULES.md §8 — S1 결과에서 고정
SUBSTRATE = {}
for s in ["Abduljalil2010", "Chen2017", "Dorado2017", "Gaedigk2013", "Qiu2016",
          "Streetman1999", "Schoedel2012"]:
    SUBSTRATE[s] = "dextromethorphan"
for s in ["Bae2014", "Jin2008", "Donzelli2014"]:
    SUBSTRATE[s] = "metoprolol"
for s in ["Tseng1996", "Molanaei2010", "Wu2014"]:
    SUBSTRATE[s] = "codeine"

# RULES.md §5 — 추가 복제 1개의 기여 비율 (CEPAM CNV 추정치)
CNV_EXTRA = {"apa_limited": 0.684, "apa_nolimit": 0.671}

ALLELE_RE = re.compile(r"^(\*\d+)(?:x(2|N))?$")
CPIC_CAT = {"Poor Metabolizer": "PM", "Intermediate Metabolizer": "IM",
            "Normal Metabolizer": "NM", "Ultrarapid Metabolizer": "UM"}


def num(x):
    try:
        return float(x)
    except (TypeError, ValueError):
        return None


def num_ge(x):
    """CPIC는 복제수 미확정 디플로타입의 활성점수를 '≥4.0' 꼴로 준다 → 하한값을 쓴다 (RULES 변경 1)."""
    if isinstance(x, str) and x.startswith("≥"):
        return num(x[1:])
    return num(x)


def category(score):
    """RULES.md §6 — CPIC 합의안 활성점수 경계를 양쪽에 같은 숫자로 적용."""
    if score is None:
        return None
    if score == 0:
        return "PM"
    if score < 1.25:
        return "IM"
    if score <= 2.25:
        return "NM"
    return "UM"


def load_geno():
    rows = []
    with GENO.open(encoding="utf-8", errors="replace") as f:
        for r in csv.DictReader(f, delimiter="\t"):
            if (r["measurement_type"] or "").lower() == "cyp2d6 genotype":
                rows.append(r)
    return rows


def load_cpic():
    out = {}
    with (W / "data/cpic_cyp2d6_diplotype.tsv").open() as f:
        for r in csv.DictReader(f, delimiter="\t"):
            out[r["diplotype"]] = (num_ge(r["totalactivityscore"]), r["generesult"])
    return out


def load_apa():
    out = {}
    with (W / "data/activity_tables.tsv").open() as f:
        for r in csv.DictReader(f, delimiter="\t"):
            out[r["allele"]] = {k: num(r[k]) for k in ("apa_limited", "apa_nolimit")}
    return out


def parse_diplotype(dip):
    """'*1/*2x2' -> [('*1', None), ('*2', '2')]. 실패하면 None."""
    parts = (dip or "").split("/")
    if len(parts) != 2:
        return None
    out = []
    for p in parts:
        m = ALLELE_RE.match(p.strip())
        if not m:
            return None
        out.append((m.group(1), m.group(2)))
    return out


def copies(copy_tag, n_unknown):
    """복제 수. None -> 1, 'x2' -> 2, 'xN' -> 주 분석 2 / 민감도 n_unknown."""
    if copy_tag is None:
        return 1
    if copy_tag == "2":
        return 2
    return n_unknown


def cpic_key(alleles, cpic, n_unknown):
    """CPIC 표에서 실제로 맞은 조회 키. 산출물에 남겨 사후 감사가 가능하게 한다."""
    def key(a, tag):
        n = copies(tag, n_unknown)
        if n == 1:
            return a
        return f"{a}x2" if n == 2 else f"{a}x≥3"
    a, b = key(*alleles[0]), key(*alleles[1])
    for k in (f"{a}/{b}", f"{b}/{a}"):
        if k in cpic:
            return k
    return None


def cpic_score(alleles, cpic, n_unknown):
    """CPIC 표의 문자열로 조회한다. 손으로 합산하지 않는다 (S2 메모)."""
    k = cpic_key(alleles, cpic, n_unknown)
    return cpic[k] if k else (None, None)


def apa_score(alleles, apa, col, n_unknown):
    """RULES.md §5 — APA/100의 합. 추가 복제는 첫 복제의 68.4%(limited)."""
    total = 0.0
    for a, tag in alleles:
        v = apa.get(a, {}).get(col)
        if v is None:
            return None
        total += v * (1 + CNV_EXTRA[col] * (copies(tag, n_unknown) - 1)) / 100
    return round(total, 4)
