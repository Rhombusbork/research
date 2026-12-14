"""코드 효용 분류: 1단계가 모은 모든 GitHub 저장소(분야·재현 등급 무관)를 "이 코드로 새 결과를 낼 수 있는 길"로 분류한다.
결정적 신호만 쓴다(LLM 없음). Claude는 top_digests.md(경로별 상위)만 읽고 의미를 판정한다.
Usage: python -I utility_axes.py <results/2026-12-13_top> <out_dir> [--top-per-path 15] [--workers 8] [--deadline-min 330]
       [--limit N] [--no-push] [--score-only]
저장소는 얕게(--no-checkout, 작은 blob만) 받아 읽기만 한다. 실행하지 않는다. 행은 rows.jsonl에 쌓이고 재실행 시 이어 간다.
--score-only: 복제 없이 rows.jsonl로 점수·요약만 다시 만든다(점수식 바꿀 때).

기본 규칙(2026-12-14, 바꾸면 보고서에 기록):
  역할      K1 동반(Code availability, 연결 논문 <=2) · K2 공용(CA, >=3) · K3 출처 약함(본문·참고문헌만, <=2) · K4 남의 도구(본문·참고문헌만, >=3)
  효용 경로(복수, 강도 0-2)
    U1 도구 적용  새 자료에 그대로 돌린다: 패키지/워크플로 + 진입점 + (문서·"내 자료" 안내·예제 자료). 등록 패키지·테스트·K4면 2
    U2 자원 재사용 가중치·모델/자료 링크(HF·Zenodo·Figshare)·논문의 Zenodo 자료/모델·기여 유형 자원/벤치마크. 가중치·HF면 2
    U3 부품 이식  비그림 핵심 모듈 >=10kB + (모델 정의 또는 패키지 구조). 모델 정의+가중치면 2
    U4 분석 연장  워크플로 관리자 또는 번호 매긴 단계 스크립트 3개 이상, 논문 자료 공개. 워크플로 관리자+공개면 2. 자료 통제·요청이면 0
    U5 재현 전용  위 경로가 모두 0
  범용성 0-10  패키지 2 · 진입점 2 · 문서 1 · "내 자료" 안내 1 · 테스트 1 · 절대경로 없음 1 · 그림 스크립트 <20% 1 · 예제 자료/컨테이너 1
  외부 사용 0-1 (월 다운로드 >=1000 2, >=100 1 · 포크>=20 1 · 별>=100 1, >=1000 +1 · 1등급 논문 연결 수-1 최대 2 · 피인용 상위 10% 1) / 8
  실행 가능  N: SLURM·대형 GPU(A100/H100/다중 GPU/TPU)·TB 규모 · 조건부: GPU 언급 3회 이상 · Y: 그 외
  라이선스   허용형 1 · 카피레프트 0.8 · NOASSERTION(자체 문구) 0.5 · 없음 0.2(재사용 법적 근거 없음)
  효용 점수  0.35·경로(강도 합/3, 최대 1) + 0.25·범용성/10 + 0.20·외부 사용 + 0.10·실행 가능(Y1/조건부0.5) + 0.10·라이선스
  분야 관련성은 점수에 넣지 않는다(사용자 지정 2026-12-14). 논문 분야는 정보 열로만 둔다."""
import csv, json, os, re, shutil, subprocess, sys, tempfile, threading, time, urllib.request, urllib.parse
from collections import Counter, defaultdict
from concurrent.futures import ThreadPoolExecutor, wait, FIRST_COMPLETED
from datetime import datetime, timezone
from pathlib import Path

RES, OUT = Path(sys.argv[1]).resolve(), Path(sys.argv[2]).resolve()
arg = lambda k, d: type(d)(sys.argv[sys.argv.index(k) + 1]) if k in sys.argv else d
TOPP, WORKERS, DEADLINE, LIMIT = arg("--top-per-path", 15), arg("--workers", 8), arg("--deadline-min", 330.0), arg("--limit", 0)
PUSH, SCORE_ONLY = "--no-push" not in sys.argv, "--score-only" in sys.argv
TOKEN = os.environ.get("GH_TOKEN", "")
UA = {"User-Agent": "research-collector/0.1"}
BLOB_MAX = 1_000_000
T0 = time.time()
(OUT / "digests").mkdir(parents=True, exist_ok=True)
ROWS, LOCK = OUT / "rows.jsonl", threading.Lock()
now = lambda: datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%S+0000")

