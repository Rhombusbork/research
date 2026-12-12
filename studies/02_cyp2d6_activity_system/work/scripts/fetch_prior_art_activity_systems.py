#!/usr/bin/env python3
"""S7 입력: CYP2D6 활성값을 '실측 노출'에서 역산한 선행 체계를 전수로 모은다.

이 연구는 CPIC 범주형 대 CEPAM 연속형을 심판하는 설계였다. 2026-12-12 검색에서
**같은 설계가 이미 여러 번 수행됐고 기질마다 다른 활성표가 나왔음**을 확인했다.
그 표들을 모아야 한다. 각 논문은 자기 값을 CPIC와만 비교했고, 서로 비교한 적이 없다.

받는 것: PubMed 메타데이터(제목·저널·연도·DOI) + PMC 공개 전문(있으면).
전문은 커밋하지 않는다(CLAUDE.md 커밋 §5) → 스크래치패드에만 쓴다.

사용 (워크트리 루트에서):
  /home/neojun6007/research/.venv/bin/python -u \
    studies/02_cyp2d6_activity_system/work/scripts/fetch_prior_art_activity_systems.py
출력: work/results/2026-12-12_prior_art_activity_systems/prior_art.tsv   (메타데이터)
      $SCRATCH/priorart/PMID<id>.xml                                     (전문, 비커밋)
"""
import csv, json, os, pathlib, re, sys, time, urllib.parse, urllib.request

EUTILS = "https://eutils.ncbi.nlm.nih.gov/entrez/eutils"
UA = {"User-Agent": "research-cyp2d6-priorart/1.0"}
OUTDIR = pathlib.Path("studies/02_cyp2d6_activity_system/work/results/2026-12-12_prior_art_activity_systems")
SCRATCH = pathlib.Path(os.environ.get("SCRATCH_DIR", "/tmp/claude-1000/-home-neojun6007-research/"
                                     "dc4211fe-55be-4cd7-b433-88b136fbec0b/scratchpad")) / "priorart"

# 2026-12-12 검색으로 찾은 것. 왜 넣었는지 함께 적는다.
PMIDS = {
    "33792048": "Jukic 2021 CPT — TDM 4,700명·기질 3종, 디플로타입 상대활성 %(연속)",
    "33967790": "Molden & Jukic 2021 Front Pharmacol — CPIC 감소기능 활성값이 부정확하다는 주장",
    "32599653": "Frederiksen 2021 CPT — 보티옥세틴 popPK n=1,140, 대립유전자별 활성점수+CI",
    "36350097": "Frederiksen 2023 CPT — 브렉스피프라졸 popPK n=496, 활성점수+CI. *2=0.10",
    "36869607": "Frederiksen 2023 Clin Transl Sci — 같은 기질 3종에서 인종 간 활성 차이",
    "37221697": "Frederiksen 2023 BCPT — popPK 3종 종합 리뷰",
    "33932135": "Frederiksen 2021 CPT:PSP — 테다티옥세틴 popPK n=578, 대립유전자별 활성점수",
    "20881950": "Abduljalil 2010 CPT — **덱스트로메토르판** popPK n=36, *1/*2/*41 활성 (이 연구의 기질·대립유전자와 동일)",
    "30312494": "Haslemo 2019 Br J Clin Pharmacol — 벤라팍신 TDM, *41 대 *9-10 활성점수",
    "34569808": "van der Lee 2021 Pharmacogenomics — 시험관 연구 22편의 기질별 대립유전자 활성 추출",
}


def get(url, tries=4):
    for i in range(tries):
        try:
            with urllib.request.urlopen(urllib.request.Request(url, headers=UA), timeout=90) as r:
                return r.read()
        except Exception as e:
            if i == tries - 1:
                print(f"# FAIL {url} :: {e}", file=sys.stderr)
                return b""
            time.sleep(2 * (i + 1))


def tag(xml, name):
    m = re.search(rf"<{name}[^>]*>(.*?)</{name}>", xml, re.S)
    return re.sub(r"<[^>]+>", "", m.group(1)).strip() if m else ""


def main():
    OUTDIR.mkdir(parents=True, exist_ok=True)
    SCRATCH.mkdir(parents=True, exist_ok=True)

    ids = ",".join(PMIDS)
    xml = get(f"{EUTILS}/efetch.fcgi?db=pubmed&id={ids}&retmode=xml").decode("utf-8", "replace")
    arts = re.findall(r"<PubmedArticle>.*?</PubmedArticle>", xml, re.S)
    print(f"PubMed 메타데이터 {len(arts)}/{len(PMIDS)}건")

    rows = []
    for a in arts:
        # PMID·DOI·PMCID는 **논문 자신의** ArticleIdList에서만 읽는다. <ReferenceList>의
        # 참고문헌마다 ArticleId가 또 있어서, 문서 전체를 긁으면 마지막 참고문헌의 ID가 잡힌다.
        cit = a.split("<PubmedData>")[0]
        pmid = tag(cit, "PMID")
        own = re.search(r"<PubmedData>.*?(<ArticleIdList>.*?</ArticleIdList>)", a, re.S)
        own = own.group(1) if own else ""
        def own_id(kind):
            m = re.search(rf'<ArticleId IdType="{kind}">(.*?)</ArticleId>', own)
            return m.group(1).strip() if m else ""
        yr = re.search(r"<PubDate>.*?<Year>(\d{4})</Year>", cit, re.S)
        rows.append(dict(pmid=pmid, year=yr.group(1) if yr else tag(cit, "Year"),
                         journal=tag(cit, "ISOAbbreviation"), title=tag(cit, "ArticleTitle"),
                         doi=own_id("doi"), pmcid=own_id("pmc"), why=PMIDS.get(pmid, "")))

    rows.sort(key=lambda r: (r["year"], r["pmid"]))
    with (OUTDIR / "prior_art.tsv").open("w", newline="") as f:
        w = csv.DictWriter(f, fieldnames=["pmid", "year", "journal", "title", "doi", "pmcid", "why"],
                           delimiter="\t")
        w.writeheader()
        w.writerows(rows)
    for r in rows:
        print(f"  {r['year']} {r['journal']:<32} PMC={r['pmcid'] or '-':<12} {r['title'][:78]}")
    print(f"저장 {len(rows)}행 → {OUTDIR / 'prior_art.tsv'}")

    # PMC 공개 전문 — 활성값 표를 읽기 위해. 스크래치패드에만 쓴다.
    for r in rows:
        if not r["pmcid"]:
            print(f"  PMC 없음: PMID {r['pmid']}")
            continue
        body = get(f"{EUTILS}/efetch.fcgi?db=pmc&id={r['pmcid']}&retmode=xml")
        p = SCRATCH / f"PMID{r['pmid']}_{r['pmcid']}.xml"
        p.write_bytes(body)
        txt = body.decode("utf-8", "replace")
        openacc = "활성값표 판독 가능" if len(txt) > 20000 else "초록만(비공개 본문)"
        print(f"  PMID {r['pmid']} → {p.name} {len(body)}B · {openacc}")
        time.sleep(0.4)


if __name__ == "__main__":
    main()
