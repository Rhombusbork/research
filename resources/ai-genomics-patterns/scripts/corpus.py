"""AI x 유전체 논문 모집단을 Europe PMC에서 통째로 받는다.

모집단 정의 (제목·초록 기준, 2023-01-01 ~ 실행일):
  AI 용어 하나 이상  AND  유전체 용어 하나 이상
AI 용어는 LLM·에이전트·생물 기초모델(이름 포함)로 한정했다. 일반 딥러닝은 뺐다.

사용: python3 -I corpus.py <출력 TSV> <종료일 YYYY-MM-DD>
출력 열: id, source, pmid, doi, year, first_pdate, pubtype, journal, cited, title, abstract
초록이 든 전체 파일은 커밋하지 않는다(.gitignore). 메타데이터만 따로 커밋한다.
"""
import csv, html, json, re, sys, time, urllib.parse, urllib.request

E = "https://www.ebi.ac.uk/europepmc/webservices/rest/search?"

AI = ('TITLE_ABS:("large language model" OR "large language models" OR LLM OR LLMs '
      'OR "foundation model" OR "foundation models" OR "language model" OR "language models" '
      'OR "AI agent" OR "AI agents" OR agentic OR "GPT-4" OR "GPT-4o" OR ChatGPT OR Claude '
      'OR Gemini OR "generative AI" OR AlphaGenome OR Enformer OR Borzoi OR "Evo 2" '
      'OR "Nucleotide Transformer" OR DNABERT OR HyenaDNA OR scGPT OR Geneformer OR AlphaMissense)')
GEN = ('TITLE_ABS:(genom* OR transcriptom* OR "single-cell" OR "single cell" OR scRNA-seq OR GWAS '
       'OR "genome-wide" OR "genetic variant" OR "genetic variants" OR "variant effect" '
       'OR pharmacogenom* OR pharmacogenet* OR epigenom* OR "gene expression" OR "DNA sequence" '
       'OR "DNA sequences" OR "regulatory sequence" OR "mendelian randomization" OR "polygenic")')


def get(params, tries=5):
    u = E + urllib.parse.urlencode(params)
    for i in range(tries):
        try:
            r = urllib.request.Request(u, headers={"User-Agent": "lit-scan"})
            with urllib.request.urlopen(r, timeout=120) as f:
                return json.load(f)
        except Exception as e:
            sys.stderr.write(f"retry {i+1}: {e}\n")
            time.sleep(2 * (i + 1))
    raise SystemExit("Europe PMC 응답 없음")


def clean(s):
    s = html.unescape(s or "")
    s = re.sub(r"<[^>]+>", " ", s)
    return re.sub(r"\s+", " ", s).strip()


def main(out, end):
    q = f"{AI} AND {GEN} AND FIRST_PDATE:[2023-01-01 TO {end}]"
    cur, rows, total = "*", [], None
    while True:
        d = get({"query": q, "format": "json", "pageSize": 1000,
                 "resultType": "core", "cursorMark": cur})
        total = d["hitCount"]
        res = d.get("resultList", {}).get("result", [])
        for r in res:
            pts = r.get("pubTypeList", {}).get("pubType", [])
            rows.append({
                "id": r.get("id", ""), "source": r.get("source", ""),
                "pmid": r.get("pmid", ""), "doi": r.get("doi", ""),
                "year": r.get("pubYear", ""), "first_pdate": r.get("firstPublicationDate", ""),
                "pubtype": "|".join(pts),
                "journal": (r.get("journalInfo", {}).get("journal", {}) or {}).get("title", "")
                           or r.get("bookOrReportDetails", {}).get("publisher", "") or r.get("source", ""),
                "cited": r.get("citedByCount", 0),
                "title": clean(r.get("title")), "abstract": clean(r.get("abstractText")),
            })
        sys.stderr.write(f"{len(rows)}/{total}\n")
        nc = d.get("nextCursorMark")
        if not res or not nc or nc == cur:
            break
        cur = nc
        time.sleep(0.3)
    with open(out, "w", newline="") as f:
        w = csv.DictWriter(f, fieldnames=list(rows[0].keys()), delimiter="\t")
        w.writeheader()
        w.writerows(rows)
    sys.stderr.write(f"query: {q}\nhitCount={total}, saved={len(rows)}\n")


if __name__ == "__main__":
    main(sys.argv[1], sys.argv[2])