def log(*a): print(f"[{int(time.time() - T0)}s]", *a, flush=True)

_gap = defaultdict(float); _glock = threading.Lock()
def http(url, data=None, headers=None, min_gap=0.0):
    host = urllib.parse.urlparse(url).netloc
    for i in range(3):
        if min_gap:
            with _glock:
                w = _gap[host] - time.time()
                if w > 0: time.sleep(w)
                _gap[host] = time.time() + min_gap
        try:
            with urllib.request.urlopen(urllib.request.Request(url, data=data, headers=dict(UA, **(headers or {}))), timeout=60) as r:
                return json.loads(r.read())
        except urllib.error.HTTPError as e:
            if e.code == 404: return None
            time.sleep(3 * (i + 1))
        except Exception:
            time.sleep(3 * (i + 1))
    return None

def git_ckpt(msg):
    if not PUSH: return
    run = lambda *c: subprocess.run(["git", "-C", str(OUT), *c], capture_output=True, timeout=300).returncode
    run("add", "."); run("commit", "-q", "-m", msg)
    for _ in range(3):
        if run("pull", "-q", "--rebase") == 0 and run("push", "-q") == 0: return
        time.sleep(10)
    log("checkpoint push failed")

# ---------- inputs ----------
rd = lambda f: list(csv.DictReader(open(f, encoding="utf-8"), delimiter="\t"))
papers = {r["openalex"]: r for r in rd(RES / "papers.tsv")}
access = {r["openalex"]: r for r in rd(RES / "access.tsv")}
link_papers, sections, zen = defaultdict(set), defaultdict(set), defaultdict(Counter)
for r in rd(RES / "links.tsv"):
    if r["kind"].startswith("zenodo"): zen[r["openalex"]][r["kind"]] += 1
    if r["kind"] == "repo" or r["target"].startswith("github.com"):
        k = r["target"].split("github.com/")[-1].strip("/").lower()
        link_papers[k].add(r["openalex"]); sections[(r["openalex"], k)].add(r["section"])
repos = {}
for r in rd(RES / "repos.tsv"):
    if r["status"] != "ok": continue
    k = (r["full_name"] or r["repo"].split("github.com/")[-1]).lower()
    ps = [p for p in link_papers.get(k, ()) if p in papers]
    if not ps: continue
    ca = [p for p in ps if "code_availability" in sections[(p, k)]]
    anchor = max(ca or ps, key=lambda p: float(papers[p].get("cited") or 0))
    role = ("K2" if len(ps) >= 3 else "K1") if ca else ("K4" if len(ps) >= 3 else "K3")
    repos[k] = dict(r, key=k, n_papers=len(ps), role=role, anchor=anchor)
keys = sorted(repos)[:LIMIT] if LIMIT else sorted(repos)

def cached(name, build):
    f = OUT / name
    if f.exists(): return json.loads(f.read_text())
    v = build(); f.write_text(json.dumps(v, ensure_ascii=False)); return v

def build_abstracts():
    ab, ids = {}, sorted({repos[k]["anchor"] for k in keys})
    for i in range(0, len(ids), 50):
        d = http("https://api.openalex.org/works?per_page=50&select=id,abstract_inverted_index&filter=openalex:" + "|".join(ids[i:i + 50])) or {}
        for w in d.get("results", []):
            inv = w.get("abstract_inverted_index") or {}
            ab[w["id"].rsplit("/", 1)[-1]] = " ".join(t for _, t in sorted((p, t) for t, ps in inv.items() for p in ps))
        time.sleep(0.2)
    for o in ids:
        if not ab.get(o) and papers[o].get("doi"):
            d = http("https://www.ebi.ac.uk/europepmc/webservices/rest/search?resultType=core&format=json&query="
                     + urllib.parse.quote(f'DOI:"{papers[o]["doi"]}"'), min_gap=0.15) or {}
            hit = ((d.get("resultList") or {}).get("result") or [{}])[0]
            ab[o] = re.sub(r"<[^>]+>", "", hit.get("abstractText") or "")
    return ab

