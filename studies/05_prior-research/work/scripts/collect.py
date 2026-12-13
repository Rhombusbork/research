#!/usr/bin/env python3
"""선행연구 탐색 수집기 — 1단계(top). 계획서 §6~§8.

단계 (각 단계는 앞 단계 TSV만 읽고, 끊긴 곳부터 이어 간다)
  S1 OpenAlex: 1등급 학술지 × 기간 × article 전수 → papers.tsv
  S2 코드·자료 찾기: Crossref 참고문헌(GitHub/Zenodo/Code Ocean), Zenodo 레코드 → GitHub 원본,
     Europe PMC 전문(OA)의 Code/Data availability 절 → links.tsv, access.tsv
  S3 GitHub 저장소 점검: 생존·파일 수·환경 파일·실행 안내·자원 언급 → repos.tsv
  S5 재현 등급(R0~R3, 자동) + 정렬(재현 → 학술지 → 최근) → ranked.tsv
  S6 깔때기 요약 → summary.md
체크포인트: CHECKPOINT_SEC(기본 300초)마다 state.json·progress.md를 쓰고 결과 폴더만 커밋·푸시.

실행: python collect.py --job top [--no-push] [--deadline-min 340]
설정: ../fields/<job>.json
"""
import argparse
import base64
import csv
import json
import os
import re
import subprocess
import sys
import time
import urllib.error
import urllib.parse
import urllib.request
from collections import Counter
from pathlib import Path

HERE = Path(__file__).resolve().parent
WORK = HERE.parent
UA = "prior-research-collector/0.1 (research script)"
CKPT = int(os.environ.get("CHECKPOINT_SEC", "300"))

CODE_RE = re.compile(r"(?:https?://)?(?:www\.)?(github\.com|gitlab\.com|bitbucket\.org)/([A-Za-z0-9][\w.-]*)/([\w.-]+)", re.I)
ZEN_RE = re.compile(r"10\.5281/zenodo\.(\d+)", re.I)
CO_RE = re.compile(r"10\.24433/co\.[\w.]+", re.I)
NOT_OWNER = {"orgs", "topics", "features", "about", "sponsors", "marketplace", "settings", "login", "collections"}

# 자료 접근 분류 (Data availability 절). 먼저 맞는 쪽이 이긴다: 통제 > 요청 > 공개
DATA_CTRL = re.compile(r"dbGaP|\bEGA\b|EGAS\d|UK ?Biobank|controlled access|restricted access|data access committee|"
                       r"\bDUA\b|data use agreement|All of Us|FinnGen|\bJGA\b", re.I)
DATA_REQ = re.compile(r"upon (?:reasonable )?request|on (?:reasonable )?request|available from the corresponding author", re.I)
DATA_PUB = re.compile(r"\bGSE\d+|\bSRP\d+|\bPRJ[NEDA][A-Z]?\d+|\bE-MTAB-\d+|\bPXD\d+|zenodo|figshare|dryad|"
                      r"\bPDB\b|ArrayExpress|CELLxGENE|publicly available|Source data are provided|GEO\b|ENA\b|"
                      r"Synapse|\bEMPIAR\b|\bEMD-\d+|Mendeley Data|OSF\b", re.I)

ENV_FILES = re.compile(r"(^|/)(environment\.ya?ml|conda[-_.].*\.ya?ml|requirements[^/]*\.txt|Pipfile\.lock|poetry\.lock|"
                       r"uv\.lock|pixi\.(toml|lock)|renv\.lock|DESCRIPTION|Dockerfile|Singularity|.*\.def|"
                       r"Snakefile|nextflow\.config|main\.nf|setup\.py|pyproject\.toml|Project\.toml|Manifest\.toml)$", re.I)
