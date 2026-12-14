"""Semantic axes for companion-code repos: is it general, has anyone else used it, could the user make new results with it,
and what parts are worth salvaging. Deterministic signals only (no LLM); Claude later reads top_digests.md (top K) to judge.
Usage: python -I semantic_axes.py <results/2026-12-13_top> <out_dir> [--top 50]
Runs on Actions (GH_TOKEN for GraphQL). Repos are cloned shallow and read only — never executed.

Axes (default rules, recorded so they can be changed with a note):
  contribution  from title+abstract: 방법·도구 / 자원 / 벤치마크 / 발견
  generality 0-10 designed-for-reuse: manifest 2 · CLI/API entry 2 · docs/tutorial 1 · "your data" usage text 1 · tests 1 ·
                  no hard-coded absolute paths 1 · figure scripts < 20% of code 1 · contribution 방법·도구 1
  external_use    evidence others used it: downloads/month (PyPI·CRAN), forks, stars, paper citation percentile → 높음/중간/낮음
  relevance 0-10  user interests: 약물·PGx 4 · 인과 4 · 통계유전 3 · 유전체 AI 3 · 기타 생명 태그 1 (cap 10)
  productivity    (generality/10 + relevance/10 + external 0/0.5/1 + feasible 0/1) / 4 → 0-1
  salvage         weights/model links, data resources, pipelines, core modules (largest non-figure code files)"""
import csv, json, math, os, re, shutil, subprocess, sys, time, urllib.request, urllib.parse
from collections import Counter
from pathlib import Path

RES, OUT = Path(sys.argv[1]), Path(sys.argv[2])
TOP = int(sys.argv[sys.argv.index("--top") + 1]) if "--top" in sys.argv else 50
TOKEN = os.environ.get("GH_TOKEN", "")
UA = {"User-Agent": "research-collector/0.1"}
(OUT / "digests").mkdir(parents=True, exist_ok=True)

def http(url, data=None, headers=None, raw=False):
    for i in range(3):
        try:
            with urllib.request.urlopen(urllib.request.Request(url, data=data, headers=dict(UA, **(headers or {}))), timeout=60) as r:
                b = r.read(); return b if raw else json.loads(b)
        except urllib.error.HTTPError as e:
            if e.code == 404: return None
            time.sleep(3 * (i + 1))
        except Exception:
            time.sleep(3 * (i + 1))
    return None

rd = lambda f: list(csv.DictReader(open(f, encoding="utf-8"), delimiter="\t"))
cand = [r for r in rd(RES / "companion_candidates.tsv") if r["class"] in ("K1", "K2")]
papers = {r["openalex"]: r for r in rd(RES / "papers.tsv")}
first = {}
for r in cand: first.setdefault(r["repo"].lower(), r)
repos = list(first)

# abstracts (OpenAlex, 50 ids per call)
abst = {}
ids = list({first[k]["openalex"] for k in repos})
for i in range(0, len(ids), 50):
    q = "|".join(ids[i:i + 50])
    d = http(f"https://api.openalex.org/works?filter=openalex:{q}&per_page=50&select=id,abstract_inverted_index") or {}
    for w in d.get("results", []):
        inv = w.get("abstract_inverted_index") or {}
        pos = sorted((p, t) for t, ps in inv.items() for p in ps)
        abst[w["id"].rsplit("/", 1)[-1]] = " ".join(t for _, t in pos)
    time.sleep(0.3)

# fallback: Europe PMC abstract by DOI (OpenAlex omits many publisher abstracts)
for k in repos:
    o = first[k]["openalex"]
    if not abst.get(o) and first[k].get("doi"):
        d = http("https://www.ebi.ac.uk/europepmc/webservices/rest/search?resultType=core&format=json&query="
                 + urllib.parse.quote(f'DOI:"{first[k]["doi"]}"')) or {}
        hit = ((d.get("resultList") or {}).get("result") or [{}])[0]
        abst[o] = re.sub(r"<[^>]+>", "", hit.get("abstractText") or "")
        time.sleep(0.2)

# GitHub metadata (GraphQL, 40 per call)
Q = '{a}: repository(owner: "{o}", name: "{n}") {{ nameWithOwner stargazerCount forkCount pushedAt description homepageUrl licenseInfo {{ spdxId }} issues {{ totalCount }} }}'
meta = {}
for i in range(0, len(repos), 40):
    ch = repos[i:i + 40]
    body = "query {" + " ".join(Q.format(a=f"r{j}", o=r.split("/")[0], n=r.split("/")[1]) for j, r in enumerate(ch)) + "}"
    d = http("https://api.github.com/graphql", data=json.dumps({"query": body}).encode(),
             headers={"Authorization": f"bearer {TOKEN}", "Content-Type": "application/json"}) or {}
    for j, r in enumerate(ch): meta[r] = ((d.get("data") or {}).get(f"r{j}")) or {}
    time.sleep(1)

