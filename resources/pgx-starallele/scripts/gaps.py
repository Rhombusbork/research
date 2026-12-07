"""연구 방향 후보별로 '이미 찬 자리'의 양을 센다. 후보를 고르기 전에 반증을 먼저 센다."""
import json, urllib.parse, urllib.request, time
from concurrent.futures import ThreadPoolExecutor
EPMC = "https://www.ebi.ac.uk/europepmc/webservices/rest/search?"
def get(u):
    for i in range(4):
        try:
            r = urllib.request.Request(u, headers={"User-Agent": "pgx-survey-script"})
            with urllib.request.urlopen(r, timeout=90) as f: return json.load(f)
        except Exception: time.sleep(2*(i+1))
    return None
def count(q):
    d = get(EPMC + urllib.parse.urlencode({"query": q, "format": "json", "pageSize": 1, "resultType": "lite"}))
    return d["hitCount"] if d else None

PROBES = {
  # 방향 후보: 정의 버전 드리프트
  "ver_pharmvar_change": '"PharmVar" AND (version OR release OR update) AND (discordan* OR reclassif* OR "changed call" OR instability)',
  "ver_defn_version": '"allele definition" AND (version OR versioning) AND pharmacogen*',
  "ver_tool_version": '("PharmCAT" OR "PyPGx" OR "Aldy" OR "StellarPGx") AND ("software version" OR "version differences" OR reproducib*)',
  "repro_general": 'pharmacogenom* AND ("star allele" OR diplotype) AND (reproducib* OR "re-analysis" OR rerun)',
  # 방향 후보: 희귀 대립유전자
  "rare_allele": '("star allele" OR diplotype) AND (rare OR novel OR "uncharacterized") AND (caller OR calling OR genotyping) AND pharmacogen*',
  "nocall": '("no call" OR "no-call" OR "failed call" OR indeterminate) AND diplotype AND pharmacogen*',
  # 방향 후보: 인구 층화
  "pop_strat": '("star allele" OR diplotype) AND (ancestry OR population) AND (concordance OR accuracy OR bias) AND (caller OR calling OR tool*)',
  "ea_bench": '("East Asian" OR Korean OR Japanese OR Chinese OR Vietnamese) AND ("star allele" OR diplotype) AND (concordance OR benchmark OR accuracy) AND (caller OR tool* OR software)',
  "korea_pgx_wgs": '(Korean OR Korea) AND pharmacogen* AND ("whole genome sequencing" OR "whole-genome sequencing") AND (allele OR diplotype)',
  # 방향 후보: 유전자별 빈자리
  "ugt1a1_call": 'TITLE_ABS:"UGT1A1" AND (diplotype OR "star allele" OR "allele calling" OR genotyping) AND ("TA repeat" OR "TA-repeat" OR repeat OR "*28" OR promoter)',
  "ugt1a1_tool": '"UGT1A1" AND ("PharmCAT" OR "PyPGx" OR "Aldy" OR "StellarPGx") AND (concordance OR accuracy OR benchmark)',
  "cyp2a6_tool": '"CYP2A6" AND ("PharmCAT" OR "PyPGx" OR "Aldy" OR "StellarPGx" OR "Stargazer") AND (concordance OR accuracy OR benchmark)',
  "cyp2a6_sv": 'TITLE_ABS:"CYP2A6" AND (hybrid OR "CYP2A7" OR "copy number" OR deletion OR conversion) AND (genotyp* OR allele)',
  "nudt15_tool": '"NUDT15" AND ("PharmCAT" OR "PyPGx" OR "Aldy" OR "StellarPGx") AND (concordance OR accuracy OR benchmark)',
  "dpyd_tool": '"DPYD" AND ("PharmCAT" OR "PyPGx" OR "Aldy" OR "StellarPGx") AND (concordance OR accuracy OR benchmark)',
  "g6pd_tool": '"G6PD" AND ("PharmCAT" OR "PyPGx" OR "Aldy" OR "StellarPGx") AND (concordance OR accuracy OR benchmark)',
  # 참조 데이터
  "getrm_asian": '"GeT-RM" AND (Asian OR Japanese OR Chinese OR Korean)',
  "1kgp_pgx": '("1000 Genomes" OR "1KGP") AND ("star allele" OR diplotype) AND pharmacogen*',
  "longread_pgx": '("long-read" OR nanopore OR PacBio OR "HiFi") AND ("star allele" OR diplotype) AND pharmacogen*',
}
def run(kv):
    k, q = kv
    return [k, count(q), count(f"({q}) AND PUB_YEAR:[2024 TO 2026]")]
with ThreadPoolExecutor(max_workers=4) as ex:
    rows = list(ex.map(run, PROBES.items()))
print("probe\tall\trecent_2024_26")
for r in rows: print("\t".join(str(x) for x in r))
