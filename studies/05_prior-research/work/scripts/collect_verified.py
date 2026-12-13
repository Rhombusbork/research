"""Collect papers from 'verified reproducible' sources, resolve them in OpenAlex, and flag 'good' ones.
Usage: python -I collect_verified.py <out_dir>
Sources: ClaroAI-Bench (HF), sc-HeurekaBench (arXiv 2601.01678 Table 5), CODECHECK register, CORE-Bench train
(Medical Sciences), awesome-reproducible-research 'Runnable Papers', crazyhottommy/papers_to_replicate_figures.
Writes candidates.tsv (all) and shortlist.tsv (selected). Selection rule in SELECT below."""
import csv, json, re, sys, time, base64, subprocess, urllib.request, urllib.parse, html
OUT = sys.argv[1]
UA = {"User-Agent": "research-collector/0.1"}
T1 = {"Nature", "Science", "Cell", "Nature Methods", "Nature Biotechnology", "Nature Genetics", "Nature Medicine",
      "New England Journal of Medicine", "The Lancet"}
T2 = {"Nature Communications", "Nature Machine Intelligence", "Cell Genomics", "Cell Systems", "Genome Biology",
      "Genome Research", "American Journal of Human Genetics", "The American Journal of Human Genetics", "Science Advances",
      "Proceedings of the National Academy of Sciences", "Clinical Pharmacology & Therapeutics"}
SINCE = "2023-12-14"

def get(url, raw=False):
    for i in range(3):
        try:
            with urllib.request.urlopen(urllib.request.Request(url, headers=UA), timeout=60) as r:
                b = r.read(); return b if raw else json.loads(b)
        except Exception as e:
            err = e; time.sleep(2 * (i + 1))
    raise err

def gh_readme(repo):
    out = subprocess.run(["gh", "api", f"repos/{repo}/readme", "--jq", ".content"], capture_output=True, text=True).stdout
    return base64.b64decode(out).decode("utf-8", "ignore")

rows = []
def add(source, evidence, level, doi="", title="", note=""):
    rows.append(dict(source=source, evidence=evidence, level=level, doi=(doi or "").lower().replace("https://doi.org/", "").strip(),
                     title=(title or "").strip(), note=note or ""))

# 1 ClaroAI-Bench
for line in get("https://huggingface.co/datasets/kyleaoconnell22/claroai-bench/resolve/main/results/claroai_bench.jsonl", raw=True).decode().splitlines():
    if not line.strip(): continue
    d = json.loads(line); d5 = str(d.get("D5_score"))
    lvl = "V1" if d5 == "2" else ("V2" if d5 == "1" else "V3")
    add("ClaroAI-Bench", f"D5={d5}/2 total={d.get('total_score')}/{d.get('max_possible_score')}; D5: {str(d.get('D5_justification'))[:120]}", lvl,
        d.get("doi", ""), d.get("title", ""), d.get("modality", ""))
# 2 sc-HeurekaBench (titles from Table 5 / bibliography of arXiv 2601.01678)
for t in ["Human Subcutaneous and Visceral Adipocyte Atlases Uncover Classical and Nonclassical Adipocytes and Depot-specific Patterns",
          "Longitudinal Single-cell Multiomic Atlas of High-risk Neuroblastoma Reveals Chemotherapy-induced Tumor Microenvironment Rewiring",
          "The Cellular and Molecular Cardiac Tissue Responses in Human Inflammatory Cardiomyopathies after SARS-CoV-2 Infection and COVID-19 Vaccination",
          "Molecular and Cellular Dynamics of the Developing Human Neocortex",
          "A Human Embryonic Limb Cell Atlas Resolved in Space and Time",
          "Immune Microniches Shape Intestinal Treg Function", "Human Skeletal Muscle Aging Atlas",
          "Epithelial Zonation Along the Mouse and Human Small Intestine Defines Five Discrete Metabolic Domains",
          "A Single-cell Atlas of the Aging Mouse Ovary", "Cross-disorder and Disease-specific Pathways in Dementia Revealed by Single-cell Genomics",
          "Acute Response to Pathogens in the Early Human Placenta at Single-cell Resolution",
          "Type-I-Interferon-Responsive Microglia Shape Cortical Development and Behavior",
          "Human Uterine Natural Killer Cells Regulate Differentiation of Extravillous Trophoblast Early in Pregnancy"]:
    add("sc-HeurekaBench", "insights re-derived from authors' code and data, manually validated", "V1", title=t)