INSTR_RE = re.compile(r"reproduc|figure|tutorial|quick ?start|usage|how to run|getting started|example|demo|notebook", re.I)
GPU_RE = re.compile(r"\bGPUs?\b|CUDA|A100|H100|V100|RTX|TPU", re.I)
HEAVY_RE = re.compile(r"\b\d{2,}\s*(?:x\s*)?(?:A100|H100|V100|GPUs)\b|\bTPU v\d|GPU[- ]days|GPU[- ]hours?|multi-?node|"
                      r"\bSLURM\b|DeepSpeed|FSDP|pre-?train(?:ing|ed) from scratch", re.I)


def log(*a):
    print(time.strftime("%H:%M:%S"), *a, file=sys.stderr, flush=True)


class Http:
    def __init__(self):
        self.gh_token = os.environ.get("GH_TOKEN") or os.environ.get("GITHUB_TOKEN") or self._gh_cli_token()
        self.last = {}

    @staticmethod
    def _gh_cli_token():
        try:
            return subprocess.run(["gh", "auth", "token"], capture_output=True, text=True, timeout=10).stdout.strip()
        except Exception:
            return ""

    def get(self, url, kind="json", min_gap=0.0, headers=None, tries=3):
        host = urllib.parse.urlparse(url).netloc
        wait = self.last.get(host, 0) + min_gap - time.time()
        if wait > 0:
            time.sleep(wait)
        h = {"User-Agent": UA}
        if host == "api.github.com" and self.gh_token:
            h["Authorization"] = f"Bearer {self.gh_token}"
        h.update(headers or {})
        for i in range(tries):
            self.last[host] = time.time()
            try:
                with urllib.request.urlopen(urllib.request.Request(url, headers=h), timeout=30) as r:
                    body = r.read()
                    return json.loads(body) if kind == "json" else body.decode("utf-8", "replace")
            except urllib.error.HTTPError as e:
                if e.code in (404, 410, 451):
                    return None
                if e.code in (403, 429) and host == "api.github.com":
                    reset = int(e.headers.get("X-RateLimit-Reset", "0") or 0)
                    if e.headers.get("X-RateLimit-Remaining") == "0" and reset:
                        raise RateLimited(reset)
                if e.code == 429:
                    time.sleep(int(e.headers.get("Retry-After", "10") or 10))
                    continue
                log("http", e.code, url[:100])
            except Exception as e:  # 네트워크
                log("err", type(e).__name__, url[:100])
            time.sleep(3 * (i + 1))
        raise Failed(url)


class RateLimited(Exception):
    def __init__(self, reset):
        self.reset = reset


class Failed(Exception):
    pass


class Table:
    """덧붙이기 전용 TSV. 키 열로 이미 있는 행을 안다.

    파일 핸들을 열어 두지 않는다: 체크포인트마다 열고-덧붙이고-닫는다. 2026-12-13 본 실행에서 열린 핸들이
    `git pull --rebase`가 새로 쓴 파일(새 inode)을 놓치고 지워진 옛 파일에 계속 써서, S2 8,039편 중
    262편만 남았다. 덧붙인 뒤 파일의 키 집합이 메모리와 같은지 확인하고, 다르면 멈춘다."""

    def __init__(self, path, cols, key):
        self.path, self.cols, self.key = path, cols, key
        self.keys, self.buf = set(), []
        if path.exists():
            self.keys = self._file_keys()
        else:
            with path.open("w", newline="") as f:
                csv.DictWriter(f, cols, delimiter="\t").writeheader()

    def _file_keys(self):
        with self.path.open() as f:
            return {r[self.key] for r in csv.DictReader(f, delimiter="\t")}

    def add(self, row):
        row = {k: ("" if v is None else str(v).replace("\t", " ").replace("\n", " ")) for k, v in row.items()}
        self.buf.append(row)
        self.keys.add(row[self.key])

    def flush(self):
        if self.buf:
            with self.path.open("a", newline="") as f:
                csv.DictWriter(f, self.cols, delimiter="\t", extrasaction="ignore").writerows(self.buf)
            self.buf = []
        on_disk = self._file_keys()
        if on_disk != self.keys:
            raise RuntimeError(f"{self.path.name}: 파일 키 {len(on_disk)} != 메모리 키 {len(self.keys)} — 쓴 행이 파일에 없다")

    def close(self):
        self.flush()


