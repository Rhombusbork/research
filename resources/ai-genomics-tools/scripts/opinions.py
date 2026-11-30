"""축 2-5 (현직자 의견): 공식 공개 API로 의견을 모은다.

사용:  python3 -I opinions.py out.tsv
출처:
  - Hacker News 댓글: Algolia 검색 API (hn.algolia.com/api, 공식)
  - Stack Exchange Bioinformatics 질문·답변: api.stackexchange.com (공식, 키 없이 하루 300회)
수집하지 않는 곳: Reddit(운영 측이 AI 수집 차단), Biostars(Cloudflare 확인), Bluesky 공개 API(403) — 우회하지 않는다.

필터: 본문에 AI 단어와 생물 단어가 모두 있어야 남긴다.
출력 열: source, date, id, url, points, text(최대 700자)
"""
import csv, html, json, re, sys, time, urllib.parse, urllib.request

AI = re.compile(r"\b(LLM|LLMs|GPT|ChatGPT|Claude|Gemini|Copilot|Cursor|AI agent|agents?|Biomni|language model|vibe.?cod)", re.I)
BIO = re.compile(r"bioinformatic|genom|RNA-?seq|single.?cell|scRNA|GWAS|Mendelian|variant call|sequenc|protein|transcriptom|computational biolog|biolog", re.I)
UA = {"User-Agent": "tool-evidence-script"}

HN_QUERIES = ["bioinformatics LLM", "bioinformatics Claude", "bioinformatics ChatGPT", "bioinformatics AI agent",
              "computational biology LLM", "biology AI agent", "Biomni", "single cell LLM", "genomics LLM",
              "GWAS LLM", "Mendelian randomization", "Claude Code biology", "AI scientist biology",
              "bioinformatician AI", "RNA-seq ChatGPT", "protein design AI agent", "FutureHouse", "AI co-scientist"]
SE_QUERIES = ["chatgpt", "LLM", "large language model", "claude", "copilot", "AI generated", "AI agent"]


def get(url):
    for i in range(4):
        try:
            req = urllib.request.Request(url, headers=UA)
            with urllib.request.urlopen(req, timeout=60) as r:
                raw = r.read()
                if r.headers.get("Content-Encoding") == "gzip":
                    import gzip
                    raw = gzip.decompress(raw)
                return json.loads(raw)
        except Exception:
            time.sleep(3 * (i + 1))
    return None


def clean(t):
    t = html.unescape(re.sub(r"<[^>]+>", " ", t or ""))
    return re.sub(r"\s+", " ", t).strip()


rows, seen = [], set()
for q in HN_QUERIES:
    for page in range(3):
        d = get("https://hn.algolia.com/api/v1/search?" + urllib.parse.urlencode(
            {"query": q, "tags": "comment", "hitsPerPage": 100, "page": page}))
        if not d or not d.get("hits"):
            break
        for h in d["hits"]:
            t = clean(h.get("comment_text"))
            if h["objectID"] in seen or not (AI.search(t) and BIO.search(t)) or len(t) < 80:
                continue
            seen.add(h["objectID"])
            rows.append(["HN", (h.get("created_at") or "")[:10], h["objectID"],
                         f"https://news.ycombinator.com/item?id={h['objectID']}", h.get("points") or "", t[:700]])
        time.sleep(0.5)

for q in SE_QUERIES:
    for kind in ["questions", "answers"]:
        d = get("https://api.stackexchange.com/2.3/search/excerpts?" + urllib.parse.urlencode(
            {"site": "bioinformatics", "q": q, "pagesize": 100, "type": kind[:-1] if kind == "answers" else "question"}))
        for it in (d or {}).get("items", []):
            pid = str(it.get("answer_id") or it.get("question_id"))
            t = clean((it.get("title") or "") + " — " + (it.get("excerpt") or it.get("body") or ""))
            if pid in seen or not AI.search(t):
                continue
            seen.add(pid)
            date = time.strftime("%Y-%m-%d", time.gmtime(it.get("creation_date", 0)))
            rows.append(["SE", date, pid, f"https://bioinformatics.stackexchange.com/q/{it.get('question_id')}",
                         it.get("score", ""), t[:700]])
        time.sleep(1)

rows.sort(key=lambda r: r[1], reverse=True)
with open(sys.argv[1], "w", encoding="utf-8", newline="") as f:
    w = csv.writer(f, delimiter="\t")
    w.writerow(["source", "date", "id", "url", "points", "text"])
    w.writerows(rows)
print(f"수집 {len(rows)}건 (HN {sum(r[0]=='HN' for r in rows)}, SE {sum(r[0]=='SE' for r in rows)})", file=sys.stderr)
