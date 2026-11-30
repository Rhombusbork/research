"""도구의 실사용 근거를 출판 데이터로 측정한다.

사용:  python3 evidence.py tools.tsv > evidence_YYYY-MM-DD.tsv
입력 tools.tsv 열: name <TAB> query <TAB> release_year <TAB> doi(없으면 -)
  - query: Europe PMC 검색식. 이름이 흔한 단어면 맥락어를 붙인다. 예: "Kosmos" AND "AI scientist"

출력 열 (평가 절차는 ../tools-detailed.md 의 '출판 근거 평가 절차' 참조):
  mentions      출시 이후 본문/초록 언급 논문 수 (Europe PMC)
  per_year      mentions / 출시 후 경과 연수  -> 나이 보정
  recent        최근 2년(올해 포함) 언급 수
  preprint_pct  언급 중 프리프린트 비율  -> 높으면 아직 검증 전
  med_cites     언급 논문 상위 100편(피인용순) 피인용 중앙값 -> 쓰는 논문의 질
  n_cited10     그 100편 중 피인용 10 이상 편수
  paper_cites   도구 원논문 피인용 (OpenAlex)
"""
import csv, json, statistics, sys, time, urllib.parse, urllib.request
from concurrent.futures import ThreadPoolExecutor

EPMC = "https://www.ebi.ac.uk/europepmc/webservices/rest/search?"
THIS_YEAR = time.localtime().tm_year


def get(url, tries=3):
    for i in range(tries):
        try:
            req = urllib.request.Request(url, headers={"User-Agent": "tool-evidence-script"})
            with urllib.request.urlopen(req, timeout=60) as r:
                return json.load(r)
        except Exception:
            time.sleep(2 * (i + 1))
    return None


def epmc(query, page_size=1, sort=None, result_type="lite"):
    p = {"query": query, "format": "json", "pageSize": page_size, "resultType": result_type}
    if sort:
        p["sort"] = sort
    return get(EPMC + urllib.parse.urlencode(p))


def count(query):
    d = epmc(query)
    return d["hitCount"] if d else None


def measure(row):
    name, query, year, doi = row
    year = int(year)
    span = f"PUB_YEAR:[{year} TO {THIS_YEAR}]"
    total = count(f"({query}) AND {span}")
    recent = count(f"({query}) AND PUB_YEAR:[{THIS_YEAR - 1} TO {THIS_YEAR}]")
    preprint = count(f"({query}) AND {span} AND SRC:PPR")
    top = epmc(f"({query}) AND {span}", page_size=100, sort="CITED desc")
    cites = [int(r.get("citedByCount", 0)) for r in (top or {}).get("resultList", {}).get("result", [])]
    paper_cites = "-"
    if doi and doi != "-":
        oa = get("https://api.openalex.org/works/doi:" + urllib.parse.quote(doi))
        paper_cites = oa.get("cited_by_count") if oa else "ERR"
    yrs = max(1, THIS_YEAR - year + 1)
    return [
        name,
        total,
        round(total / yrs, 1) if total is not None else "ERR",
        recent,
        f"{100 * preprint / total:.0f}" if total else "-",
        statistics.median(cites) if cites else "-",
        sum(c >= 10 for c in cites),
        paper_cites,
    ]


def main(path):
    # QUOTE_NONE 필수: 기본값이면 csv가 검색식의 "구절 따옴표"를 지워 단어 검색으로 바뀐다 (2회차 버그).
    rows = [r for r in csv.reader(open(path, encoding="utf-8"), delimiter="\t", quoting=csv.QUOTE_NONE)
            if r and not r[0].startswith("#")]
    w = csv.writer(sys.stdout, delimiter="\t")
    w.writerow(["name", "mentions", "per_year", "recent", "preprint_pct", "med_cites", "n_cited10", "paper_cites"])
    with ThreadPoolExecutor(max_workers=6) as ex:
        for out in ex.map(measure, rows):
            w.writerow(out)
            sys.stdout.flush()


if __name__ == "__main__":
    main(sys.argv[1])