def read(path):
    if not path.exists():
        return []
    with path.open() as f:
        return list(csv.DictReader(f, delimiter="\t"))


class Run:
    def __init__(self, job, push, deadline_min):
        self.cfg = json.loads((WORK / "fields" / f"{job}.json").read_text())
        self.job = job
        self.out = WORK / "results" / self.cfg["results_dir"]
        self.out.mkdir(parents=True, exist_ok=True)
        self.push = push
        self.t0 = time.time()
        self.deadline = self.t0 + deadline_min * 60
        self.last_ckpt = time.time()
        sp = self.out / "state.json"
        self.state = json.loads(sp.read_text()) if sp.exists() else {"stages_done": [], "cursor": {}, "errors": 0}
        self.state["unfinished"] = True
        self.http = Http()
        self.tables = []
        self.now_stage = ""
        self.progress = ""

    # ---- 체크포인트 ----
    def table(self, name, cols, key):
        t = Table(self.out / name, cols, key)
        self.tables.append(t)
        return t

    def tick(self, progress):
        self.progress = progress
        if time.time() - self.last_ckpt >= CKPT:
            self.checkpoint()

    def time_up(self):
        return time.time() > self.deadline

    def checkpoint(self, final=False):
        for t in self.tables:
            t.flush()
        self.state["last_checkpoint"] = time.strftime("%Y-%m-%dT%H:%M:%S%z")
        (self.out / "state.json").write_text(json.dumps(self.state, ensure_ascii=False, indent=1))
        el = int(time.time() - self.t0)
        (self.out / "progress.md").write_text(
            f"# 진행 — {self.job}\n\n- 단계: {self.now_stage} · {self.progress}\n- 이번 실행 경과: {el // 60}분\n"
            f"- 끝난 단계: {', '.join(self.state['stages_done']) or '없음'}\n- 마지막 체크포인트: {self.state['last_checkpoint']}\n"
            f"- 오류 누계: {self.state['errors']}\n- 미완료: {self.state['unfinished']}\n")
        self.last_ckpt = time.time()
        if self.push:
            git_push(self.out, f"ckpt(prior-research/{self.job}): {self.now_stage} {self.progress}" + (" [final]" if final else ""))
        log("checkpoint", self.now_stage, self.progress)


def git_push(path, msg):
    rel = os.path.relpath(path, Path.cwd())
    queue = os.path.relpath(WORK / "queue", Path.cwd())
    subprocess.run(["git", "add", "-A", "--", rel, queue], check=False)
    if subprocess.run(["git", "diff", "--cached", "--quiet", "--", rel, queue]).returncode == 0:
        return
    subprocess.run(["git", "commit", "-q", "-m", msg, "--", rel, queue], check=False)
    br = subprocess.run(["git", "rev-parse", "--abbrev-ref", "HEAD"], capture_output=True, text=True).stdout.strip()
    for i in range(3):
        if (subprocess.run(["git", "pull", "-q", "--rebase", "origin", br]).returncode == 0
                and subprocess.run(["git", "push", "-q", "origin", f"HEAD:{br}"]).returncode == 0):
            return
        time.sleep(5 * (i + 1))
    log("push failed")


