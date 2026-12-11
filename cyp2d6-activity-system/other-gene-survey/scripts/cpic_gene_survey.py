"""CPIC API로 유전자별 번역체계 재고를 센다 (2026-12-11).
묻는 것: 어느 유전자가 (a) 활성점수 체계를 쓰는가 (b) 대립유전자/디플로타입이 몇 개인가
실행: python3 cyp2d6-activity-system/other-gene-survey/scripts/cpic_gene_survey.py
출력: cyp2d6-activity-system/other-gene-survey/cpic_genes.tsv
"""
import json, os, urllib.request, urllib.parse, sys

B = "https://api.cpicpgx.org/v1"
UA = {"User-Agent": "research-script/1.0", "Accept": "application/json"}
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "cpic_genes.tsv")

def q(table, **params):
    url = f"{B}/{table}?" + urllib.parse.urlencode(params)
    req = urllib.request.Request(url, headers=UA)
    with urllib.request.urlopen(req, timeout=90) as r:
        return json.loads(r.read().decode())

genes = q("gene", select="symbol,chr,lookupmethod,notesonallelenaming", order="symbol")
print(f"CPIC 등록 유전자 {len(genes)}개")

rows = []
for g in genes:
    sym = g["symbol"]
    try:
        al = q("allele", genesymbol=f"eq.{sym}", select="name,activityvalue,clinicalfunctionalstatus")
    except Exception as e:
        al = []
    n_al = len(al)
    n_av = sum(1 for a in al if a.get("activityvalue") not in (None, "", "n/a"))
    avs = sorted({a["activityvalue"] for a in al if a.get("activityvalue") not in (None, "", "n/a")},
                 key=lambda x: (len(x), x))
    rows.append(dict(gene=sym, lookup=g.get("lookupmethod") or "-",
                     alleles=n_al, with_activity=n_av, activity_values=";".join(avs)))

rows.sort(key=lambda r: (-r["with_activity"], -r["alleles"]))
with open(OUT, "w") as fh:
    fh.write("gene\tlookup_method\talleles\talleles_with_activity_value\tdistinct_activity_values\n")
    for r in rows:
        fh.write(f"{r['gene']}\t{r['lookup']}\t{r['alleles']}\t{r['with_activity']}\t{r['activity_values']}\n")

print(f"{'gene':12s}{'lookup':16s}{'alleles':>8s}{'with_AV':>8s}  values")
for r in rows[:18]:
    print(f"{r['gene']:12s}{r['lookup']:16s}{r['alleles']:8d}{r['with_activity']:8d}  {r['activity_values'][:40]}")
print("저장:", os.path.abspath(OUT))
