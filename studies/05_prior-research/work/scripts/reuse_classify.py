"""Classify companion-code repos by how reusable they are for new work (static signals only).
Usage: python -I reuse_classify.py <companion_candidates.tsv> <out_dir> [--n-exec 160]
Input rows: K1/K2 (companion-likely) from classify_companion.py. Runs on Actions (GH_TOKEN), GraphQL in batches.
Outputs: reuse.tsv (all repos, score, kind, interest tags), exec_targets.tsv (Python repos to run), summary.md.
Score (0-10, default weights, recorded here; change only with a note in the report):
  published on PyPI/CRAN/Bioconductor/bioconda 3 · tests 1.5 · CI 1 · docs/examples 1 · license 1 ·
  pushed within 365 days 1 · any release 0.5 · stars>=50 0.5 · install instructions in README 0.5
Kind: 도구(배포) = published · 도구(미배포) = package manifest, not published · 분석 코드 = neither."""
import csv, json, os, re, sys, time, urllib.request, urllib.parse
from collections import Counter
from datetime import datetime, timezone

SRC, OUT = sys.argv[1], sys.argv[2]
N_EXEC = int(sys.argv[sys.argv.index("--n-exec") + 1]) if "--n-exec" in sys.argv else 160
TOKEN = os.environ.get("GH_TOKEN") or os.environ.get("GITHUB_TOKEN", "")
UA = {"User-Agent": "research-collector/0.1"}

def http(url, data=None, headers=None, raw=False, tries=3):
    h = dict(UA, **(headers or {}))
    for i in range(tries):
        try:
            req = urllib.request.Request(url, data=data, headers=h)
            with urllib.request.urlopen(req, timeout=60) as r:
                b = r.read(); return b if raw else json.loads(b)
        except urllib.error.HTTPError as e:
            if e.code == 404: return None
            time.sleep(3 * (i + 1))
        except Exception:
            time.sleep(3 * (i + 1))
    return None

rows = [r for r in csv.DictReader(open(SRC, encoding="utf-8"), delimiter="\t") if r["class"] in ("K1", "K2")]
papers = {}
for r in rows:
    papers.setdefault(r["repo"].lower(), r)
repos = sorted(papers)

Q = """{alias}: repository(owner: "{o}", name: "{n}") {{
  nameWithOwner stargazerCount forkCount isArchived pushedAt description homepageUrl
  licenseInfo {{ spdxId }} releases {{ totalCount }} defaultBranchRef {{ name }}
  root: object(expression: "HEAD:") {{ ... on Tree {{ entries {{ name type }} }} }}
  wf: object(expression: "HEAD:.github/workflows") {{ ... on Tree {{ entries {{ name }} }} }}
  src: object(expression: "HEAD:src") {{ ... on Tree {{ entries {{ name type }} }} }}
}}"""
meta = {}
for i in range(0, len(repos), 40):
    chunk = repos[i:i + 40]
    body = "query {" + "\n".join(Q.format(alias=f"r{j}", o=r.split("/")[0], n=r.split("/")[1]) for j, r in enumerate(chunk)) + "}"
    res = http("https://api.github.com/graphql", data=json.dumps({"query": body}).encode(),
               headers={"Authorization": f"bearer {TOKEN}", "Content-Type": "application/json"}) or {}
    for j, r in enumerate(chunk):
        meta[r] = ((res.get("data") or {}).get(f"r{j}")) or {}
    time.sleep(1)

def raw(repo, branch, path):
    b = http(f"https://raw.githubusercontent.com/{repo}/{branch}/{urllib.parse.quote(path)}", raw=True, tries=2)
    return b.decode("utf-8", "ignore") if b else ""

bioc = set()
v = http("https://bioconductor.org/packages/release/bioc/VIEWS", raw=True)
if v: bioc = set(re.findall(r"^Package: (\S+)", v.decode("utf-8", "ignore"), re.M))