# ---------------- S1 ----------------
def s1(run):
    cfg = run.cfg
    if "sources" not in run.state:
        src = {}
        for issn in cfg["issns"]:
            d = run.http.get(f"https://api.openalex.org/sources/issn:{issn}", min_gap=0.2)
            if d:
                src[issn] = [d["id"].rsplit("/", 1)[-1], d["display_name"]]
            log("source", issn, src.get(issn))
        run.state["sources"] = src
    # OpenAlex는 키 없이 cursor 넘기기를 401로 막고, page=N은 쿼리당 앞 10,000건까지만 준다(2026-12-13 응답 문구).
    # 그래서 (학술지 × 연도) 조각으로 나누고 조각마다 page로 받는다. 10,000건을 넘는 조각은 반으로 쪼갠다.
    sel = ("id,doi,ids,title,publication_date,primary_location,cited_by_count,citation_normalized_percentile,"
           "referenced_works_count,primary_topic")
    t = run.table("papers.tsv", ["openalex", "doi", "pmcid", "date", "journal", "title", "cited", "pct", "refs",
                                 "topic", "domain"], "openalex")
    if "chunks" not in run.state:
        y0, y1 = int(cfg["from"][:4]), int(cfg["to"][:4])
        ch = []
        for sid, _ in run.state["sources"].values():
            for y in range(y0, y1 + 1):
                ch.append([sid, max(cfg["from"], f"{y}-01-01"), min(cfg["to"], f"{y}-12-31"), 1])
        run.state["chunks"] = ch
    dom = ",primary_topic.domain.id:" + "|".join(str(x) for x in cfg["domains"]) if cfg.get("domains") else ""
    total = 0
    while run.state["chunks"]:
        sid, f, to, page = run.state["chunks"][0]
        flt = f"primary_location.source.id:{sid},from_publication_date:{f},to_publication_date:{to},type:article{dom}"
        q = urllib.parse.urlencode({"filter": flt, "per-page": 200, "page": page, "select": sel})
        d = run.http.get(f"https://api.openalex.org/works?{q}", min_gap=0.2)
        cnt = d["meta"]["count"]
        if cnt > 10000 and page == 1:
            from datetime import date
            a_, b_ = date.fromisoformat(f), date.fromisoformat(to)
            mid = a_ + (b_ - a_) / 2
            run.state["chunks"][0:1] = [[sid, f, mid.isoformat(), 1], [sid, date.fromordinal(mid.toordinal() + 1).isoformat(), to, 1]]
            continue
        for w in d["results"]:
            oid = w["id"].rsplit("/", 1)[-1]
            if oid in t.keys:
                continue
            pt = w.get("primary_topic") or {}
            pct = (w.get("citation_normalized_percentile") or {}).get("value")
            t.add({"openalex": oid, "doi": (w.get("doi") or "").replace("https://doi.org/", "").lower(),
                   "pmcid": ((w.get("ids") or {}).get("pmcid") or "").rsplit("/", 1)[-1],
                   "date": w.get("publication_date"),
                   "journal": ((w.get("primary_location") or {}).get("source") or {}).get("display_name"),
                   "title": w.get("title"), "cited": w.get("cited_by_count"), "pct": pct,
                   "refs": w.get("referenced_works_count"),
                   "topic": pt.get("display_name"), "domain": (pt.get("domain") or {}).get("display_name")})
        if page * 200 >= cnt:
            run.state["chunks"].pop(0)
            run.state.setdefault("s1_counts", {})[f"{sid} {f}~{to}"] = cnt
        else:
            run.state["chunks"][0][3] = page + 1
        run.state["s1_total"] = sum(run.state.get("s1_counts", {}).values())
        run.tick(f"{len(t.keys)} rows, chunks left {len(run.state['chunks'])}")
        if run.time_up():
            return False
    return True


# ---------------- S2 ----------------
def norm_repo(host, owner, repo):
    repo = re.sub(r"(\.git|[.,;:)\]>'\"]+)$", "", repo)
    if owner.lower() in NOT_OWNER or not repo:
        return None
    return f"{host.lower()}/{owner}/{repo}".lower()


def code_links(text):
    out = set()
    for h, o, r in CODE_RE.findall(text or ""):
        n = norm_repo(h, o, r)
        if n:
            out.add(n)
    return out