Q = ('{a}: repository(owner: "{o}", name: "{n}") {{ nameWithOwner stargazerCount forkCount pushedAt isArchived description homepageUrl '
     'licenseInfo {{ spdxId }} primaryLanguage {{ name }} releases {{ totalCount }} }}')
def build_meta():
    meta = {}
    for i in range(0, len(keys), 40):
        ch = keys[i:i + 40]
        body = "query {" + " ".join(Q.format(a=f"r{j}", o=r.split("/")[0], n=r.split("/")[1]) for j, r in enumerate(ch)) + "}"
        d = http("https://api.github.com/graphql", data=json.dumps({"query": body}).encode(),
                 headers={"Authorization": f"bearer {TOKEN}", "Content-Type": "application/json"}) or {}
        for j, r in enumerate(ch): meta[r] = ((d.get("data") or {}).get(f"r{j}")) or {}
        time.sleep(0.5)
    return meta

# ---------- per-repo signals ----------
CODE = {".py", ".r", ".rmd", ".ipynb", ".jl", ".m", ".sh", ".nf", ".smk", ".cpp", ".c", ".rs", ".go", ".java", ".scala", ".wdl", ".cwl"}
SRC = {".py", ".r", ".jl", ".cpp", ".c", ".rs", ".go", ".java", ".scala"}
FIG = re.compile(r"(^|[_/-])(fig|figure|supp|extended|ed_?fig|panel|plot)[\w-]*", re.I)
ABS = re.compile(r"""["'](/home/|/Users/|/data/|/scratch/|/n/|/mnt/|/gpfs/|/storage/|/project/|/lustre/|[A-Za-z]:\\\\)""")
CLI = re.compile(r"argparse|import click|import typer|docopt|optparse|commandArgs\(|getopt|@click\.command|fire\.Fire")
YOURDATA = re.compile(r"your (own )?data|custom data|new data(set)?s?|apply (it|\w+) to|input files?|--input|\bon your\b|to your\b", re.I)
MODEL = re.compile(r"nn\.Module|tf\.keras|keras\.Model|flax\.linen|haiku\.|torch\.nn|lightning\.LightningModule|xgboost|sklearn\.base")
WEIGHTS = {".pt", ".pth", ".ckpt", ".h5", ".onnx", ".safetensors", ".pkl", ".joblib", ".rds", ".bin"}
DATA = {".csv", ".tsv", ".parquet", ".h5ad", ".rda", ".rdata", ".xlsx", ".vcf", ".bed", ".gz", ".npz", ".npy", ".mtx", ".loom", ".zarr"}
EXDIR = re.compile(r"(^|/)(examples?|demo|tutorials?|test_?data|toy|sample_?data|example_?data)/", re.I)
WFLOW = re.compile(r"(^|/)(Snakefile|main\.nf|nextflow\.config)$|\.(smk|wdl|cwl)$")
STEP = re.compile(r"(^|/)(\d{1,2}[a-z]?[_.-]|step_?\d)[^/]*\.(py|r|rmd|sh|ipynb|m|jl)$", re.I)
LINKS = re.compile(r"https?://(?:huggingface\.co|zenodo\.org|figshare\.com|doi\.org/10\.5281|doi\.org/10\.6084|drive\.google\.com|www\.dropbox\.com)[^\s)\]>\"']+")
BIGGPU = re.compile(r"\b(A100|H100|H200|TPU|multi-?node|multi-?GPU|\d{2,} GPUs|[4-9] GPUs|8x ?A)\b|\b\d+(\.\d+)?\s?TB\b", re.I)
GPU = re.compile(r"\b(GPU|CUDA|A100|V100|H100|RTX)\b")
CTRL = re.compile(r"dbGaP|\bEGA\b|UK ?Biobank|controlled[- ]access|data access committee|upon (reasonable )?request|data use agreement", re.I)
PERMISSIVE = re.compile(r"^(MIT|BSD|Apache|ISC|Unlicense|CC0|0BSD|Zlib|Artistic|BSL|MPL|EPL|CC-BY)", re.I)

def contribution(title, ab, repo, readme):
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

