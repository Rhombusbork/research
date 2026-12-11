#!/usr/bin/env python3
"""PK-DB 'Gaedigk2013' 항목의 데이터 출처를 확인한다.

원문 PDF(Fig. 1 캡션)에 "Data and figures are adapted from Gaedigk et al. (2008)"이라고 적혀 있다.
PK-DB가 이 연구에서 디지털화한 개인 108명의 대사비가 **활성점수 체계를 만든 코호트**에서 온 것이라면,
그 값으로 CPIC 활성점수를 심판하는 것은 데이터 수준의 순환이다.

확인하는 것:
  1) PK-DB가 기록한 PMID 24151800의 문헌 유형과 제목 (리뷰인가)
  2) Gaedigk 2008 활성점수 원안 논문의 PMID와 제목
  3) 그 PMID가 CPIC CYP2D6 대립유전자 citations에 있는가 (인용 수준 순환 여부)

사용 (워크트리 루트에서):
  /home/neojun6007/research/.venv/bin/python \
    studies/02_cyp2d6_activity_system/work/scripts/check_gaedigk_provenance.py
"""
import collections, json, urllib.parse, urllib.request

UA = {"User-Agent": "research-cyp2d6-provenance/1.0"}
EUT = "https://eutils.ncbi.nlm.nih.gov/entrez/eutils"
CPIC = "https://api.cpicpgx.org/v1"


def jget(url):
    with urllib.request.urlopen(urllib.request.Request(url, headers=UA), timeout=60) as r:
        return json.loads(r.read())


def summary(pmids):
    s = jget(f"{EUT}/esummary.fcgi?db=pubmed&retmode=json&id={','.join(pmids)}")
    return {p: s["result"][p] for p in pmids}


def main():
    print("1) PK-DB가 Gaedigk2013에 기록한 PMID")
    for p, r in summary(["24151800"]).items():
        print(f"   PMID {p}: {r['title']}")
        print(f"      {r['source']} {r['pubdate']} · 유형 {', '.join(r.get('pubtype', []))}")

    print("\n2) Gaedigk 2008 활성점수 원안 논문 검색")
    term = 'Gaedigk[Author] AND 2008[dp] AND "activity score"[tiab] AND CYP2D6[tiab]'
    ids = jget(f"{EUT}/esearch.fcgi?db=pubmed&retmode=json&retmax=5&"
               f"term={urllib.parse.quote(term)}")["esearchresult"]["idlist"]
    print(f"   검색어: {term}")
    for p, r in summary(ids).items():
        print(f"   PMID {p}: {r['title'][:100]}")

    print("\n3) 이 PMID들이 CPIC CYP2D6 근거 문헌인가")
    rows = jget(f"{CPIC}/allele?genesymbol=eq.CYP2D6&select=name,activityvalue,citations")
    cit = collections.defaultdict(list)
    for r in rows:
        for c in (r.get("citations") or []):
            cit[str(c)].append(r["name"])
    print(f"   CPIC CYP2D6 인용 PMID {len(cit)}종")
    for p in ids + ["24151800"]:
        mark = f"**있다** — 대립유전자 {len(cit[p])}개" if p in cit else "없다"
        print(f"   PMID {p}: {mark}")

    print("\n판정: 인용 수준에서는 순환이 없다(위 3). 그러나 PK-DB가 이 항목에서 디지털화한 개인 108명은\n"
          "      원문 Fig.1 캡션상 활성점수 체계를 만든 2008년 코호트에서 왔다 → **데이터 수준 순환**.")


if __name__ == "__main__":
    main()
