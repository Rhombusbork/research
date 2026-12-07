"""후보 유전자별 문헌 지형을 Europe PMC로 측정한다.

사용:  python3 genes.py > ../round1/genes_YYYY-MM-DD.tsv

재는 것 (모두 Europe PMC hitCount):
  all        유전자 언급 논문 전체 (TITLE_ABS)
  pgx        약물유전체 맥락
  calling    * 대립유전자/디플로타입 호출(=분류) 맥락   <- 이 주제의 모집단
  ngs        시퀀싱 기반 유전형 결정
  bench      소프트웨어 비교·일치도 평가              <- 이미 답이 나온 양
  recent3    calling 중 최근 3년(2024-)              <- 지금 살아있는 주제인가
  ea         동아시아 인구 맥락
  sv         구조변이·CNV 맥락                        <- 계산 난이도
  tools      공개 호출 도구 이름과 같이 언급된 논문    <- 도구가 실제로 이 유전자에 쓰이나

해석: bench/calling 이 낮고 sv/calling 과 ea/calling 이 높은 유전자가 빈 자리다.
"""
import json, sys, time, urllib.parse, urllib.request
from concurrent.futures import ThreadPoolExecutor

EPMC = "https://www.ebi.ac.uk/europepmc/webservices/rest/search?"
THIS_YEAR = time.localtime().tm_year

GENES = [
    # 지시서의 초기 후보
    "CYP2D6", "CYP2C19", "CYP2C9", "CYP2A6", "CYP3A5",
    "DPYD", "TPMT", "NUDT15", "SLCO1B1", "UGT1A1",
    # 내가 추가한 후보 (star allele 체계 또는 CPIC 지침 보유)
    "CYP2B6", "CYP4F2", "VKORC1", "NAT2", "G6PD",
    "CYP3A4", "CYP1A2", "ABCG2", "CACNA1S", "RYR1",
    "GSTM1", "SULT1A1", "CES1", "CYP2E1", "HLA-B",
]

CALL = ('("star allele" OR "star alleles" OR diplotype OR diplotypes '
        'OR haplotyping OR "allele calling" OR "genotype calling" '
        'OR "genotype imputation" OR "phenotype prediction")')
NGS = ('("whole genome sequencing" OR "whole-genome sequencing" OR "whole exome" '
       'OR "next-generation sequencing" OR "long-read" OR nanopore OR PacBio)')
BENCH = '(concordance OR benchmark OR benchmarking OR "performance evaluation" OR accuracy OR agreement)'
EA = '("East Asian" OR Korean OR Koreans OR Japanese OR Chinese OR Han OR Asian)'
SV = ('("copy number" OR "copy-number" OR CNV OR "structural variant" OR "gene conversion" '
      'OR hybrid OR duplication OR deletion OR "tandem")')
TOOLS = '("Aldy" OR "Cyrius" OR "StellarPGx" OR "PharmCAT" OR "PyPGx" OR "Stargazer" OR "Astrolabe" OR "Constellation")'


def get(url, tries=4):
    for i in range(tries):
        try:
            req = urllib.request.Request(url, headers={"User-Agent": "pgx-survey-script"})
            with urllib.request.urlopen(req, timeout=90) as r:
                return json.load(r)
        except Exception:
            time.sleep(2 * (i + 1))
    return None


def count(query):
    p = {"query": query, "format": "json", "pageSize": 1, "resultType": "lite"}
    d = get(EPMC + urllib.parse.urlencode(p))
    return d["hitCount"] if d else None


def measure(gene):
    g = f'TITLE_ABS:"{gene}"'
    calling = f"{g} AND {CALL}"
    row = {
        "gene": gene,
        "all": count(g),
        "pgx": count(f"{g} AND (pharmacogenomic* OR pharmacogenetic*)"),
        "calling": count(calling),
        "ngs": count(f"{g} AND {NGS} AND (genotyp* OR diplotype OR allele)"),
        "bench": count(f"{calling} AND {BENCH}"),
        "recent3": count(f"{calling} AND PUB_YEAR:[{THIS_YEAR - 2} TO {THIS_YEAR}]"),
        "ea": count(f"{g} AND {EA} AND (allele OR genotyp* OR polymorphism*)"),
        "sv": count(f"{g} AND {SV} AND (allele OR genotyp*)"),
        "tools": count(f'"{gene}" AND {TOOLS}'),
    }
    return row


def main():
    with ThreadPoolExecutor(max_workers=4) as ex:
        rows = list(ex.map(measure, GENES))
    cols = ["gene", "all", "pgx", "calling", "ngs", "bench", "recent3", "ea", "sv", "tools"]
    print("\t".join(cols))
    for r in rows:
        print("\t".join(str(r[c]) for c in cols))


if __name__ == "__main__":
    main()
