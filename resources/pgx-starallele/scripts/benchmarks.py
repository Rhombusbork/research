"""이미 나온 독립 벤치마크를 센다. 빈 자리를 찾으려면 먼저 찬 자리를 알아야 한다.

사용:  python3 benchmarks.py > ../round1/benchmarks_YYYY-MM-DD.tsv
       python3 benchmarks.py --titles > ../round1/benchmark_titles_YYYY-MM-DD.tsv

경로 1 (도구축): 도구 이름이 본문에 나오는 논문 중 비교·평가 성격의 논문
경로 2 (유전자축): 유전자 + 도구 + 비교어
두 경로의 수가 어긋나면 검색식을 의심한다 (측정 도구도 검증한다).
"""
import json, sys, time, urllib.parse, urllib.request
from concurrent.futures import ThreadPoolExecutor

EPMC = "https://www.ebi.ac.uk/europepmc/webservices/rest/search?"

TOOLS = ["Aldy", "Cyrius", "StellarPGx", "PharmCAT", "PyPGx", "Stargazer", "Astrolabe",
         "Constellation", "DRAGEN", "Hiwei", "Optitype"]
CMP = ('(concordance OR benchmark OR benchmarking OR "compared" OR comparison '
       'OR evaluation OR "head-to-head" OR discordance OR agreement)')
MULTI = ('("Aldy" OR "Cyrius" OR "StellarPGx" OR "PharmCAT" OR "PyPGx" OR "Stargazer")')


def get(url, tries=4):
    for i in range(tries):
        try:
            req = urllib.request.Request(url, headers={"User-Agent": "pgx-survey-script"})
            with urllib.request.urlopen(req, timeout=90) as r:
                return json.load(r)
        except Exception:
            time.sleep(2 * (i + 1))
    return None


def search(query, page_size=1, sort=None):
    p = {"query": query, "format": "json", "pageSize": page_size, "resultType": "core" if page_size > 1 else "lite"}
    if sort:
        p["sort"] = sort
    return get(EPMC + urllib.parse.urlencode(p))


def count(q):
    d = search(q)
    return d["hitCount"] if d else None


def tool_row(t):
    q = f'"{t}" AND (pharmacogen* OR "star allele" OR diplotype)'
    return [t, count(q), count(f"({q}) AND {CMP}"),
            count(f"({q}) AND {CMP} AND PUB_YEAR:[2023 TO 2026]"),
            count(f"({q}) AND {CMP} AND PUB_YEAR:[2025 TO 2026]")]


def titles():
    """최근 독립 비교 논문 목록. 사람이 읽고 분류한다."""
    q = (f'{MULTI} AND {CMP} AND (pharmacogen* OR "star allele" OR diplotype) '
         f'AND PUB_YEAR:[2023 TO 2026]')
    d = search(q, page_size=100, sort="P_PDATE_D desc")
    rows = (d or {}).get("resultList", {}).get("result", [])
    print("\t".join(["year", "journal", "pmid", "doi", "title"]))
    for r in rows:
        print("\t".join([
            str(r.get("pubYear", "")),
            (r.get("journalTitle") or r.get("bookOrReportDetails", {}).get("publisher", "") or "-")[:40],
            r.get("pmid", "-"), r.get("doi", "-"),
            (r.get("title") or "").replace("\t", " ").strip(),
        ]))


def main():
    if "--titles" in sys.argv:
        titles()
        return
    with ThreadPoolExecutor(max_workers=4) as ex:
        rows = list(ex.map(tool_row, TOOLS))
    print("\t".join(["tool", "pgx_mentions", "with_compare", "cmp_2023_26", "cmp_2025_26"]))
    for r in rows:
        print("\t".join(str(x) for x in r))


if __name__ == "__main__":
    main()
