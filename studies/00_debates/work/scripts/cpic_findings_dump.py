#!/usr/bin/env python3
"""관문 집합 대립유전자의 CPIC `findings` 본문을 통째로 받아 파일로 떨군다.

수동 확정용이다. 문자열 분류(cpic_evidence_audit.py)가 맞는지 사람이 읽고 판정하려면
본문이 손에 있어야 한다.

사용:
  .venv/bin/python studies/00_debates/work/scripts/cpic_findings_dump.py CYP2C9 TPMT > out.md
"""
import collections, json, re, sys, urllib.request

API = "https://api.cpicpgx.org/v1"
UA = {"User-Agent": "research-evidence-debate/1.0"}
MISSENSE = re.compile(r"^p\.[A-Z][a-z]{2}\d+[A-Z][a-z]{2}$|^p\.[A-Z]\d+[A-Z]$")
STOP = re.compile(r"(X|Ter)$")
UNGRADED = (None, "Uncertain function", "Unknown function")


def get(path):
    with urllib.request.urlopen(urllib.request.Request(f"{API}/{path}", headers=UA), timeout=60) as r:
        return json.loads(r.read())


def gated_rows(gene):
    alleles = get(f"allele?genesymbol=eq.{gene}&select=name,clinicalfunctionalstatus,"
                  f"activityvalue,strength,findings,citations")
    defs = get(f"allele_definition?genesymbol=eq.{gene}&select=id,name")
    locs = {l["id"]: (l.get("proteinlocation") or "") for l in
            get(f"sequence_location?genesymbol=eq.{gene}&select=id,proteinlocation")}
    alv = get(f"allele_location_value?select=alleledefinitionid,locationid"
              f"&alleledefinitionid=in.({','.join(str(d['id']) for d in defs)})")
    n = collections.Counter(r["alleledefinitionid"] for r in alv)
    one = {r["alleledefinitionid"]: r["locationid"] for r in alv if n[r["alleledefinitionid"]] == 1}
    gated = {}
    for d in defs:
        if d["id"] not in one:
            continue
        pl = (locs.get(one[d["id"]], "") or "").strip()
        if MISSENSE.match(pl) and not STOP.search(pl):
            gated[d["name"]] = pl
    return [(a, gated[a["name"]]) for a in alleles
            if a["name"] in gated and a["clinicalfunctionalstatus"] not in UNGRADED]


if __name__ == "__main__":
    for gene in sys.argv[1:] or ["CYP2C9"]:
        rows = sorted(gated_rows(gene), key=lambda r: r[0]["name"])
        has = sum(1 for a, _ in rows if (a.get("findings") or "").strip())
        print(f"\n# {gene} — 관문 {len(rows)}개, findings 있는 것 {has}개\n")
        for a, pl in rows:
            print(f"## {a['name']}  ({pl})  | {a['clinicalfunctionalstatus']} "
                  f"| activity={a.get('activityvalue')} | strength={a.get('strength')} "
                  f"| PMID {len(a.get('citations') or [])}개")
            f = (a.get("findings") or "").strip()
            print(f if f else "_(findings 비어 있음)_")
            print()