CODE = {".py", ".r", ".rmd", ".ipynb", ".jl", ".m", ".sh", ".nf", ".smk", ".cpp", ".c", ".rs", ".go", ".java", ".scala"}
FIG = re.compile(r"(^|[_/-])(fig|figure|supp|extended|ed_?fig|panel|plot)[\w-]*", re.I)
ABS = re.compile(r"""["'](/home/|/Users/|/data/|/scratch/|/n/|/mnt/|/gpfs/|/storage/|/project/|/lustre/|[A-Za-z]:\\\\)""")
CLI = re.compile(r"argparse|import click|import typer|docopt|optparse|commandArgs\(|getopt|@click\.command|fire\.Fire")
YOURDATA = re.compile(r"your (own )?data|custom data|new data(set)?s?|apply (it|\w+) to|input file|--input|\bon your\b|to your\b", re.I)
WEIGHTS = {".pt", ".pth", ".ckpt", ".h5", ".onnx", ".safetensors", ".pkl", ".joblib", ".rds"}
DATA = {".csv", ".tsv", ".parquet", ".h5ad", ".rda", ".rdata", ".xlsx", ".vcf", ".bed", ".gz"}
TAGS = {"약물·PGx": (4, r"pharmac|drug|dose|dosing|CYP\d|pharmacogen|ADMET|toxic|therapeut|compound|ligand|clinical trial"),
        "인과": (4, r"causal|mendelian randomi|instrumental variable|counterfactual|treatment effect|target trial"),
        "통계유전": (3, r"GWAS|QTL|heritab|fine-?mapping|polygenic|association stud|imputation|phasing|genetic architecture"),
        "유전체 AI": (3, r"variant effect|foundation model|language model|transformer|deep learning|neural network|sequence model"),
        "단일세포·공간": (1, r"single[- ]cell|scRNA|spatial transcript|spatial omic"),
        "단백질": (1, r"protein structure|structure predict|cryo-?EM|protein design|folding"),
        "영상": (1, r"microscop|image analysis|segmentation")}

def contribution(title, ab, repo, readme=""):
    t = f"{title} {ab[:1500]}"
    if re.match(r"^(An?|The)\s.{0,120}\b(model|method|framework|tool|toolkit|algorithm|approach|platform|software|package|pipeline)\b", title, re.I) \
       or re.search(r"official implementation|is an? (R|Python) package|\bpip install\b|install\.packages|BiocManager::install", readme[:3000]):
        return "방법·도구"
    name = repo.split("/")[1].lower().replace("-", "").replace("_", "")
    if (len(name) >= 4 and name in title.lower().replace("-", "").replace(" ", "")) or re.match(r"^[A-Z][\w.-]{2,}\s*:", title) \
       or re.search(r"\bwe (present|develop|introduce|propose)\b.{0,80}\b(method|tool|framework|algorithm|model|approach|software|package|pipeline|platform)", t, re.I):
        return "방법·도구"
    if re.search(r"\bbenchmark", t, re.I): return "벤치마크"
    if re.search(r"\batlas\b|reference (map|panel|genome)|catalog|compendium|\bresource\b|database|biobank", t, re.I): return "자원"
    return "발견"

def downloads(pkg, lang):
    if not pkg: return 0, ""
    if lang == "R":
        d = http(f"https://cranlogs.r-pkg.org/downloads/total/last-month/{pkg}") or []
        n = (d[0] or {}).get("downloads") if d else 0
        return (n or 0), ("CRAN" if n else "")
    j = http(f"https://pypi.org/pypi/{pkg}/json")
    if not j: return 0, ""
    d = http(f"https://pypistats.org/api/packages/{pkg.lower()}/recent") or {}
    return ((d.get("data") or {}).get("last_month") or 0), "PyPI"