TAGS = {
    "약물·PGx": r"pharmac|drug|dose|dosing|CYP\d|pharmacogen|ADMET|toxic|therapeut|compound|ligand",
    "인과": r"causal|mendelian randomi|instrumental variable|counterfactual|treatment effect",
    "유전체 AI": r"variant effect|foundation model|language model|transformer|deep learning|neural network",
    "통계유전": r"GWAS|QTL|heritab|fine-?mapping|polygenic|association stud|imputation|phasing",
    "단일세포·공간": r"single[- ]cell|scRNA|spatial transcript|spatial omic",
    "단백질": r"protein|structure predict|cryo-?EM|folding",
    "영상": r"imag|microscop|segmentation",
}
now = datetime.now(timezone.utc)
out = []
for repo in repos:
    m = meta.get(repo) or {}
    p = papers[repo]
    root = {e["name"].lower(): e["type"] for e in ((m.get("root") or {}).get("entries") or [])}
    srcd = {e["name"].lower() for e in ((m.get("src") or {}).get("entries") or [])}
    br = (m.get("defaultBranchRef") or {}).get("name") or "main"
    readme_name = next((e["name"] for e in ((m.get("root") or {}).get("entries") or []) if e["name"].lower().startswith("readme")), "")
    readme = raw(m.get("nameWithOwner") or repo, br, readme_name) if readme_name else ""
    lang = "R" if "description" in root else ("Python" if {"pyproject.toml", "setup.py", "setup.cfg", "requirements.txt", "environment.yml"} & set(root) else "")
    pkg = ""
    if "pyproject.toml" in root:
        t = raw(m.get("nameWithOwner") or repo, br, "pyproject.toml")
        mm = re.search(r'^\s*name\s*=\s*["\']([^"\']+)', t, re.M); pkg = mm.group(1) if mm else ""
    if not pkg and "setup.py" in root:
        t = raw(m.get("nameWithOwner") or repo, br, "setup.py")
        mm = re.search(r'name\s*=\s*["\']([^"\']+)', t); pkg = mm.group(1) if mm else ""
    if not pkg and "setup.cfg" in root:
        t = raw(m.get("nameWithOwner") or repo, br, "setup.cfg")
        mm = re.search(r'^\s*name\s*=\s*(\S+)', t, re.M); pkg = mm.group(1) if mm else ""
    if lang == "R":
        t = raw(m.get("nameWithOwner") or repo, br, "DESCRIPTION")
        mm = re.search(r"^Package:\s*(\S+)", t, re.M); pkg = mm.group(1) if mm else ""
    published = []
    if pkg:
        if lang == "R":
            if http(f"https://crandb.r-pkg.org/{pkg}"): published.append("CRAN")
            if pkg in bioc: published.append("Bioconductor")
        else:
            if http(f"https://pypi.org/pypi/{pkg}/json"): published.append("PyPI")
        if http(f"https://api.anaconda.org/package/bioconda/{pkg.lower()}"): published.append("bioconda")
    tests = bool({"tests", "test", "testthat"} & set(root)) or "tests" in srcd or ("tests" in root)
    if lang == "R" and "tests" in root: tests = True
    ci = bool((m.get("wf") or {}).get("entries")) or ".travis.yml" in root
    docs = bool({"docs", "doc", "vignettes", "examples", "example", "tutorials", "tutorial", "notebooks"} & set(root)) or bool(m.get("homepageUrl"))
    lic = ((m.get("licenseInfo") or {}).get("spdxId") or "")
    pushed = m.get("pushedAt") or ""
    fresh = bool(pushed) and (now - datetime.fromisoformat(pushed.replace("Z", "+00:00"))).days <= 365
    stars = m.get("stargazerCount") or 0
    install = bool(re.search(r"pip install|install\.packages|BiocManager::install|conda (env )?(create|install)|devtools::install|remotes::install|docker (pull|run)", readme))
    gpu = len(re.findall(r"\bGPU|CUDA|A100|V100|H100\b", readme))
    score = (3 if published else 0) + 1.5 * tests + ci + docs + (1 if lic and lic != "NOASSERTION" else 0) + fresh \
        + 0.5 * bool((m.get("releases") or {}).get("totalCount")) + 0.5 * (stars >= 50) + 0.5 * install
    kind = "도구(배포)" if published else ("도구(미배포)" if pkg else "분석 코드")
    text = " ".join([p["title"], m.get("description") or "", readme[:3000]])
    tags = [k for k, rx in TAGS.items() if re.search(rx, text, re.I)]
    out.append(dict(repo=m.get("nameWithOwner") or repo, alive="Y" if m else "N", score=round(score, 1), kind=kind, lang=lang, pkg=pkg,
                    published=";".join(published), tests="Y" if tests else "", ci="Y" if ci else "", docs="Y" if docs else "",
                    license=lic, pushed=pushed[:10], stars=stars, releases=(m.get("releases") or {}).get("totalCount", ""),
                    install_doc="Y" if install else "", gpu_mentions=gpu, tags=";".join(tags), level=p["level"], cls=p["class"],
                    journal=p["journal"], date=p["date"], title=p["title"], doi=p["doi"], branch=br,
                    root_files=";".join(sorted(k for k in root if k in ("pyproject.toml", "setup.py", "setup.cfg", "requirements.txt", "environment.yml", "dockerfile", "description")))))
    time.sleep(0.2)

out.sort(key=lambda r: (-r["score"], r["repo"]))
cols = list(out[0].keys()) if out else []
with open(f"{OUT}/reuse.tsv", "w", encoding="utf-8", newline="") as f:
    w = csv.DictWriter(f, cols, delimiter="\t"); w.writeheader(); w.writerows(out)
# execution targets: Python, alive, installable manifest, few GPU mentions; highest score first
tg = [r for r in out if r["alive"] == "Y" and r["lang"] == "Python" and r["gpu_mentions"] <= 2
      and re.search(r"pyproject|setup|requirements", r["root_files"])][:N_EXEC]
with open(f"{OUT}/exec_targets.tsv", "w", encoding="utf-8", newline="") as f:
    w = csv.DictWriter(f, cols, delimiter="\t"); w.writeheader(); w.writerows(tg)
kc = Counter(r["kind"] for r in out); tc = Counter(t for r in out for t in r["tags"].split(";") if t)
md = [f"# 재사용성 분류 — reuse (정적 신호)", "", f"- 저장소 {len(out)} · 살아 있음 {sum(r['alive']=='Y' for r in out)} · 실행 대상 {len(tg)}",
      "- 종류: " + " · ".join(f"{k} {v}" for k, v in kc.items()), "- 관심 태그: " + " · ".join(f"{k} {v}" for k, v in tc.most_common()), "",
      "| 점수 | 종류 | 언어 | 배포 | 테스트 | CI | 태그 | 저장소 | 논문 |", "|---|---|---|---|---|---|---|---|---|"]
md += [f"| {r['score']} | {r['kind']} | {r['lang']} | {r['published']} | {r['tests']} | {r['ci']} | {r['tags']} | {r['repo']} | {r['journal']} {r['date'][:4]} {r['title'][:60]} |" for r in out[:40]]
open(f"{OUT}/summary_static.md", "w", encoding="utf-8").write("\n".join(md) + "\n")
print(len(out), kc, len(tg))
