#!/usr/bin/env python3
"""D8·D1의 첫 관문을 센다: CPIC 대립유전자 중 DMS 점수와 1:1로 붙는 것이 몇 개인가.

DMS는 단일 아미노산 치환 하나당 점수 하나를 준다. 따라서 CPIC 대립유전자가
(a) 임상 기능 등급이 붙어 있고, (b) 정의 변이가 **한 개**이며, (c) 그 변이가 **미스센스**일 때만
점수를 그 대립유전자에 그대로 대응시킬 수 있다. 그 수가 관문이다.

사용:
  .venv/bin/python studies/00_debates/work/scripts/cpic_gate.py CYP2C9 G6PD CYP2C19 NUDT15 TPMT

출력은 표준출력. 호출한 URL은 모두 함께 찍는다(재현용).
"""
import json, re, sys, urllib.request

API = "https://api.cpicpgx.org/v1"
UA = {"User-Agent": "research-evidence-debate/1.0"}

# 미스센스로 볼 proteinlocation 패턴: p.Xnnn Y (3문자 또는 1문자 아미노산), fs/del/dup/Ter 제외
MISSENSE = re.compile(r"^p\.[A-Z][a-z]{2}\d+[A-Z][a-z]{2}$|^p\.[A-Z]\d+[A-Z]$")
# 정지코돈(p.S162X, p.Ser162Ter)은 미스센스가 아니다 — DMS 미스센스 점수와 1:1로 붙지 않는다.
STOP = re.compile(r"(X|Ter)$")


def get(path):
    url = f"{API}/{path}"
    with urllib.request.urlopen(urllib.request.Request(url, headers=UA), timeout=60) as r:
        return url, json.loads(r.read())


def gate(gene):
    urls = []
    u, alleles = get(f"allele?genesymbol=eq.{gene}&select=id,name,clinicalfunctionalstatus"); urls.append(u)
    u, defs = get(f"allele_definition?genesymbol=eq.{gene}&select=id,name"); urls.append(u)
    u, locs = get(f"sequence_location?genesymbol=eq.{gene}&select=id,name,proteinlocation"); urls.append(u)
    u, alv = get(f"allele_location_value?select=alleledefinitionid,locationid"
                 f"&alleledefinitionid=in.({','.join(str(d['id']) for d in defs)})"); urls.append(u)

    loc_by_id = {l["id"]: l for l in locs}
    vars_by_def = {}
    for row in alv:
        vars_by_def.setdefault(row["alleledefinitionid"], []).append(row["locationid"])

    # 대립유전자 이름 -> 임상 기능 등급
    func = {a["name"]: a.get("clinicalfunctionalstatus") for a in alleles}
    GRADED = lambda f: f not in (None, "Uncertain function", "Unknown function", "Uncertain Function")

    single_missense_graded, single_missense_all, graded_total = [], [], 0
    for d in defs:
        ids = vars_by_def.get(d["id"], [])
        f = func.get(d["name"])
        if GRADED(f):
            graded_total += 1
        if len(ids) != 1:
            continue
        pl = (loc_by_id.get(ids[0], {}) or {}).get("proteinlocation") or ""
        pl=pl.strip()
        if not MISSENSE.match(pl) or STOP.search(pl):
            continue
        single_missense_all.append((d["name"], pl, f))
        if GRADED(f):
            single_missense_graded.append((d["name"], pl, f))

    return {
        "gene": gene,
        "alleles_in_cpic": len(alleles),
        "graded": graded_total,
        "definitions": len(defs),
        "single_missense": len(single_missense_all),
        "single_missense_graded": len(single_missense_graded),
        "rows_graded": sorted(single_missense_graded),
        "urls": urls,
    }


if __name__ == "__main__":
    for g in sys.argv[1:] or ["CYP2C9"]:
        r = gate(g)
        print(f"=== {r['gene']}")
        print(f"  CPIC 대립유전자 {r['alleles_in_cpic']}개 / 기능 등급 확정 {r['graded']}개 / 정의 {r['definitions']}개")
        print(f"  정의 변이가 1개이고 미스센스: {r['single_missense']}개")
        print(f"  그중 기능 등급이 확정된 것: **{r['single_missense_graded']}개**  <- 관문")
        for name, pl, f in r["rows_graded"]:
            print(f"     {name:<12} {pl:<14} {f}")
        for u in r["urls"]:
            print("  url:", u[:150])