out = []
for repo in repos:
    p = first[repo]; m = meta.get(repo) or {}; pap = papers.get(p["openalex"], {})
    ab = abst.get(p["openalex"], ""); d = Path("clone")
    shutil.rmtree(d, ignore_errors=True)
    try:  # 복제 실패·시간 초과는 그 저장소만 건너뛴다(2026-12-14 run 49144731503이 여기서 통째로 죽음)
        ok = subprocess.run(["git", "clone", "-q", "--depth", "1", "--filter=blob:limit=2m", f"https://github.com/{repo}.git", str(d)],
                            capture_output=True, timeout=300, env=dict(os.environ, GIT_TERMINAL_PROMPT="0")).returncode == 0 if m else False
    except subprocess.TimeoutExpired:
        ok = False; print(repo, "clone timeout", flush=True)
    if not ok: shutil.rmtree(d, ignore_errors=True)
    files = [f for f in d.rglob("*") if f.is_file() and ".git/" not in str(f)] if ok else []
    rel = [str(f.relative_to(d)) for f in files]
    code = [f for f in files if f.suffix.lower() in CODE or f.name in ("Snakefile", "main.nf")]
    figc = [f for f in code if FIG.search(str(f.relative_to(d)))]
    readme = next((f.read_text(errors="ignore") for f in files if f.parent == d and f.name.lower().startswith("readme")), "")
    txt = {}
    for f in code[:400]:
        try: txt[f] = f.read_text(errors="ignore")[:200000]
        except Exception: pass
    alltext = "\n".join(txt.values())
    manifest = [x for x in ("pyproject.toml", "setup.py", "setup.cfg", "DESCRIPTION") if (d / x).exists()]
    pkg, lang = "", ("R" if "DESCRIPTION" in manifest else ("Python" if manifest or any(f.suffix == ".py" for f in code) else ""))
    for x, rx in (("pyproject.toml", r'^\s*name\s*=\s*["\']([^"\']+)'), ("setup.py", r'name\s*=\s*["\']([^"\']+)'),
                  ("setup.cfg", r"^\s*name\s*=\s*(\S+)"), ("DESCRIPTION", r"^Package:\s*(\S+)")):
        if not pkg and (d / x).exists():
            mm = re.search(rx, (d / x).read_text(errors="ignore"), re.M); pkg = mm.group(1) if mm else ""
    entry = bool(re.search(r"console_scripts|\[project\.scripts\]|entry_points", " ".join((d / x).read_text(errors="ignore") for x in manifest if x != "DESCRIPTION"))) \
        or bool(CLI.search(alltext)) or (d / "NAMESPACE").exists() or any(n in rel for n in ("main.nf", "Snakefile", "workflow/Snakefile"))
    docs = any(re.match(r"(docs?|vignettes|tutorials?|examples?)/", x) for x in rel) or bool(m.get("homepageUrl"))
    tests = any(re.match(r"(src/[^/]+/)?(tests?|testthat)/", x) or re.search(r"(^|/)tests?/", x) for x in rel)
    nabs = len(ABS.findall(alltext))
    yourdata = bool(YOURDATA.search(readme))
    contrib = contribution(p["title"], ab, repo, readme)
    gen = 2 * bool(manifest) + 2 * entry + docs + yourdata + tests + (nabs == 0) + (len(figc) < 0.2 * max(len(code), 1)) + (contrib == "방법·도구")
    dl, reg = downloads(pkg, lang)
    stars, forks = m.get("stargazerCount") or 0, m.get("forkCount") or 0
    pct = float(pap.get("pct") or 0)
    ext_pts = (dl >= 1000) * 2 + (dl >= 100) + (forks >= 20) + (stars >= 100) + (pct >= 0.9)
    external = "높음" if ext_pts >= 3 else ("중간" if ext_pts >= 1 else "낮음")
    text = " ".join([p["title"], ab, m.get("description") or "", readme[:4000]])
    tags = [k for k, (w, rx) in TAGS.items() if re.search(rx, text, re.I)]
    rel_score = min(10, sum(TAGS[k][0] for k in tags))
    gpu = len(re.findall(r"\b(GPU|CUDA|A100|V100|H100)\b", readme))
    feasible = gpu <= 2 and not re.search(r"\b(\d{2,}) GPUs|multi-node|slurm", readme, re.I)
    prod = round((gen / 10 + rel_score / 10 + {"높음": 1, "중간": 0.5, "낮음": 0}[external] + feasible) / 4, 2)
    links = sorted(set(re.findall(r"https?://(?:huggingface\.co|zenodo\.org|figshare\.com|doi\.org/10\.5281)[^\s)\]>\"']+", readme)))[:6]
    weights = [x for x in rel if Path(x).suffix.lower() in WEIGHTS][:5]
    datafiles = [x for x in rel if Path(x).suffix.lower() in DATA][:5]
    core = sorted((f for f in code if f not in figc and f.suffix.lower() in (".py", ".r", ".jl", ".cpp", ".rs") and not re.search(r"(^|/)(tests?|docs?|examples?)/", str(f.relative_to(d)))),
                  key=lambda f: -f.stat().st_size)[:5]
    core_s = [f"{f.relative_to(d)} ({f.stat().st_size // 1000}kB)" for f in core]
    salvage = "; ".join(filter(None, ["모델·자료 링크: " + ", ".join(links) if links else "", "가중치 파일: " + ", ".join(weights) if weights else "",
                                      "자료 파일: " + ", ".join(datafiles) if datafiles else "", "핵심 모듈: " + ", ".join(core_s) if core_s else "",
                                      "워크플로: " + ", ".join(x for x in rel if x.endswith(("Snakefile", "main.nf")))[:120] if any(x.endswith(("Snakefile", "main.nf")) for x in rel) else ""]))
    row = dict(repo=m.get("nameWithOwner") or repo, productivity=prod, generality=gen, external=external, relevance=rel_score, feasible="Y" if feasible else "N",
               contribution=contrib, tags=";".join(tags), lang=lang, pkg=pkg, registry=reg, downloads_month=dl, stars=stars, forks=forks, cite_pct=round(pct, 3),
               n_code=len(code), n_fig_scripts=len(figc), abs_paths=nabs, entry="Y" if entry else "", docs="Y" if docs else "", tests="Y" if tests else "",
               your_data_text="Y" if yourdata else "", level=p["level"], journal=p["journal"], date=p["date"], title=p["title"], doi=p["doi"], salvage=salvage)
    out.append(row)
    clean_readme = re.sub(r"\s+", " ", re.sub(r"<[^>]+>|!\[[^]]*\]\([^)]*\)", "", readme))
    dg = [f"## {row['repo']} — {p['journal']} {p['date'][:4]}", f"논문: {p['title']} (doi {p['doi']})",
          f"축: 생산성 {prod} · 범용성 {gen}/10 · 외부 사용 {external} (월 다운로드 {dl}, 포크 {forks}, 별 {stars}, 피인용 백분위 {pct:.2f}) · 관련성 {rel_score} [{row['tags']}] · 기여 {contrib} · 개인 자원 {row['feasible']}",
          f"신호: 코드 {len(code)} · 그림 스크립트 {len(figc)} · 절대경로 {nabs} · 진입점 {row['entry'] or '-'} · 문서 {row['docs'] or '-'} · 테스트 {row['tests'] or '-'} · '내 자료' 안내 {row['your_data_text'] or '-'}",
          f"초록: {ab[:700]}", f"README: {clean_readme[:900]}",
          f"부품 후보: {salvage or '-'}", ""]
    (OUT / "digests" / (row["repo"].replace("/", "__") + ".md")).write_text("\n".join(dg), encoding="utf-8")
    shutil.rmtree(d, ignore_errors=True)
    print(row["repo"], prod, gen, external, flush=True)

