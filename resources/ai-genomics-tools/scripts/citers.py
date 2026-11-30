"""축 1-2 (논문 인용 역추적): 씨앗 논문들을 인용한 논문을 OpenAlex에서 모은다.

사용:  python3 citers.py seeds.tsv out_prefix [max_per_seed]
입력 seeds.tsv 열: name <TAB> doi
출력:
  <out_prefix>_citers.tsv     인용 논문 전체. n_seeds(씨앗 몇 개를 함께 인용했나) 내림차순
  <out_prefix>_systems.tsv    제목에서 뽑은 시스템 이름 후보 ("Name: ..." 형식 + 에이전트 관련어)

해석:
  n_seeds 높음  = 이 분야를 넓게 보는 논문 (리뷰, 벤치마크, 경쟁 시스템) -> 다음 판독 대상
  systems       = 목록에 없던 새 도구 후보 -> evidence.py 로 출판 근거 측정
"""
import csv, json, re, sys, time, urllib.parse, urllib.request
from collections import defaultdict

API = "https://api.openalex.org/"
AGENTY = re.compile(r"agent|LLM|language model|autonomous|co-?scientist|copilot|benchmark|GPT|multi-agent|agentic", re.I)
NAME = re.compile(r"^\s*([A-Z][A-Za-z0-9\-\+\.]{2,}(?:[ \-][A-Z0-9][A-Za-z0-9\-]+){0,2})\s*:")


def get(url, tries=4):
    for i in range(tries):
        try:
            req = urllib.request.Request(url, headers={"User-Agent": "tool-evidence-script"})
            with urllib.request.urlopen(req, timeout=60) as r:
                return json.load(r)
        except Exception:
            time.sleep(2 * (i + 1))
    return None


def work_id(doi):
    w = get(API + "works/doi:" + urllib.parse.quote(doi))
    return (w["id"].rsplit("/", 1)[-1], w.get("cited_by_count")) if w else (None, None)


def citers(wid, cap):
    # 주의: OpenAlex는 API 키 없이 cursor 페이지 넘김을 막는다(2쪽부터 401, 2026-11 확인).
    # page 번호 방식은 키 없이 동작한다. 200편에서 멈추면 이 부분을 의심할 것.
    out, page = [], 1
    sel = "id,display_name,publication_year,cited_by_count,doi,primary_location,type"
    while len(out) < cap:
        d = get(API + "works?" + urllib.parse.urlencode(
            {"filter": f"cites:{wid}", "per-page": 200, "page": page, "select": sel}))
        if not d or not d["results"]:
            break
        out += d["results"]
        if len(out) >= d["meta"]["count"]:
            break
        page += 1
    return out[:cap]


def main(seeds_path, prefix, cap=2000):
    seeds = [r for r in csv.reader(open(seeds_path, encoding="utf-8"), delimiter="\t", quoting=csv.QUOTE_NONE)
             if r and not r[0].startswith("#")]
    hits, info = defaultdict(set), {}
    for name, doi in seeds:
        wid, cites = work_id(doi)
        if not wid:
            print(f"! {name}: DOI 조회 실패 {doi}", file=sys.stderr)
            continue
        cs = citers(wid, int(cap))
        print(f"{name}\t피인용 {cites}\t수집 {len(cs)}", file=sys.stderr)
        for w in cs:
            hits[w["id"]].add(name)
            info[w["id"]] = w

    rows = []
    for wid, names in hits.items():
        w = info[wid]
        src = ((w.get("primary_location") or {}).get("source") or {}).get("display_name") or ""
        rows.append([len(names), w.get("cited_by_count", 0), w.get("publication_year"), src[:40],
                     (w.get("display_name") or "")[:160], w.get("doi") or wid, ",".join(sorted(names))])
    rows.sort(key=lambda r: (-r[0], -(r[1] or 0)))
    with open(prefix + "_citers.tsv", "w", encoding="utf-8", newline="") as f:
        wr = csv.writer(f, delimiter="\t")
        wr.writerow(["n_seeds", "cited_by", "year", "venue", "title", "doi", "seeds"])
        wr.writerows(rows)

    systems = []
    for r in rows:
        m = NAME.match(r[4])
        if m and AGENTY.search(r[4]):
            systems.append([m.group(1), r[0], r[1], r[2], r[3], r[4], r[5]])
    with open(prefix + "_systems.tsv", "w", encoding="utf-8", newline="") as f:
        wr = csv.writer(f, delimiter="\t")
        wr.writerow(["system", "n_seeds", "cited_by", "year", "venue", "title", "doi"])
        wr.writerows(systems)
    print(f"인용 논문 {len(rows)}편, 시스템 후보 {len(systems)}개", file=sys.stderr)


if __name__ == "__main__":
    main(*sys.argv[1:])