# 3 CODECHECK register
for d in get("https://codecheck.org.uk/register/register.json"):
    ref = d.get("Work reference") or ""
    doi = re.sub(r"^https?://(dx\.)?doi\.org/", "", ref) if "doi.org" in ref else ""
    add("CODECHECK", f"certificate {d.get('Certificate ID')}", "V1", doi, d.get("Title", ""), d.get("Work venue", ""))
# 4 CORE-Bench train, Medical Sciences (capsule titles only; test split is encrypted and not opened)
for d in get("https://huggingface.co/datasets/siegelz/core-bench/resolve/main/core_train.json"):
    if d["field"] == "Medical Sciences":
        add("CORE-Bench", f"Code Ocean capsule {d['capsule_doi']}", "V2", title=html.unescape(re.sub("<[^>]+>", "", d["capsule_title"])))
# 5 awesome-reproducible-research: Runnable Papers (Code Ocean capsules)
s = gh_readme("leipzig/awesome-reproducible-research")
sec = s[s.find("## Runnable Papers"):]; sec = sec[:sec.find("\n## ", 5)]
txt = [x.strip() for x in re.sub(r"<[^>]+>", "\n", sec).splitlines() if x.strip()]
for i, x in enumerate(txt):
    if "codeocean.com/capsule" in x and i > 0 and "codeocean" not in txt[i - 1]:
        add("awesome-RR Runnable Papers", x, "V2", title=re.sub(r"^.*?(et al\.?|,)\s*", "", txt[i - 1], count=1) or txt[i - 1], note=txt[i - 1][:80])
# 6 papers_to_replicate_figures
s = gh_readme("crazyhottommy/papers_to_replicate_figures")
for m in re.finditer(r"\[([^\]]+)\]\((https?://[^)]+)\)", s):
    t, u = m.groups(); doi = re.search(r"(10\.\d{4,9}/[^\s#?)]+)", u)
    add("papers_to_replicate_figures", "listed with public data accessions (not run)", "V3", doi.group(1) if doi else "", t, u)
for m in re.finditer(r"^\*\s+([^\[\n]+?)\s+(https://www\.nature\.com/articles/[^\s]+|https://www\.science\.org/doi/[^\s]+)", s, re.M):
    t, u = m.groups(); doi = re.search(r"(10\.\d{4,9}/[^\s#?)]+)", u)
    add("papers_to_replicate_figures", "listed with public data accessions (not run)", "V3", doi.group(1) if doi else "s41587/" + u.rsplit("/", 1)[-1], t, u)

# resolve in OpenAlex
def oa(r):
    sel = "id,doi,title,publication_date,primary_location,cited_by_count,citation_normalized_percentile,type,primary_topic"
    try:
        if r["doi"] and not r["doi"].startswith("s41587/"):
            return get(f"https://api.openalex.org/works/doi:{urllib.parse.quote(r['doi'])}?select={sel}")
        doi = re.search(r"nature\.com/articles/(s\d+-\d+-\d+-\w)", r["note"])
        if doi: return get(f"https://api.openalex.org/works/doi:10.1038/{doi.group(1)}?select={sel}")
        t = re.sub(r"^\d{4}\.\s*", "", r["title"])
        q = urllib.parse.quote(re.sub(r"[^\w\s]", " ", t)[:200])
        res = get(f"https://api.openalex.org/works?filter=title.search:{q}&per_page=1&select={sel}")["results"]
        return res[0] if res else None
    except Exception:
        return None