def downloads(pkg, registry):
    if not pkg: return 0
    if registry == "CRAN":
        d = http(f"https://cranlogs.r-pkg.org/downloads/total/last-month/{pkg}") or []
        return (d[0] or {}).get("downloads") or 0 if d else 0
    if registry == "Bioc":
        try:
            with urllib.request.urlopen(urllib.request.Request(f"https://bioconductor.org/packages/stats/bioc/{pkg}/{pkg}_stats.tab", headers=UA), timeout=60) as r:
                rows = [l.split("\t") for l in r.read().decode().splitlines()[1:]]
            mon = {m: i for i, m in enumerate("Jan Feb Mar Apr May Jun Jul Aug Sep Oct Nov Dec".split())}
            vals = sorted((int(x[0]), mon[x[1]], int(x[2])) for x in rows if len(x) >= 4 and x[1] in mon and x[2].isdigit() and int(x[2]) > 0)
            return vals[-1][2] if vals else 0
        except Exception: return 0
    if registry == "PyPI":
        d = http(f"https://pypistats.org/api/packages/{pkg.lower()}/recent", min_gap=2.0) or {}
        return ((d.get("data") or {}).get("last_month") or 0)
    return 0

def read_blobs(d, paths):
    if not paths: return {}
    r = subprocess.run(["git", "-C", d, "cat-file", "--batch"], input="".join(f"HEAD:{p}\n" for p in paths).encode(),
                       capture_output=True, timeout=120, env=GENV)
    out, i, b = {}, 0, r.stdout
    for p in paths:
        j = b.find(b"\n", i)
        if j < 0: break
        head = b[i:j].split()
        if len(head) == 3 and head[1] == b"blob":
            n = int(head[2]); out[p] = b[j + 1:j + 1 + n].decode("utf-8", "ignore"); i = j + 1 + n + 1
        else: i = j + 1
    return out

GENV = dict(os.environ, GIT_TERMINAL_PROMPT="0", GIT_LFS_SKIP_SMUDGE="1", GIT_NO_LAZY_FETCH="1")

