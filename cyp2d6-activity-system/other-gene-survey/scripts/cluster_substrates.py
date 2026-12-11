"""유전자별로 같은 기질로 묶이는 연구 수를 센다 (2026-12-11).
CYP2D6 S1의 '죽는 조건'(같은 기질 5개 미만이면 폐기)을 다른 유전자에 그대로 적용한다.
입력: cyp2d6-activity-system/other-gene-survey/pkdb_gene_substrates.tsv
실행: python3 cyp2d6-activity-system/other-gene-survey/scripts/cluster_substrates.py
"""
import csv, collections

rows = list(csv.DictReader(open("cyp2d6-activity-system/other-gene-survey/pkdb_gene_substrates.tsv"),
                           delimiter="\t"))
# 기질이 아닌 것(내인성 물질·대사체)을 제외한다. 규칙을 먼저 고정한다.
NOT_SUBSTRATE = {"glucose", "insulin", "c-peptide", "creatinine", "water",
                 "potassium", "sodium", "bilirubin", "lactate"}

bygene = collections.defaultdict(lambda: collections.defaultdict(
    lambda: {"st": set(), "g": 0, "n": 0, "out": 0}))
for r in rows:
    subs = [s for s in r["substances"].split(";") if s and s.lower() not in NOT_SUBSTRATE]
    for s in subs:
        a = bygene[r["gene"]][s]
        a["st"].add(r["study_name"]); a["g"] += int(r["groups"]); a["n"] += int(r["subjects"])
        try: a["out"] += int(r["output_count"])
        except ValueError: pass

print(f"{'유전자':18s}{'기질':26s}{'연구':>4s}{'군':>5s}{'피험자':>7s}{'측정값건수':>8s}")
for gene, subs in bygene.items():
    top = sorted(subs.items(), key=lambda x: -len(x[1]["st"]))[:4]
    for s, a in top:
        flag = " ★5개이상" if len(a["st"]) >= 5 else ""
        print(f"{gene:18s}{s[:25]:26s}{len(a['st']):4d}{a['g']:5d}{a['n']:7d}{a['out']:8d}{flag}")
    print()