for r in rows:
    w = oa(r); time.sleep(0.3)
    if w is None and r["title"]: time.sleep(3); w = oa(r)
    src = ((w or {}).get("primary_location") or {}).get("source") or {}
    pct = ((w or {}).get("citation_normalized_percentile") or {}).get("value")
    r.update(oa_id=(w or {}).get("id", ""), oa_title=(w or {}).get("title") or "", journal=src.get("display_name") or "",
             date=(w or {}).get("publication_date") or "", cited=(w or {}).get("cited_by_count", ""), pct=pct if pct is not None else "",
             doi=r["doi"] if r["doi"] and not r["doi"].startswith("s41587/") else ((w or {}).get("doi") or "").replace("https://doi.org/", ""))
    r["domain"] = ((((w or {}).get("primary_topic") or {}).get("domain")) or {}).get("display_name", "")
    j = r["journal"].lower(); r["tier"] = "1등급" if j in {x.lower() for x in T1} else ("2등급" if j in {x.lower() for x in T2} else "기타")
    r["recent"] = "Y" if r["date"] >= SINCE else "N"
    r["top10"] = "Y" if r["pct"] != "" and float(r["pct"]) >= 0.9 else "N"
    # title-search sanity: flag if returned title shares few words with the query
    a = set(re.findall(r"\w{4,}", r["title"].lower())); b = set(re.findall(r"\w{4,}", r["oa_title"].lower()))
    r["match"] = "ok" if not r["title"] or (a and len(a & b) / len(a) >= 0.6) else "check"

def SELECT(r):  # good = verified/runnable AND (tier 1-2 OR top-10% cited), title match trusted
    return (r["level"] in ("V1", "V2") and r["domain"] in ("Life Sciences", "Health Sciences")
            and (r["tier"] != "기타" or r["top10"] == "Y") and r["match"] == "ok")
cols = ["level", "tier", "recent", "top10", "domain", "date", "journal", "oa_title", "title", "doi", "cited", "pct", "source", "evidence", "note", "match", "oa_id"]
rank = lambda r: (r["level"], {"1등급": 0, "2등급": 1, "기타": 2}[r["tier"]], r["recent"] != "Y", -int(r["date"][:4]) if r["date"] else 0)
rows.sort(key=rank)
for name, data in (("candidates.tsv", rows), ("shortlist.tsv", [r for r in rows if SELECT(r)])):
    with open(f"{OUT}/{name}", "w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, cols, delimiter="\t", extrasaction="ignore"); w.writeheader(); w.writerows(data)
from collections import Counter
print(len(rows), Counter(r["source"] for r in rows)); print("shortlist", sum(map(SELECT, rows)), "check", sum(r["match"] == "check" for r in rows))

# summary + state for jobs_board.py (completion alert, no Claude needed)
from datetime import datetime, timezone
sl = [r for r in rows if SELECT(r)]
md = ["# 재현 확인 출처 후보 — verified", "", f"- 생성 {datetime.now(timezone.utc):%Y-%m-%d %H:%M} UTC · 후보 {len(rows)} · 선별 {len(sl)} · 제목 대조 실패 {sum(r['match'] == 'check' for r in rows)}",
      "- 선별 규칙: 재현 확인(V1) 또는 실행 패키지(V2) · 생명/보건 영역 · (1·2등급 또는 피인용 상위 10%) · 제목 대조 통과", "",
      "| 출처 | 수 |", "|---|---|"] + [f"| {k} | {v} |" for k, v in Counter(r["source"] for r in rows).items()] + ["",
      "| 수준 | 등급 | 3년내 | 날짜 | 학술지 | 제목 | 출처 | 근거 |", "|---|---|---|---|---|---|---|---|"]
md += [f"| {r['level']} | {r['tier']} | {r['recent']} | {r['date']} | {r['journal']} | {r['oa_title'][:90]} | {r['source']} | {r['evidence'][:60]} |" for r in sl]
open(f"{OUT}/summary.md", "w", encoding="utf-8").write("\n".join(md) + "\n")
json.dump({"unfinished": False, "last_checkpoint": datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%S+0000")},
          open(f"{OUT}/state.json", "w"))
