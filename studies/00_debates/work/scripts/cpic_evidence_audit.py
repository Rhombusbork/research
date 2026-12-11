#!/usr/bin/env python3
"""D8의 가장 위험한 가정을 공격한다: CPIC 기능 등급이 DMS와 독립인가.

CPIC `allele` 테이블은 등급마다 `strength`(Strong/Moderate/Limited)와 `findings`(근거 서술),
`citations`(PMID), `activityvalue`를 공개한다. 관문 집합(정의 변이 1개·미스센스·등급 확정)에 대해
근거 유형을 센다.

**분류는 문자열 기반 heuristic이다.** findings 본문에 'in vitro'가 있으면 in vitro 근거,
'patient'/'subject'/'in vivo'가 있으면 사람 근거로 센다. 수동 검증은 하지 않았다 —
비율의 자릿수를 보기 위한 것이고, 판정문에 그렇게 적는다.

사용:
  .venv/bin/python studies/00_debates/work/scripts/cpic_evidence_audit.py CYP2C9 G6PD
"""
import collections, json, re, sys, urllib.request

API = "https://api.cpicpgx.org/v1"
UA = {"User-Agent": "research-evidence-debate/1.0"}
MISSENSE = re.compile(r"^p\.[A-Z][a-z]{2}\d+[A-Z][a-z]{2}$|^p\.[A-Z]\d+[A-Z]$")
# 정지코돈(p.S162X, p.Ser162Ter)은 미스센스가 아니다 — DMS 미스센스 점수와 1:1로 붙지 않는다.
STOP = re.compile(r"(X|Ter)$")
VITRO = re.compile(r"in vitro", re.I)
VIVO = re.compile(r"\bpatient|\bsubject|in vivo", re.I)
UNGRADED = (None, "Uncertain function", "Unknown function")


def get(path):
    url = f"{API}/{path}"
    with urllib.request.urlopen(urllib.request.Request(url, headers=UA), timeout=60) as r:
        return json.loads(r.read())


def audit(gene):
    alleles = get(f"allele?genesymbol=eq.{gene}&select=name,clinicalfunctionalstatus,"
                  f"clinicalfunctionalsubstrate,activityvalue,strength,findings,citations")
    defs = get(f"allele_definition?genesymbol=eq.{gene}&select=id,name")
    locs = {l["id"]: (l.get("proteinlocation") or "") for l in
            get(f"sequence_location?genesymbol=eq.{gene}&select=id,proteinlocation")}
    alv = get(f"allele_location_value?select=alleledefinitionid,locationid"
              f"&alleledefinitionid=in.({','.join(str(d['id']) for d in defs)})")

    nvars = collections.Counter(r["alleledefinitionid"] for r in alv)
    one_loc = {r["alleledefinitionid"]: r["locationid"] for r in alv if nvars[r["alleledefinitionid"]] == 1}
    gated = {d["name"] for d in defs
             if d["id"] in one_loc and MISSENSE.match(locs.get(one_loc[d["id"]], "").strip())
             and not STOP.search(locs.get(one_loc[d["id"]], "").strip())}

    rows = [a for a in alleles if a["name"] in gated and a["clinicalfunctionalstatus"] not in UNGRADED]
    strength = collections.Counter(a.get("strength") or "없음" for a in rows)
    ev = collections.Counter()
    cites = []
    substrate_specific = []
    for a in rows:
        f = a.get("findings") or ""
        v, o = bool(VITRO.search(f)), bool(VIVO.search(f))
        ev["in vitro만" if v and not o else "사람 근거 포함" if o else "findings 없음/판별 불가"] += 1
        cites.append(len(a.get("citations") or []))
        if a.get("clinicalfunctionalsubstrate"):
            substrate_specific.append((a["name"], a["clinicalfunctionalsubstrate"]))
    return gene, len(rows), strength, ev, cites, substrate_specific


if __name__ == "__main__":
    for g in sys.argv[1:] or ["CYP2C9"]:
        gene, n, strength, ev, cites, subs = audit(g)
        print(f"=== {gene}: 관문 집합 {n}개 (정의 변이 1개 · 미스센스 · 등급 확정)")
        print("  근거 강도(CPIC `strength`):", dict(strength))
        print("  근거 유형(findings 문자열):", dict(ev))
        if cites:
            print(f"  인용 PMID 수: 중위 {sorted(cites)[len(cites)//2]}, 최소 {min(cites)}, 최대 {max(cites)}")
        print(f"  기질 특이 등급(`clinicalfunctionalsubstrate` 채워진 것): {len(subs)}개 {subs[:6]}")
