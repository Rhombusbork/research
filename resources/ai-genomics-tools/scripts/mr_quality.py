"""절차 E6 (결과의 가치): 한 도구를 쓴 논문 중 '보완 근거가 붙은' 비율을 잰다. 4-1 MR 축용.

사용:  python3 -I mr_quality.py 2025 2026
기준 집합 = TwoSampleMR 또는 MR-Base를 언급한 논문
보완 근거 신호 = colocalization, 독립 반복(replication), 약물 표적, 다변수 MR, 실험 검증
대형·고속 게재 학술지 비율 = MR 양산 논문이 몰린다고 사설들이 지목한 학술지들 (아래 목록)

해석: 보완 근거 비율이 낮고 대형·고속 학술지 비율이 높을수록 '양산 지대' 신호.
주의: 본문 언급만 본다. 신호어가 있다고 실제로 제대로 했다는 뜻은 아니다 (상한 추정).
"""
import json, sys, urllib.parse, urllib.request

y0, y1 = sys.argv[1], sys.argv[2]
BASE = f'("TwoSampleMR" OR "MR-Base") AND PUB_YEAR:[{y0} TO {y1}]'
SIGNALS = {
    "colocalization": '(colocalization OR colocalisation OR "coloc")',
    "replication": '("replication cohort" OR "independent cohort" OR "validation cohort")',
    "(참고) FinnGen 사용": '("FinnGen")',
    "drug target": '("drug target" OR "drug-target" OR "cis-MR" OR "druggable")',
    "multivariable MR": '("multivariable Mendelian" OR "multivariable MR" OR MVMR)',
    "wet-lab validation": '("in vitro" OR "knockdown" OR "western blot" OR "mouse model")',
    "STROBE-MR": '("STROBE-MR")',
}
JOURNALS = ["Medicine (Baltimore)", "Front Endocrinol (Lausanne)", "Front Genet", "Front Immunol",
            "Front Nutr", "Sci Rep", "PLoS One", "J Affect Disord", "Medicine"]


def count(q, tries=5):
    import time
    for i in range(tries):
        try:
            return _count(q)
        except Exception:
            time.sleep(3 * (i + 1))
    return -1


def _count(q):
    url = "https://www.ebi.ac.uk/europepmc/webservices/rest/search?" + urllib.parse.urlencode(
        {"query": q, "format": "json", "pageSize": 1, "resultType": "lite"})
    req = urllib.request.Request(url, headers={"User-Agent": "tool-evidence-script"})
    with urllib.request.urlopen(req, timeout=60) as r:
        return json.load(r)["hitCount"]


n = count(BASE)
print(f"기준 집합\t{n}\t100%")
any_sig = " OR ".join(v for k, v in SIGNALS.items() if not k.startswith("(참고)"))
for k, v in SIGNALS.items():
    c = count(f"{BASE} AND {v}")
    print(f"{k}\t{c}\t{100*c/n:.0f}%")
c = count(f"{BASE} AND ({any_sig})")
print(f"신호 하나 이상\t{c}\t{100*c/n:.0f}%")
c = count(f"{BASE} AND NOT ({any_sig})")
print(f"신호 전혀 없음\t{c}\t{100*c/n:.0f}%")
jq = " OR ".join(f'JOURNAL:"{j}"' for j in JOURNALS)
c = count(f"{BASE} AND ({jq})")
print(f"대형·고속 학술지\t{c}\t{100*c/n:.0f}%")
for j in ["Nat Genet", "Nat Commun", "Circulation", "Eur Heart J", "BMJ", "PLoS Genet", "Am J Hum Genet"]:
    print(f"  상위 학술지 {j}\t{count(f'{BASE} AND JOURNAL:\"{j}\"')}")
