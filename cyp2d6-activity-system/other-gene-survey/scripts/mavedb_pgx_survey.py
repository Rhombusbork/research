"""MaveDB 공개 API로 약물유전자별 연속 측정값 재고를 센다 (2026-12-11).
관문 ①을 'CPIC가 숫자를 주는가'로 좁게 잡은 것을 교정하기 위한 조사.
묻는 것: CPIC 숫자표가 없어도, 유전자마다 쓸 수 있는 연속 지표가 실제로 있는가.
출처: Rubin et al. 2025, Genome Biol — MaveDB 2024 (변이효과 측정 700만 건, 공개 API)
실행: python3 cyp2d6-activity-system/other-gene-survey/scripts/mavedb_pgx_survey.py
출력: cyp2d6-activity-system/other-gene-survey/mavedb_pgx.tsv
"""
import json, os, time, urllib.request, urllib.error, urllib.parse

UA = {"User-Agent": "research-script/1.0", "Accept": "application/json"}
OUT = "cyp2d6-activity-system/other-gene-survey/mavedb_pgx.tsv"
BASES = ["https://api.mavedb.org/api/v1", "https://www.mavedb.org/api/v1"]

GENES = ["CYP2D6", "CYP2C9", "CYP2C19", "SLCO1B1", "TPMT", "NUDT15", "VKORC1",
         "DPYD", "ADRB2", "UGT1A1", "CYP3A5", "NAT2", "ABCB1", "CYP2B6", "G6PD"]

def post(base, path, body):
    data = json.dumps(body).encode()
    h = dict(UA); h["Content-Type"] = "application/json"
    req = urllib.request.Request(f"{base}{path}", headers=h, data=data, method="POST")
    with urllib.request.urlopen(req, timeout=90) as r:
        return json.loads(r.read().decode())

base = None
for b in BASES:
    try:
        post(b, "/score-sets/search", {"text": "CYP2C9"})["scoreSets"]
        base = b; break
    except Exception as e:
        print(f"  {b} 실패: {e!r}")
if base is None:
    raise SystemExit("MaveDB API에 닿지 못했다")
print("API:", base)

rows = []
for g in GENES:
    try:
        res = post(base, "/score-sets/search", {"text": g})
    except Exception as e:
        print(f"{g:10s} 조회 실패 {e!r}"); continue
    hits = []
    for s in (res.get("scoreSets") or []):
        tgt = ";".join(sorted({(t.get("name") or "") for t in (s.get("targetGenes") or [])}))
        if g.upper() not in (tgt.upper() + " " + (s.get("title") or "").upper()):
            continue
        hits.append(dict(urn=s.get("urn"), title=(s.get("title") or "")[:70],
                         n=s.get("numVariants"), target=tgt,
                         pub=";".join(sorted({(p.get("identifier") or "")
                                              for p in (s.get("primaryPublicationIdentifiers") or [])}))))
    total = sum(h["n"] or 0 for h in hits)
    print(f"{g:10s} 데이터셋 {len(hits):2d}  변이합 {total:7d}")
    for h in hits:
        rows.append(dict(gene=g, **h))
    time.sleep(0.4)

with open(OUT, "w") as fh:
    fh.write("gene\turn\tnum_variants\ttarget_gene\tpublication\ttitle\n")
    for r in rows:
        fh.write(f"{r['gene']}\t{r['urn']}\t{r['n']}\t{r['target']}\t{r['pub']}\t{r['title']}\n")
print("저장:", os.path.abspath(OUT), "행", len(rows))