def section_text(xml, pat):
    """JATS: 제목이 pat에 맞는 sec, 또는 notes/fn 안의 문단 텍스트."""
    out = []
    for m in re.finditer(r"<(sec|notes|fn-group|fn)\b[^>]*>(.*?)</\1>", xml, re.S):
        body = m.group(2)
        title = re.search(r"<title>(.*?)</title>", body, re.S)
        if title and re.search(pat, re.sub("<[^>]+>", "", title.group(1)), re.I):
            out.append(body)
    if not out:
        for m in re.finditer(r"<sec[^>]*sec-type=\"([^\"]+)\"[^>]*>(.*?)</sec>", xml, re.S):
            if re.search(pat, m.group(1), re.I):
                out.append(m.group(2))
    return " ".join(out)


def strip(x):
    return re.sub(r"\s+", " ", re.sub("<[^>]+>", " ", x or "")).strip()


def classify_data(text):
    if not text:
        return "unknown"
    if DATA_CTRL.search(text):
        return "controlled"
    if DATA_PUB.search(text):
        return "public"
    if DATA_REQ.search(text):
        return "request"
    return "other"


def s2(run):
    papers = [p for p in read(run.out / "papers.tsv") if int(p["refs"] or 0) >= run.cfg["min_refs"] and p["doi"]]
    links = run.table("links.tsv", ["openalex", "via", "kind", "target", "section"], "openalex")  # 처리 완료는 access.tsv로 판정
    acc = run.table("access.tsv", ["openalex", "crossref_refs", "epmc", "code_avail", "data_class", "data_avail"],
                    "openalex")
    zen_cache = run.state.setdefault("zenodo", {})
    n = len(papers)
    for i, p in enumerate(papers):
        if p["openalex"] in acc.keys:
            continue
        found = []
        # Crossref 참고문헌
        nref = ""
        try:
            d = run.http.get(f"https://api.crossref.org/works/{urllib.parse.quote(p['doi'])}", min_gap=0.1)
        except Failed:
            d = None
            run.state["errors"] += 1
        if d:
            refs = d["message"].get("reference", [])
            nref = len(refs)
            for r in refs:
                s = " ".join(str(r.get(k, "")) for k in ("DOI", "unstructured", "article-title", "volume-title"))
                for c in code_links(s):
                    found.append(("crossref", "repo", c, "references"))
                for z in ZEN_RE.findall(s):
                    found.append(("crossref", "zenodo", z, "references"))
                for c in CO_RE.findall(s):
                    found.append(("crossref", "codeocean", c.lower(), "references"))
        # Europe PMC 전문
        epmc, ca, dclass, da = "", "", "unknown", ""
        if p["pmcid"]:
            xml = None
            # NCBI PMC efetch(JATS) 먼저, 실패하면 Europe PMC. 2026-12-13 로컬에서 Europe PMC 전문 API가 60초 시간 초과
            for url, gap in ((f"https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id={p['pmcid']}", 0.4),
                             (f"https://www.ebi.ac.uk/europepmc/webservices/rest/{p['pmcid']}/fullTextXML", 0.3)):
                if "ebi.ac.uk" in url and run.state.get("epmc_dead", 0) >= 5:
                    continue
                try:
                    xml = run.http.get(url, kind="text", min_gap=gap, tries=2)
                except Failed:
                    if "ebi.ac.uk" in url:
                        run.state["epmc_dead"] = run.state.get("epmc_dead", 0) + 1
                    continue
                if xml and "<body" in xml:
                    break
                xml = None
            if xml is None:
                run.state["errors"] += 1
            epmc = "yes" if xml else "no"
            if xml:
                ca_x = section_text(xml, r"code availab|software availab|code and data availab")
                da_x = section_text(xml, r"data availab|data and code availab|code and data availab|accession")
                ca, da = strip(ca_x)[:400], strip(da_x)[:400]
                dclass = classify_data(strip(da_x))
                for c in code_links(ca_x):
                    found.append(("epmc", "repo", c, "code_availability"))
                for z in ZEN_RE.findall(ca_x):
                    found.append(("epmc", "zenodo", z, "code_availability"))
                body_links = code_links(xml) - code_links(ca_x)
                for c in body_links:
                    found.append(("epmc", "repo", c, "body"))
        # Zenodo → GitHub
        for via, kind, tgt, sec in list(found):
            if kind != "zenodo":
                continue
            if tgt not in zen_cache:
                try:
                    z = run.http.get(f"https://zenodo.org/api/records/{tgt}", min_gap=1.1)
                except Failed:
                    z = None
                    run.state["errors"] += 1
                m = (z or {}).get("metadata", {})
                gh = [x["identifier"] for x in m.get("related_identifiers", []) if "github.com" in x.get("identifier", "")]
                zen_cache[tgt] = [(m.get("resource_type") or {}).get("type", ""), sorted(code_links(" ".join(gh)))]
            rtype, ghs = zen_cache[tgt]
            for g in ghs:
                found.append(("zenodo", "repo", g, sec))
            found.append(("zenodo", "zenodo_" + (rtype or "unknown"), tgt, sec))
        seen = set()
        for via, kind, tgt, sec in found:
            if (kind, tgt, sec) in seen:
                continue
            seen.add((kind, tgt, sec))
            links.add({"openalex": p["openalex"], "via": via, "kind": kind, "target": tgt, "section": sec})
        acc.add({"openalex": p["openalex"], "crossref_refs": nref, "epmc": epmc, "code_avail": ca,
                 "data_class": dclass, "data_avail": da})
        run.tick(f"{len(acc.keys)}/{n}")
        if run.time_up():
            return False
    return True


