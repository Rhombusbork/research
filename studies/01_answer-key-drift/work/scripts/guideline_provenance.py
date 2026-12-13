#!/usr/bin/env python3
"""폐기 조건 2 — 2023-04-12 권고 변경이 **가이드라인 개정**인가 **오류 수정**인가.

권고 xlsx의 Change log 시트로는 답이 안 나온다(citalopram은 비어 있고, 2023-04-12 스냅샷
권고 파일 71개 중 47개가 비어 있으며 내용이 있는 24개에도 2023 기록이 없다).
그래서 근거를 문헌 쪽에서 찾는다:

  1) 그 날짜에 대응하는 CPIC 가이드라인 논문(PMID 37032427)의 서지·초록 — 개정판인가 정정인가
  2) 그 논문에 붙은 정정(erratum)·철회 기록이 있는가
  3) 종전 가이드라인(2015 SSRI, PMID 25974703)과의 관계

실행: .venv/bin/python -I scripts/guideline_provenance.py --out <결과 폴더>
"""
import argparse, json, pathlib, sys, urllib.parse, urllib.request, xml.etree.ElementTree as ET

EUTILS = "https://eutils.ncbi.nlm.nih.gov/entrez/eutils"
UA = {"User-Agent": "research-answer-key-drift/1.0"}
MAIN = "37032427"      # CPIC SSRI/SNRI 가이드라인 (2023)
PRIOR = "25974703"     # 2015 SSRI 가이드라인


def get(url):
    with urllib.request.urlopen(urllib.request.Request(url, headers=UA), timeout=60) as r:
        return r.read()


def efetch(pmids):
    q = urllib.parse.urlencode({"db": "pubmed", "id": ",".join(pmids), "retmode": "xml"})
    return ET.fromstring(get(f"{EUTILS}/efetch.fcgi?{q}"))


def esearch(term):
    q = urllib.parse.urlencode({"db": "pubmed", "term": term, "retmode": "json", "retmax": 20})
    return json.loads(get(f"{EUTILS}/esearch.fcgi?{q}"))["esearchresult"]


def text(el, path, sep=" "):
    return sep.join("".join(x.itertext()).strip() for x in el.findall(path)) or ""


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--out", required=True)
    a = ap.parse_args()
    out = pathlib.Path(a.out); out.mkdir(parents=True, exist_ok=True)

    root = efetch([MAIN, PRIOR])
    recs = {}
    for art in root.findall(".//PubmedArticle"):
        pmid = text(art, ".//PMID")
        rec = {
            "pmid": pmid,
            "title": text(art, ".//ArticleTitle"),
            "journal": text(art, ".//Journal/Title"),
            "year": text(art, ".//JournalIssue/PubDate/Year"),
            "pubtypes": [text(x, ".") for x in art.findall(".//PublicationType")],
            "doi": next((e.text for e in art.findall(".//ArticleId")
                         if e.get("IdType") == "doi"), ""),
            "dates": {d.get("PubStatus"): "-".join(
                        (text(d, "Year"), text(d, "Month"), text(d, "Day")))
                      for d in art.findall(".//PubMedPubDate")},
            "comments": [f'{c.get("RefType")}: {text(c, "RefSource")} '
                         f'(PMID {text(c, "PMID") or "-"})'
                         for c in art.findall(".//CommentsCorrections")],
            "abstract": text(art, ".//Abstract/AbstractText", " "),
        }
        recs[pmid] = rec

    for pmid in (MAIN, PRIOR):
        r = recs.get(pmid)
        if not r:
            print(f"PMID {pmid}: 레코드 없음"); continue
        print(f"\n===== PMID {r['pmid']} · {r['journal']} {r['year']} · doi {r['doi']}")
        print(f"  제목: {r['title']}")
        print(f"  출판 유형: {', '.join(r['pubtypes'])}")
        print(f"  날짜: {r['dates']}")
        print(f"  연결 기록(정정·논평): {r['comments'] or '없음'}")
        print(f"  초록 {len(r['abstract'])}자: {r['abstract'][:700]}")

    print("\n===== 정정·철회 검색")
    for term in (f'{MAIN}[pmid] AND (erratum[pt] OR "published erratum"[pt])',
                 '"Clin Pharmacol Ther"[jour] AND erratum[pt] AND serotonin reuptake inhibitor[tiab]',
                 'CPIC[tiab] AND (erratum[pt] OR corrigendum[tiab]) AND 2023:2026[dp]'):
        res = esearch(term)
        print(f"  [{term[:60]}…] 건수 {res['count']}  {res['idlist'][:8]}")

    # 4) 결정적 확인: 2023 가이드라인 본문에 citalopram CYP2C19 IM 권고가 바뀐 채로 적혀 있는가.
    #    표의 문구('slower titration', 'lower maintenance dose')가 본문에 있으면
    #    2023-04-12 표 변경은 **그 가이드라인의 내용**이고 오류 수정이 아니다.
    print("\n===== 2023 가이드라인 본문(PMC)에서 권고 문구 확인")
    q = urllib.parse.urlencode({"ids": MAIN, "format": "json", "tool": "research", "idtype": "pmid"})
    conv = json.loads(get(f"https://www.ncbi.nlm.nih.gov/pmc/utils/idconv/v1.0/?{q}"))
    pmcid = (conv.get("records") or [{}])[0].get("pmcid", "")
    print(f"  PMCID: {pmcid or '없음'}")
    body = ""
    if pmcid:
        q = urllib.parse.urlencode({"db": "pmc", "id": pmcid.replace("PMC", ""), "retmode": "xml"})
        raw = get(f"{EUTILS}/efetch.fcgi?{q}")
        body = " ".join(ET.fromstring(raw).itertext())
        body = " ".join(body.split())
    probes = ["slower titration", "lower maintenance dose", "50% reduction",
              "not predominantly metabolized by CYP2C19", "Moderate", "Strong"]
    print(f"  본문 {len(body)}자" + (" (받지 못함)" if not body else ""))
    for s in probes:
        i = body.lower().find(s.lower())
        print(f"  · {s!r:48} {'있음' if i >= 0 else '없음'}"
              + (f"  …{body[max(0,i-120):i+160]}…" if i >= 0 and s.startswith(("slower", "not pre")) else ""))
    (out / "guideline_body_probe.txt").write_text(
        "\n".join(f"{s}\t{'Y' if s.lower() in body.lower() else 'N'}" for s in probes)
        + f"\nbody_chars\t{len(body)}\npmcid\t{pmcid}\n")

    (out / "guideline_provenance.json").write_text(
        json.dumps(recs, ensure_ascii=False, indent=1))
    print(f"\n레코드: {out/'guideline_provenance.json'}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
