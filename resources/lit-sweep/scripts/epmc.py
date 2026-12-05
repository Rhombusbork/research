"""Europe PMC 전문 검색으로 '내가 할 만한' 논문을 모은다.

핵심: 전문(full text)에 공개 코드·데이터 링크가 있는 2026년 논문만 남긴다.
EPMC는 전문 검색을 지원하므로 "github.com" 같은 문자열로 직접 걸러낼 수 있다.

사용: python3 -I epmc.py > ../round2/epmc_<날짜>.tsv
"""
import json, sys, time, urllib.parse, urllib.request

E = "https://www.ebi.ac.uk/europepmc/webservices/rest/search?"

# 공개 코드·데이터 신호 (전문 검색)
OPEN = '("github.com" OR "zenodo" OR "figshare" OR "osf.io" OR "gitlab.com")'
# 2026년, 오픈액세스
BASE = f'{OPEN} AND (FIRST_PDATE:[2026-01-01 TO 2026-12-31]) AND OPEN_ACCESS:Y'

# 사용자가 할 만한 영역. 각 축은 "공개 데이터로 되는 일"에 맞춰 잡았다.
AXES = {
 "pgx_calling":   '("star allele" OR diplotype OR "pharmacogenom*") AND (concordance OR benchmark OR "allele calling" OR genotyping)',
 "pgx_clinical":  '(pharmacogenom* OR pharmacogenet*) AND (CPIC OR DPWG OR "clinical implementation" OR "drug label")',
 "pkpd_model":    '("population pharmacokinetic*" OR PBPK OR "pharmacometric*" OR "precision dosing" OR "therapeutic drug monitoring")',
 "pkpd_data":     '(pharmacokinetic*) AND ("open data" OR "publicly available data" OR "data availability" OR digitiz*)',
 "causal_rwd":    '("target trial" OR "negative control outcome" OR "mendelian randomi*" OR "causal inference") AND (replicat* OR sensitivity OR robustness OR "E-value")',
 "pharmacovig":   '(FAERS OR JADER OR VigiBase OR pharmacovigilance) AND (disproportionality OR "signal detection" OR replicat*)',
 "llm_pharma":    '("large language model*" OR LLM OR "GPT-4" OR "foundation model") AND (pharmac* OR prescrib* OR medication OR dosing)',
 "chem_tox":      '(QSAR OR "read-across" OR nitrosamine OR "in silico tox*" OR "ICH M7") AND (valid* OR benchmark OR concordance)',
 "mimic_icu":     '(MIMIC-IV OR MIMIC-III OR eICU OR PhysioNet) AND (medication OR drug OR pharmac* OR dosing)',
 "bench_meta":    '("benchmark*" OR "external validation" OR "independent evaluation" OR reproducib*) AND (pharmac* OR genomic* OR clinical)',
 "repro_meta":    '("research on research" OR meta-research OR "reporting quality" OR "code availability" OR "reproducibility crisis")',
 "trial_design":  '("dose optimi*" OR "Project Optimus" OR "exposure-response" OR bioequivalen*)',
}

def get(u, tries=4):
    for i in range(tries):
        try:
            r = urllib.request.Request(u, headers={"User-Agent":"lit-sweep"})
            with urllib.request.urlopen(r, timeout=60) as f:
                return json.load(f)
        except Exception:
            time.sleep(1.5*(i+1))
    return None

def search(q, n=100):
    out, cur = [], "*"
    while len(out) < n:
        p = {"query": q, "format":"json", "pageSize": min(100, n-len(out)),
             "resultType":"core", "cursorMark": cur, "sort":"CITED desc"}
        d = get(E + urllib.parse.urlencode(p))
        if not d: break
        res = d.get("resultList",{}).get("result",[])
        if not res: break
        out += res
        nc = d.get("nextCursorMark")
        if not nc or nc == cur: break
        cur = nc
        time.sleep(0.2)
    return out

if __name__ == "__main__":
    print("\t".join(["axis","year","journal","cited","pmid","doi","title"]))
    for axis, q in AXES.items():
        full = f"({q}) AND {BASE}"
        res = search(full, n=60)
        print(f"# {axis}: {len(res)}건", file=sys.stderr)
        for r in res:
            print("\t".join([
                axis, str(r.get("pubYear","")),
                (r.get("journalInfo",{}).get("journal",{}) or {}).get("title","")[:40],
                str(r.get("citedByCount",0)), str(r.get("pmid","")),
                str(r.get("doi","")), (r.get("title","") or "").replace("\t"," ")[:150]]))
        sys.stdout.flush()