# ---------------- S3 ----------------
def s3(run):
    repos = sorted({l["target"] for l in read(run.out / "links.tsv")
                    if l["kind"] == "repo" and l["target"].startswith("github.com/") and l["section"] != "body"})
    t = run.table("repos.tsv", ["repo", "status", "full_name", "archived", "stars", "pushed", "license", "nfiles",
                                "env_files", "notebooks", "readme_instr", "gpu", "heavy"], "repo")
    for i, r in enumerate(repos):
        if r in t.keys:
            continue
        _, o, n = r.split("/", 2)
        try:
            d = run.http.get(f"https://api.github.com/repos/{o}/{n}", min_gap=0.05)
            row = {"repo": r}
            if not d:
                row["status"] = "gone"
            else:
                tree = run.http.get(f"https://api.github.com/repos/{o}/{n}/git/trees/{d['default_branch']}?recursive=1",
                                    min_gap=0.05) or {}
                paths = [x["path"] for x in tree.get("tree", []) if x.get("type") == "blob"]
                rd = run.http.get(f"https://api.github.com/repos/{o}/{n}/readme", min_gap=0.05)
                readme = base64.b64decode(rd["content"]).decode("utf-8", "replace") if rd and rd.get("content") else ""
                row.update({"status": "ok", "full_name": d["full_name"].lower(), "archived": d["archived"],
                            "stars": d["stargazers_count"], "pushed": d["pushed_at"][:10],
                            "license": (d.get("license") or {}).get("spdx_id"), "nfiles": len(paths),
                            "env_files": ";".join(sorted({p.rsplit("/", 1)[-1] for p in paths if ENV_FILES.search(p)}))[:300],
                            "notebooks": sum(p.endswith(".ipynb") or p.endswith(".Rmd") for p in paths),
                            "readme_instr": len(INSTR_RE.findall(readme)), "gpu": len(GPU_RE.findall(readme)),
                            "heavy": ";".join(sorted({m.group(0) for m in HEAVY_RE.finditer(readme)}))[:200]})
            t.add(row)
        except RateLimited as e:
            w = e.reset - time.time() + 5
            log("github rate limit, wait", int(w))
            if time.time() + w > run.deadline:
                return False
            run.checkpoint()
            time.sleep(max(w, 0))
        except Failed:
            run.state["errors"] += 1
        run.tick(f"{len(t.keys)}/{len(repos)}")
        if run.time_up():
            return False
    return True