out.sort(key=lambda r: (-r["productivity"], -r["generality"]))
with open(OUT / "semantic.tsv", "w", encoding="utf-8", newline="") as f:
    w = csv.DictWriter(f, list(out[0].keys()), delimiter="\t"); w.writeheader(); w.writerows(out)
top = out[:TOP]
(OUT / "top_digests.md").write_text("# 상위 디지스트 (생산성 순)\n\n" + "\n".join(
    (OUT / "digests" / (r["repo"].replace("/", "__") + ".md")).read_text(encoding="utf-8") for r in top), encoding="utf-8")
cc, ec = Counter(r["contribution"] for r in out), Counter(r["external"] for r in out)
md = ["# 의미 축 분류 — semantic", "", f"- 저장소 {len(out)} · 기여: " + " · ".join(f"{k} {v}" for k, v in cc.most_common()),
      "- 외부 사용 증거: " + " · ".join(f"{k} {v}" for k, v in ec.most_common()),
      f"- 범용성 7점 이상 {sum(r['generality'] >= 7 for r in out)} · 관련성 3점 이상 {sum(r['relevance'] >= 3 for r in out)} · 개인 자원 가능 {sum(r['feasible'] == 'Y' for r in out)}",
      f"- 판정은 결정적 신호. Claude 판독용: top_digests.md (상위 {len(top)})", "",
      "| 생산성 | 범용성 | 외부 사용 | 관련성 | 기여 | 태그 | 저장소 | 논문 |", "|---|---|---|---|---|---|---|---|"]
md += [f"| {r['productivity']} | {r['generality']} | {r['external']} | {r['relevance']} | {r['contribution']} | {r['tags']} | {r['repo']} | {r['journal']} {r['date'][:4]} {r['title'][:60]} |" for r in top]
(OUT / "summary.md").write_text("\n".join(md) + "\n", encoding="utf-8")
from datetime import datetime, timezone
json.dump({"unfinished": False, "last_checkpoint": datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%S+0000")}, open(OUT / "state.json", "w"))
