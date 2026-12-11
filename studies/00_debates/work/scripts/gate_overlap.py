#!/usr/bin/env python3
"""두 가지를 잰다.

1) CPIC `findings`에 적힌 "N out of M variant effect predictors" 숫자를 뽑는다
   (TPMT·NUDT15의 등급 근거에 예측기 찬성 비율이 들어 있다).
2) CYP2C9 관문 대립유전자의 아미노산 치환이 **MaveDB DMS에 실제로 측정돼 있는지** 센다.
   관문이 26개라도 DMS에 그 치환이 없으면 대조 자체가 불가능하다.

사용:
  .venv/bin/python studies/00_debates/work/scripts/gate_overlap.py
"""
import csv, io, json, re, sys, urllib.request

UA = {"User-Agent": "research-evidence-debate/1.0"}
CPIC = "https://api.cpicpgx.org/v1"
MAVE = "https://api.mavedb.org/api/v1"
AA3 = {"Ala": "A", "Arg": "R", "Asn": "N", "Asp": "D", "Cys": "C", "Gln": "Q", "Glu": "E",
       "Gly": "G", "His": "H", "Ile": "I", "Leu": "L", "Lys": "K", "Met": "M", "Phe": "F",
       "Pro": "P", "Ser": "S", "Thr": "T", "Trp": "W", "Tyr": "Y", "Val": "V", "Ter": "X"}
MISSENSE = re.compile(r"^p\.[A-Z][a-z]{2}\d+[A-Z][a-z]{2}$|^p\.[A-Z]\d+[A-Z]$")
STOP = re.compile(r"(X|Ter)$")
UNGRADED = (None, "Uncertain function", "Unknown function")
VEPNUM = re.compile(r"(\w+|\d+)\s+out of\s+(\w+|\d+)\s+variant effect predictors", re.I)
WORD = {"one": 1, "two": 2, "three": 3, "four": 4, "five": 5, "six": 6, "seven": 7,
        "eight": 8, "nine": 9, "ten": 10, "zero": 0}


def num(t):
    t = t.lower()
    return int(t) if t.isdigit() else WORD.get(t)


def get(url):
    with urllib.request.urlopen(urllib.request.Request(url, headers=UA), timeout=120) as r:
        return r.read()


def gated(gene):
    alleles = json.loads(get(f"{CPIC}/allele?genesymbol=eq.{gene}&select=name,clinicalfunctionalstatus,findings"))
    defs = json.loads(get(f"{CPIC}/allele_definition?genesymbol=eq.{gene}&select=id,name"))
    locs = {l["id"]: (l.get("proteinlocation") or "") for l in
            json.loads(get(f"{CPIC}/sequence_location?genesymbol=eq.{gene}&select=id,proteinlocation"))}
    alv = json.loads(get(f"{CPIC}/allele_location_value?select=alleledefinitionid,locationid"
                         f"&alleledefinitionid=in.({','.join(str(d['id']) for d in defs)})"))
    cnt = {}
    for r in alv:
        cnt[r["alleledefinitionid"]] = cnt.get(r["alleledefinitionid"], 0) + 1
    one = {r["alleledefinitionid"]: r["locationid"] for r in alv if cnt[r["alleledefinitionid"]] == 1}
    keep = {}
    for d in defs:
        if d["id"] not in one:
            continue
        pl = (locs.get(one[d["id"]], "") or "").strip()
        if MISSENSE.match(pl) and not STOP.search(pl):
            keep[d["name"]] = pl
    return [(a, keep[a["name"]]) for a in alleles
            if a["name"] in keep and a["clinicalfunctionalstatus"] not in UNGRADED]


def one_letter(hgvs_pro):
    """p.Pro489Asn -> P489S 형태의 (wt, pos, mut). 미스센스가 아니면 None."""
    m = re.match(r"^p\.([A-Z][a-z]{2})(\d+)([A-Z][a-z]{2})$", (hgvs_pro or "").strip())
    if not m:
        return None
    wt, pos, mut = AA3.get(m.group(1)), m.group(2), AA3.get(m.group(3))
    if not wt or not mut or mut == "X":
        return None
    return f"{wt}{pos}{mut}"


def cpic_key(pl):
    m = re.match(r"^p\.([A-Z])(\d+)([A-Z])$", pl)
    if m:
        return f"{m.group(1)}{m.group(2)}{m.group(3)}"
    m = re.match(r"^p\.([A-Z][a-z]{2})(\d+)([A-Z][a-z]{2})$", pl)
    if m:
        return f"{AA3.get(m.group(1),'?')}{m.group(2)}{AA3.get(m.group(3),'?')}"
    return None


def main():
    print("## 1. CPIC findings가 적어 둔 예측기 찬성 비율\n")
    for gene in ("TPMT", "NUDT15", "CYP2C9"):
        rows = gated(gene)
        got = []
        for a, pl in rows:
            m = VEPNUM.search(a.get("findings") or "")
            if m:
                n, d = num(m.group(1)), num(m.group(2))
                if n is not None and d:
                    got.append((a["name"], pl, a["clinicalfunctionalstatus"], n, d))
        print(f"{gene}: 관문 {len(rows)}개 중 예측기 수치가 적힌 것 **{len(got)}개**")
        for name, pl, f, n, d in sorted(got, key=lambda x: x[3] / x[4]):
            print(f"   {name:<6} {pl:<10} {f:<20} 예측기 {n}/{d} = {n/d:.0%}가 '기능 손상' 예측")
        print()

    print("\n## 2. CYP2C9 관문 치환이 MaveDB DMS에 측정돼 있는가\n")
    rows = gated("CYP2C9")
    want = {}
    for a, pl in rows:
        k = cpic_key(pl)
        if k:
            want[k] = (a["name"], a["clinicalfunctionalstatus"])
    for urn, label in (("urn:mavedb:00000095-a-1", "활성(Click-seq)"),
                       ("urn:mavedb:00000095-b-1", "발현(VAMP-seq)")):
        body = get(f"{MAVE}/score-sets/{urn}/scores").decode("utf-8", "replace")
        rdr = csv.DictReader(io.StringIO(body))
        seen = {}
        for row in rdr:
            k = one_letter(row.get("hgvs_pro"))
            if k and k in want:
                s = row.get("score")
                seen[k] = s
        hit = sorted(seen)
        miss = sorted(set(want) - set(seen))
        print(f"{label} [{urn}]: 관문 {len(want)}개 중 측정됨 **{len(hit)}개**, 없음 {len(miss)}개")
        print("   측정됨:", ", ".join(f"{want[k][0]}({k})" for k in hit))
        if miss:
            print("   없음  :", ", ".join(f"{want[k][0]}({k})" for k in miss))
        print()


if __name__ == "__main__":
    sys.exit(main())