def analyse(k, meta, abst):
    R, m = repos[k], meta.get(k) or {}
    pap, acc = papers[R["anchor"]], access.get(R["anchor"], {})
    ab = abst.get(R["anchor"], "")
    tmp = tempfile.mkdtemp(dir=os.environ.get("RUNNER_TEMP")); d = os.path.join(tmp, "c")
    files = {}
    try:
        ok = subprocess.run(["git", "clone", "-q", "--no-checkout", "--depth", "1", f"--filter=blob:limit={BLOB_MAX}",
                             f"https://github.com/{k}.git", d], capture_output=True, timeout=180, env=GENV).returncode == 0
        if ok:
            lt = subprocess.run(["git", "-C", d, "ls-tree", "-r", "-l", "-z", "HEAD"], capture_output=True, timeout=60, env=GENV).stdout
            for ent in lt.split(b"\0"):
                if b"\t" not in ent: continue
                info, path = ent.split(b"\t", 1); f = info.split()
                if len(f) == 4 and f[1] == b"blob": files[path.decode("utf-8", "ignore")] = int(f[3]) if f[3].isdigit() else 0
    except subprocess.TimeoutExpired:
        ok = False
    rel = list(files)
    suf = lambda p: os.path.splitext(p)[1].lower()
    base = lambda p: p.rsplit("/", 1)[-1]
    code = [p for p in rel if suf(p) in CODE or base(p) in ("Snakefile", "main.nf")]
    figc = [p for p in code if FIG.search(p)]
    readme_p = next((p for p in rel if "/" not in p and p.lower().startswith("readme")), None)
    manifest = [p for p in ("pyproject.toml", "setup.py", "setup.cfg", "DESCRIPTION", "Project.toml") if p in files]
    want = [p for p in ([readme_p] if readme_p else []) + manifest + ["NAMESPACE"] if p in files and files[p] <= BLOB_MAX]
    src = sorted((p for p in code if files[p] <= BLOB_MAX), key=lambda p: -files[p])[:300]
    txt = read_blobs(d, want + src) if ok else {}
    shutil.rmtree(tmp, ignore_errors=True)
    readme = txt.get(readme_p, "") if readme_p else ""
    alltext = "\n".join(txt[p] for p in src if p in txt)
    mtext = {p: txt.get(p, "") for p in manifest}
    pkg, registry = "", ""
    for x, rx in (("pyproject.toml", r'^\s*name\s*=\s*["\']([^"\']+)'), ("setup.py", r'name\s*=\s*["\']([^"\']+)'),
                  ("setup.cfg", r"^\s*name\s*=\s*(\S+)"), ("DESCRIPTION", r"^Package:\s*(\S+)"), ("Project.toml", r'^name\s*=\s*"([^"]+)"')):
        if not pkg and x in mtext:
            mm = re.search(rx, mtext[x], re.M); pkg = mm.group(1) if mm else ""
    if "DESCRIPTION" in mtext:
        registry = "Bioc" if re.search(r"^biocViews:", mtext["DESCRIPTION"], re.M) or "BiocManager::install" in readme else "CRAN"
        lang = "R"
    elif "Project.toml" in mtext: lang = "Julia"
    else:
        lang = "Python" if manifest or any(suf(p) in (".py", ".ipynb") for p in code) else ("R" if any(suf(p) in (".r", ".rmd") for p in code) else "")
        if pkg and lang == "Python":  # PyPI 등록 확인: 같은 이름의 남의 패키지를 막으려고 프로젝트 정보에 이 저장소 주소가 있어야 한다
            j = http(f"https://pypi.org/pypi/{pkg}/json")
            if j and k in json.dumps(j.get("info") or {}).lower(): registry = "PyPI"
    dl = downloads(pkg, registry) if pkg and registry else 0
    wflow = [p for p in rel if WFLOW.search(p)]
    entry = bool(re.search(r"console_scripts|\[project\.scripts\]|entry_points", " ".join(v for x, v in mtext.items() if x != "DESCRIPTION"))) \
        or bool(CLI.search(alltext)) or "NAMESPACE" in files or bool(wflow)
    docs = any(re.match(r"(docs?|vignettes|tutorials?|examples?)/", p) for p in rel) or bool(m.get("homepageUrl"))
    tests = any(re.search(r"(^|/)(tests?|testthat)/", p) for p in rel)
    nabs = len(ABS.findall(alltext))
    yourdata = bool(YOURDATA.search(readme))
    exdata = any(EXDIR.search(p) and suf(p) in DATA | {".txt", ".json"} for p in rel) or bool(re.search(r"example data|toy data|demo data|test data", readme, re.I))
    container = any(base(p) in ("Dockerfile", "Singularity") or suf(p) == ".def" for p in rel) or "docker pull" in readme
    pkgstruct = any(base(p) == "__init__.py" for p in rel) or any(p.startswith("R/") and suf(p) == ".r" for p in rel) or any(p.startswith("src/") and suf(p) in SRC for p in rel)
    modeldef = bool(MODEL.search(alltext))
    weights = [p for p in rel if suf(p) in WEIGHTS and files[p] > 100_000][:5]
    links = sorted(set(LINKS.findall(readme)))[:6]
    pretrained = bool(re.search(r"pre-?trained|checkpoint|model weights", readme, re.I))
    datafiles = [p for p in rel if suf(p) in DATA and not EXDIR.search(p)][:5]
    steps = [p for p in rel if STEP.search(p)]
    core = [p for p in sorted(code, key=lambda p: -files[p]) if suf(p) in SRC and p not in figc
            and not re.search(r"(^|/)(tests?|docs?|examples?)/", p)][:5]
    core_kb = sum(files[p] for p in core) // 1000
    title = pap.get("title", "")
    contrib = contribution(title, ab, k, readme)
    zk = zen.get(R["anchor"], Counter())
    data_class = acc.get("data_class", "unknown")
    ctrl = data_class in ("controlled", "request") or bool(CTRL.search(readme))
    gpu_n = len(GPU.findall(readme))
    feasible = "N" if (R.get("heavy") or BIGGPU.search(readme)) else ("조건부" if gpu_n >= 3 else "Y")
    # paths
    u1 = 0
    if (manifest or wflow) and entry and (docs or yourdata or exdata):
        u1 = 2 if (registry or tests or R["role"] == "K4") else 1
    u2 = 2 if (weights or any("huggingface" in l for l in links) or (pretrained and links)) else \
        (1 if (links or datafiles or zk["zenodo_dataset"] or zk["zenodo_model"] or contrib in ("자원", "벤치마크")) else 0)
    u3 = (2 if (modeldef and (weights or pretrained)) else 1) if (core_kb >= 10 and (modeldef or pkgstruct)) else 0
    u4 = 0 if ctrl else ((2 if wflow and data_class == "public" else 1) if (wflow or len(steps) >= 3) else 0)
    if len(figc) >= 0.5 * max(len(code), 1) and not u1: u3 = min(u3, 1)
    gen = 2 * bool(manifest) + 2 * entry + docs + yourdata + tests + (nabs == 0) + (len(figc) < 0.2 * max(len(code), 1)) + (exdata or container)
    lic = (m.get("licenseInfo") or {}).get("spdxId") or R.get("license") or ""
    salvage = "; ".join(filter(None, [
        "모델·자료 링크: " + ", ".join(links) if links else "", "가중치: " + ", ".join(weights) if weights else "",
        "자료 파일: " + ", ".join(datafiles) if datafiles else "",
        "핵심 모듈: " + ", ".join(f"{p} ({files[p] // 1000}kB)" for p in core) if core else "",
        "워크플로: " + ", ".join(wflow[:3]) if wflow else "",
        f"논문 Zenodo: 자료 {zk['zenodo_dataset']} · 모델 {zk['zenodo_model']}" if zk["zenodo_dataset"] or zk["zenodo_model"] else ""]))
    row = dict(repo=m.get("nameWithOwner") or k, key=k, cloned="Y" if ok else "N", role=R["role"], n_papers=R["n_papers"],
               U1=u1, U2=u2, U3=u3, U4=u4, contribution=contrib, generality=gen, lang=lang, pkg=pkg, registry=registry,
               downloads_month=dl, stars=m.get("stargazerCount") or int(R.get("stars") or 0), forks=m.get("forkCount") or 0,
               cite_pct=round(float(pap.get("pct") or 0), 3), feasible=feasible, gpu_mentions=gpu_n, data_class=data_class,
               controlled="Y" if ctrl else "", license=lic, archived="Y" if (m.get("isArchived") or R.get("archived") == "True") else "",
               pushed=(m.get("pushedAt") or R.get("pushed") or "")[:10], releases=(m.get("releases") or {}).get("totalCount", 0),
               n_files=len(rel), n_code=len(code), n_fig_scripts=len(figc), n_steps=len(steps), abs_paths=nabs,
               manifest=";".join(manifest), entry="Y" if entry else "", docs="Y" if docs else "", tests="Y" if tests else "",
               your_data_text="Y" if yourdata else "", example_data="Y" if exdata else "", container="Y" if container else "",
               model_def="Y" if modeldef else "", journal=pap.get("journal", ""), date=pap.get("date", ""),
               domain=pap.get("domain", ""), topic=pap.get("topic", ""), title=title, doi=pap.get("doi", ""), salvage=salvage)
    clean = re.sub(r"\s+", " ", re.sub(r"<[^>]+>|!\[[^]]*\]\([^)]*\)|\[!\[.*?\]\(.*?\)\]\(.*?\)", "", readme))
    dg = (f"{'논문' if R['role'] == 'K1' else '연결 논문(최다 피인용)'}: {title} ({pap.get('journal','')} {pap.get('date','')[:7]}, doi {pap.get('doi','')}, 피인용 백분위 {row['cite_pct']})\n"
          f"초록: {ab[:600]}\nREADME: {clean[:900]}\n부품 후보: {salvage or '-'}\n")
    return row, dg

