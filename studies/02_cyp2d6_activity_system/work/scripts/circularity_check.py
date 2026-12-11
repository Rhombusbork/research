#!/usr/bin/env python3
"""연구 02의 '순환논리 배제'(§8.4) 주장을 심판 대상 쪽에서 재검한다.

연구 02는 **도전자(CEPAM)**가 타목시펜에서 나왔고 정답지(PK-DB)에 타목시펜이 없으므로
순환이 없다고 적었다. 그러나 **현직(CPIC 활성값)**이 같은 정답지에서 나왔는지는 확인하지 않았다.

세는 것:
  A) PK-DB CYP2D6 유전형 연구 13편의 PMID를 PubMed에서 해소
  B) CPIC CYP2D6 대립유전자 findings의 citations PMID 전체
  C) A ∩ B  — 교집합이 있으면 CPIC 활성값이 정답지와 같은 논문에서 나온 것이다

사용: .venv/bin/python studies/02_cyp2d6_activity_system/work/scripts/circularity_check.py
"""
import collections, csv, json, pathlib, re, time, urllib.parse, urllib.request

UA = {"User-Agent": "research-cyp2d6-circularity/1.0"}
EUT = "https://eutils.ncbi.nlm.nih.gov/entrez/eutils"
CPIC = "https://api.cpicpgx.org/v1"
PKDB = pathlib.Path("resources/lit-sweep/round2/pkdb_genotype_rows.tsv")


def jget(url):
    with urllib.request.urlopen(urllib.request.Request(url, headers=UA), timeout=60) as r:
        return json.loads(r.read())


def pkdb_studies():
    names = collections.Counter()
    with PKDB.open(encoding="utf-8", errors="replace") as f:
        for row in csv.DictReader(f, delimiter="\t"):
            mt = (row.get("measurement_type") or "").lower()
            if "cyp2d6" in mt and "genotype" in mt:
                names[row["study_name"]] += 1
    return names


def resolve(name):
    """'Gaedigk2013' -> (author, year) -> PMID 후보"""
    m = re.match(r"([A-Za-z]+)(\d{4})$", name)
    if not m:
        return name, None, []
    author, year = m.group(1), m.group(2)
    term = f'{author}[Author] AND {year}[dp] AND (CYP2D6[tiab] OR cytochrome P450 2D6[tiab])'
    url = f"{EUT}/esearch.fcgi?db=pubmed&retmode=json&retmax=10&term={urllib.parse.quote(term)}"
    try:
        ids = jget(url)["esearchresult"]["idlist"]
    except Exception as e:
        print(f"  ! {name}: esearch 실패 {e}")
        ids = []
    time.sleep(0.4)
    return author, year, ids


def main():
    st = pkdb_studies()
    print(f"PK-DB CYP2D6 유전형 연구: {len(st)}편\n")

    pk_pmids = {}
    for name in sorted(st):
        author, year, ids = resolve(name)
        pk_pmids[name] = ids
        print(f"  {name:<16} PMID 후보 {len(ids):>2}: {' '.join(ids)}")

    rows = jget(f"{CPIC}/allele?genesymbol=eq.CYP2D6&select=name,activityvalue,strength,citations")
    cpic_cit = collections.defaultdict(list)   # pmid -> [allele]
    for r in rows:
        for c in (r.get("citations") or []):
            cpic_cit[str(c)].append(r["name"])
    print(f"\nCPIC CYP2D6 등급이 인용한 PMID: {len(cpic_cit)}종")

    print("\n=== 교집합 — CPIC 활성값의 근거이면서 PK-DB 정답지이기도 한 논문")
    hits = 0
    for name, ids in pk_pmids.items():
        for pid in ids:
            if pid in cpic_cit:
                hits += 1
                print(f"  {name}  PMID {pid}  -> CPIC 대립유전자 {len(cpic_cit[pid])}개: "
                      f"{' '.join(sorted(cpic_cit[pid]))}")
    if not hits:
        print("  없음 (후보 PMID 해소 범위 안에서)")
    print(f"\n교집합 {hits}건")


if __name__ == "__main__":
    main()