# ---------------- S5 ----------------
LEVELS = ["R3", "R3?", "R2", "R1", "R0"]


def s5(run):
    papers = {p["openalex"]: p for p in read(run.out / "papers.tsv")}
    acc = {a["openalex"]: a for a in read(run.out / "access.tsv")}
    repos = {r["repo"]: r for r in read(run.out / "repos.tsv")}
    links = {}
    for l in read(run.out / "links.tsv"):
        links.setdefault(l["openalex"], []).append(l)
    rows = []
    for oid, a in acc.items():
        p = papers[oid]
        ls = links.get(oid, [])
        cand = []
        for l in ls:
            if l["kind"] == "repo" and l["target"] in repos:
                r = repos[l["target"]]
                own = l["section"] == "code_availability" or l["via"] == "zenodo"
                cand.append((r, own))
        zen_sw = [l["target"] for l in ls if l["kind"] == "zenodo_software"]
        zen_data = any(l["kind"] == "zenodo_dataset" for l in ls)
        dclass = a["data_class"]
        if dclass in ("unknown", "other") and zen_data:
            dclass = "public"
        best, why = None, ""
        alive = [(r, own) for r, own in cand if r.get("status") == "ok" and int(r.get("nfiles") or 0) > 3]
        alive.sort(key=lambda x: (x[1], bool(x[0]["env_files"]), int(x[0]["readme_instr"] or 0)), reverse=True)
        if alive:
            best, own = alive[0]
            env = bool(best["env_files"])
            instr = int(best["readme_instr"] or 0) > 0 or int(best["notebooks"] or 0) > 0
            heavy = bool(best["heavy"])
            if not (env and instr):
                lvl, why = "R1", "환경 파일 없음" if not env else "실행 안내 없음"
            elif dclass in ("controlled", "request"):
                lvl, why = "R2", "자료 " + dclass
            elif heavy:
                lvl, why = "R2", "자원 표지: " + best["heavy"]
            elif dclass == "public":
                lvl, why = "R3", ""
            else:
                lvl, why = "R3?", "자료 접근 미확인"
            if not own:
                why = (why + "; " if why else "") + "동반 여부 미확인(참고문헌 경유)"
        elif zen_sw:
            lvl, why = "R1", "Zenodo 소프트웨어만(GitHub 없음)"
        elif cand:
            lvl, why = "R0", "저장소 사라짐 또는 비어 있음"
        else:
            lvl, why = "R0", "코드 주소 없음"
        rows.append({"level": lvl, "date": p["date"], "journal": p["journal"], "title": p["title"], "doi": p["doi"],
                     "cited": p["cited"], "pct": p["pct"], "repo": best["full_name"] if best else (";".join(zen_sw[:2])),
                     "stars": best["stars"] if best else "", "env": best["env_files"] if best else "",
                     "data": dclass, "why": why, "openalex": oid})
    rows.sort(key=lambda r: (LEVELS.index(r["level"]), "" if not r["date"] else "".join(chr(255 - ord(c)) for c in r["date"])))
    cols = ["level", "date", "journal", "title", "doi", "cited", "pct", "repo", "stars", "env", "data", "why", "openalex"]
    with (run.out / "ranked.tsv").open("w", newline="") as f:
        w = csv.DictWriter(f, cols, delimiter="\t")
        w.writeheader()
        for r in rows:
            w.writerow({k: str(v).replace("\t", " ") for k, v in r.items()})
    return rows