# ---------- scoring & reports ----------
def score(r):
    paths = min(1, (r["U1"] + r["U2"] + r["U3"] + r["U4"]) / 3)
    dl = r["downloads_month"]
    pts = 2 * (dl >= 1000) + (dl >= 100) + (r["forks"] >= 20) + (r["stars"] >= 100) + (r["stars"] >= 1000) \
        + min(r["n_papers"] - 1, 2) + (r["cite_pct"] >= 0.9)
    ext = min(pts, 8) / 8
    feas = {"Y": 1, "조건부": 0.5, "N": 0}[r["feasible"]]
    lic = r["license"]
    licv = 1 if PERMISSIVE.match(lic) else (0.8 if re.match(r"(A|L)?GPL", lic) else (0.5 if lic == "NOASSERTION" else 0.2))
    r["external"] = round(ext, 2)
    r["utility"] = round(0.35 * paths + 0.25 * r["generality"] / 10 + 0.20 * ext + 0.10 * feas + 0.10 * licv, 3)
    r["paths"] = "".join(f"U{i}" + ("²" if r[f"U{i}"] == 2 else "") + " " for i in range(1, 5) if r[f"U{i}"]).strip() or "U5"
    return r

def report(rows):
    rows = [score(r) for r in rows]
    rows.sort(key=lambda r: (-r["utility"], -r["generality"]))
    cols = ["utility", "paths", "external", "repo"] + [c for c in rows[0] if c not in ("utility", "paths", "external", "repo")]
    with open(OUT / "utility.tsv", "w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, cols, delimiter="\t"); w.writeheader(); w.writerows(rows)
    pick, seen = [], set()
    for i in (1, 2, 3, 4):
        for r in [r for r in rows if r[f"U{i}"]][:TOPP]:
            if r["repo"] not in seen: seen.add(r["repo"]); pick.append(r)
    for r in rows[:20]:
        if r["repo"] not in seen: seen.add(r["repo"]); pick.append(r)
    pick.sort(key=lambda r: -r["utility"])
    dig = ["# 판독용 디지스트 — 경로별 상위 %d + 전체 상위 20 (효용 점수 순, %d개)" % (TOPP, len(pick)), ""]
    for r in pick:
        f = OUT / "digests" / (r["key"].replace("/", "__") + ".md")
        dig += [f"## {r['repo']} — 효용 {r['utility']} · {r['paths']}",
                f"역할 {r['role']}(연결 논문 {r['n_papers']}) · 기여 {r['contribution']} · 범용성 {r['generality']}/10 · 외부 {r['external']} "
                f"(월 다운로드 {r['downloads_month']} {r['registry']}, 별 {r['stars']}, 포크 {r['forks']}) · 실행 {r['feasible']} · 라이선스 {r['license'] or '없음'} · 최근 푸시 {r['pushed']}",
                f"신호: 코드 {r['n_code']} · 그림 {r['n_fig_scripts']} · 단계 {r['n_steps']} · 절대경로 {r['abs_paths']} · 진입점 {r['entry'] or '-'} · 문서 {r['docs'] or '-'} · "
                f"테스트 {r['tests'] or '-'} · 내 자료 {r['your_data_text'] or '-'} · 예제 {r['example_data'] or '-'} · 모델 정의 {r['model_def'] or '-'} · 자료 {r['data_class']}{' 통제' if r['controlled'] else ''}",
                f.read_text(encoding="utf-8") if f.exists() else "", ""]
    (OUT / "top_digests.md").write_text("\n".join(dig), encoding="utf-8")
    n = len(rows); ct = Counter(r["role"] for r in rows)
    pc = {i: sum(1 for r in rows if r[f"U{i}"]) for i in (1, 2, 3, 4)}; u5 = sum(1 for r in rows if r["paths"] == "U5")
    lic = Counter("허용형" if PERMISSIVE.match(r["license"]) else ("카피레프트" if re.match(r"(A|L)?GPL", r["license"]) else
                  ("자체 문구" if r["license"] == "NOASSERTION" else "없음")) for r in rows)
    roles = ["K1", "K2", "K3", "K4"]
    cross = ["| 경로 | " + " | ".join(roles) + " | 계 |", "|---|" + "---|" * 5]
    for lab, f in [(f"U{i}", (lambda i: lambda r: r[f"U{i}"] > 0)(i)) for i in (1, 2, 3, 4)] + [("U5 재현 전용", lambda r: r["paths"] == "U5")]:
        cross.append(f"| {lab} | " + " | ".join(str(sum(1 for r in rows if r["role"] == k and f(r))) for k in roles) + f" | {sum(1 for r in rows if f(r))} |")
    tbl = lambda rs: ["| 효용 | 경로 | 범용성 | 외부 | 실행 | 라이선스 | 역할 | 저장소 | 논문 |", "|---|---|---|---|---|---|---|---|---|"] + \
        [f"| {r['utility']} | {r['paths']} | {r['generality']} | {r['external']} | {r['feasible']} | {r['license'] or '없음'} | {r['role']} | {r['repo']} | {r['journal']} {r['date'][:4]} {r['title'][:55]} |" for r in rs]
    md = ["# 코드 효용 분류 — utility", "",
          f"- 저장소 {n} (복제 성공 {sum(r['cloned'] == 'Y' for r in rows)}) · 역할 " + " · ".join(f"{k} {ct[k]}" for k in roles),
          f"- 경로: U1 도구 적용 {pc[1]} · U2 자원 재사용 {pc[2]} · U3 부품 이식 {pc[3]} · U4 분석 연장 {pc[4]} · U5 재현 전용 {u5} (복수 해당)",
          "- 실행 가능: " + " · ".join(f"{k} {v}" for k, v in Counter(r["feasible"] for r in rows).most_common()) +
          " · 라이선스: " + " · ".join(f"{k} {v}" for k, v in lic.most_common()),
          "- 판정은 결정적 신호(규칙: `work/scripts/utility_axes.py` 머리말). 분야 관련성은 점수에 없음. Claude 판독 대상: `top_digests.md`", "",
          "## 역할 × 경로", "", *cross, "", "## 전체 상위 30", "", *tbl(rows[:30])]
    names = {1: "U1 도구 적용", 2: "U2 자원 재사용", 3: "U3 부품 이식", 4: "U4 분석 연장"}
    for i in (1, 2, 3, 4):
        md += ["", f"## {names[i]} 상위 10", "", *tbl([r for r in rows if r[f'U{i}']][:10])]
    (OUT / "summary.md").write_text("\n".join(md) + "\n", encoding="utf-8")

def progress(done, total, stage, unfinished=True):
    (OUT / "state.json").write_text(json.dumps({"unfinished": unfinished, "done": done, "total": total, "last_checkpoint": now()}))
    (OUT / "progress.md").write_text(f"# 진행 — utility\n\n- 단계: {stage} · {done}/{total}\n- 경과: {int(time.time() - T0)}초\n- 갱신: {now()}\n")

def load_rows():
    if not ROWS.exists(): return []
    return [json.loads(l) for l in ROWS.read_text(encoding="utf-8").splitlines() if l.strip()]

if __name__ == "__main__":
    if SCORE_ONLY:
        report(load_rows()); sys.exit(0)
    done = {r["key"] for r in load_rows()}
    todo = [k for k in keys if k not in done]
    log(f"repos {len(keys)} · done {len(done)} · todo {len(todo)}")
    progress(len(done), len(keys), "초록·메타")
    abst = cached("abstracts.json", build_abstracts); meta = cached("meta.json", build_meta)
    log(f"abstracts {sum(1 for v in abst.values() if v)} · meta {sum(1 for v in meta.values() if v)}")
    last, n, deadline = time.time(), len(done), T0 + DEADLINE * 60
    it, live = iter(todo), {}
    with ThreadPoolExecutor(WORKERS) as ex:
        def fill():
            while len(live) < WORKERS * 2 and time.time() < deadline:
                k = next(it, None)
                if k is None: return
                live[ex.submit(analyse, k, meta, abst)] = k
        fill()
        while live:
            fin, _ = wait(live, timeout=60, return_when=FIRST_COMPLETED)
            for fu in fin:
                k = live.pop(fu)
                try:
                    row, dg = fu.result()
                except Exception as e:
                    log("error", k, repr(e)[:200]); continue
                with LOCK:
                    with open(ROWS, "a", encoding="utf-8") as f: f.write(json.dumps(row, ensure_ascii=False) + "\n")
                    (OUT / "digests" / (k.replace("/", "__") + ".md")).write_text(dg, encoding="utf-8")
                n += 1
            if time.time() - last >= 300:
                with LOCK:
                    progress(n, len(keys), "복제·신호"); git_ckpt(f"ckpt(prior-research/utility): {n}/{len(keys)}")
                log(f"{n}/{len(keys)}"); last = time.time()
            fill()
    unfinished = n < len(keys)
    if not unfinished: report(load_rows())
    progress(n, len(keys), "완료" if not unfinished else "복제·신호", unfinished)
    git_ckpt(f"utility: {'final' if not unfinished else 'deadline'} {n}/{len(keys)}")
    log("unfinished" if unfinished else "done"); sys.exit(3 if unfinished else 0)