# ---------------- S6 ----------------
def s6(run, rows):
    papers = read(run.out / "papers.tsv")
    acc = read(run.out / "access.tsv")
    links = read(run.out / "links.tsv")
    repos = read(run.out / "repos.tsv")
    dup = len(papers) - len({p["openalex"] for p in papers})
    with_code = {l["openalex"] for l in links if l["kind"] in ("repo", "zenodo_software", "codeocean")}
    lv = Counter(r["level"] for r in rows)
    why = Counter(r["why"].split(";")[0] for r in rows if r["level"] in ("R2", "R1", "R0"))
    jc = Counter(r["journal"] for r in rows if r["level"] in ("R3", "R3?"))
    L = [f"# 1단계 요약 — {run.job}", "",
         f"- 설정: `fields/{run.job}.json` · 기간 {run.cfg['from']} ~ {run.cfg['to']} · 생성 {time.strftime('%Y-%m-%d %H:%M')}",
         f"- 학술지 해석: " + "; ".join(f"{k}={v[1]}" for k, v in run.state.get("sources", {}).items()), "",
         "## 깔때기", "", "| 단계 | 수 |", "|---|---|",
         f"| S1 OpenAlex article (생명·보건 영역) | {len(papers)} (OpenAlex 총계 {run.state.get('s1_total')}) |",
         f"| 참고문헌 {run.cfg['min_refs']}개 이상(연구 논문 근사) | {len(acc)} |",
         f"| Crossref 참고문헌 받음 | {sum(1 for a in acc if a['crossref_refs'] not in ('', '0'))} |",
         f"| 전문(PMC) 받음 | {sum(1 for a in acc if a['epmc'] == 'yes')} |",
         f"| 코드 주소 있음(본문 단순 언급 제외) | {len(with_code)} |",
         f"| GitHub 저장소 점검 | {len(repos)} (살아 있음 {sum(1 for r in repos if r['status'] == 'ok')}) |", "",
         "## 재현 등급 (자동 판정)", "", "| 등급 | 수 |", "|---|---|"]
    L += [f"| {k} | {lv.get(k, 0)} |" for k in LEVELS]
    L += ["", "R3? = 코드·환경·안내는 있으나 자료 접근을 전문에서 확인 못 함(대개 비OA). 자동 판정이므로 표본 판독(T2)과 시험 재현(T3) 전에는 후보일 뿐이다.", "",
          "## R2 이하 주된 사유", "", "| 사유 | 수 |", "|---|---|"]
    L += [f"| {k} | {v} |" for k, v in why.most_common(10)]
    L += ["", "## R3·R3? 학술지 분포", "", "| 학술지 | 수 |", "|---|---|"] + [f"| {k} | {v} |" for k, v in jc.most_common()]
    L += ["", "## 상위 30 (재현 → 학술지 → 최근)", "", "| 등급 | 날짜 | 학술지 | 제목 | 저장소 | 자료 | 비고 |", "|---|---|---|---|---|---|---|"]
    for r in rows[:30]:
        L.append(f"| {r['level']} | {r['date']} | {r['journal']} | {r['title'][:90]} | {r['repo']} | {r['data']} | {r['why']} |")
    L += ["", f"- 오류 누계 {run.state['errors']} · S1 ID 중복 {dup}", ""]
    (run.out / "summary.md").write_text("\n".join(L))


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--job", required=True)
    ap.add_argument("--no-push", action="store_true")
    ap.add_argument("--deadline-min", type=float, default=float(os.environ.get("DEADLINE_MIN", "340")))
    a = ap.parse_args()
    run = Run(a.job, not a.no_push, a.deadline_min)
    for name, fn in (("S1", s1), ("S2", s2), ("S3", s3)):
        if name in run.state["stages_done"]:
            continue
        run.now_stage = name
        log("start", name)
        if not fn(run):
            run.checkpoint(final=True)
            log("deadline reached; unfinished")
            return 3
        run.state["stages_done"].append(name)
        run.checkpoint()
    run.now_stage = "S5-S6"
    s6(run, s5(run))
    run.state["unfinished"] = False
    q = WORK / "queue" / f"{a.job}.run"
    if q.exists():
        q.unlink()
    run.checkpoint(final=True)
    log("done")
    return 0


if __name__ == "__main__":
    sys.exit(main())
