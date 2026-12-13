"""Install-and-run smoke test of Python research repos. Runs on an Actions job WITHOUT any token (untrusted code).
Usage:
  python -I exec_test.py run <exec_targets.tsv> <out.tsv> --shard i --of n
  python -I exec_test.py merge <artifacts_dir> <out_dir> <reuse.tsv> <summary_static.md>
Per repo (fresh clone, fresh venv, deleted afterwards):
  install  : uv pip install -e .  (fallback -r requirements.txt, then -e . --no-deps); 900 s
  import   : python -c "import <module>" for package name / top-level packages; 180 s
  cli      : first [project.scripts] entry --help; 60 s
  tests    : pytest -q -x --maxfail=5 if a tests dir exists; 600 s
Failure class (ReproScore-style): clone_fail · install_dep · missing_module · code_error · timeout · success.
PyTorch CPU index is added (--extra-index-url .../whl/cpu, unsafe-best-match) to keep wheels small; no GPU on runners."""
import csv, glob, json, os, re, shutil, subprocess, sys, time
from collections import Counter
from datetime import datetime, timezone

def sh(cmd, cwd=None, timeout=600, env=None):
    t = time.time()
    try:
        p = subprocess.run(cmd, shell=True, cwd=cwd, capture_output=True, text=True, timeout=timeout, env=env)
        return p.returncode, (p.stdout[-1500:] + "\n" + p.stderr[-1500:]).strip(), round(time.time() - t)
    except subprocess.TimeoutExpired:
        return 124, "TIMEOUT", round(time.time() - t)

def pick_python(pyproject):
    m = re.search(r'requires-python\s*=\s*["\']([^"\']+)', pyproject)
    if not m: return "3.10"
    spec = m.group(1).replace(" ", "")
    def ok(v):
        vv = tuple(map(int, v.split(".")))
        for c in spec.split(","):
            mm = re.match(r"(>=|<=|<|>|==|~=|!=)?(\d+(?:\.\d+)*)", c)
            if not mm: continue
            op, x = mm.group(1) or "==", tuple(map(int, mm.group(2).split(".")[:2]))
            if op in (">=", "~=") and vv < x: return False
            if op == ">" and vv <= x: return False
            if op == "<" and vv >= x: return False
            if op == "<=" and vv > x: return False
            if op == "==" and vv[:len(x)] != x[:2]: return False
        return True
    return next((v for v in ("3.12", "3.11", "3.10", "3.9", "3.8") if ok(v)), "3.10")

def run(targets, out, shard, of):
    rows = [r for i, r in enumerate(csv.DictReader(open(targets, encoding="utf-8"), delimiter="\t")) if i % of == shard]
    env = dict(os.environ, UV_EXTRA_INDEX_URL="https://download.pytorch.org/whl/cpu", UV_INDEX_STRATEGY="unsafe-best-match",
               PIP_DISABLE_PIP_VERSION_CHECK="1", MPLBACKEND="Agg")
    res = []
    for r in rows:
        repo = r["repo"]; d = os.path.abspath("w_" + repo.replace("/", "__")); shutil.rmtree(d, ignore_errors=True)
        rec = dict(repo=repo, python="", install="", install_sec="", import_ok="", module="", cli="", tests="", n_pass="", n_fail="",
                   failure="", tail="")
        rc, tail, _ = sh(f"git clone -q --depth 1 https://github.com/{repo}.git {d}", timeout=180)
        if rc:
            rec.update(failure="clone_fail", tail=tail[-300:]); res.append(rec); continue
        pp = open(f"{d}/pyproject.toml", encoding="utf-8", errors="ignore").read() if os.path.exists(f"{d}/pyproject.toml") else ""
        py = pick_python(pp); rec["python"] = py
        sh(f"uv venv -q --python {py} .venv", cwd=d, timeout=300, env=env)
        PY = f"{d}/.venv/bin/python"; UV = f"uv pip install -q --python {PY}"
        has_pkg = any(os.path.exists(f"{d}/{x}") for x in ("pyproject.toml", "setup.py", "setup.cfg"))
        has_req = os.path.exists(f"{d}/requirements.txt")
        rc, tail, sec = (sh(f"{UV} -e .", cwd=d, timeout=900, env=env) if has_pkg else (1, "", 0))
        if rc and has_req:
            rc, tail, s2 = sh(f"{UV} -r requirements.txt", cwd=d, timeout=900, env=env); sec += s2
            if not rc and has_pkg: sh(f"{UV} --no-deps -e .", cwd=d, timeout=300, env=env)
        rec.update(install="ok" if rc == 0 else ("timeout" if rc == 124 else "fail"), install_sec=sec)
        if rc:
            rec.update(failure="timeout" if rc == 124 else "install_dep", tail=tail[-300:])
        else:
            mods = []
            if r.get("pkg"): mods.append(re.sub(r"[-.]", "_", r["pkg"]).lower())
            for base in (d, f"{d}/src"):
                mods += [os.path.basename(os.path.dirname(x)) for x in glob.glob(f"{base}/*/__init__.py")
                         if not re.search(r"/(tests?|docs?|examples?|scripts?)/__init__", x)]
            mods = list(dict.fromkeys(m for m in mods if m.isidentifier()))
            itail = "no importable package found"; irc = 1
            for mname in mods[:4]:
                irc, itail, _ = sh(f"{PY} -c 'import {mname}'", cwd="/tmp", timeout=180, env=env)
                if irc == 0: rec["module"] = mname; break
            if not mods:   # script-only repo: installing requirements is the whole check
                irc, itail = 0, ""
            rec["import_ok"] = "Y" if irc == 0 else ("timeout" if irc == 124 else "N")
            if irc:
                rec.update(failure="timeout" if irc == 124 else ("missing_module" if "ModuleNotFoundError" in itail else "code_error"), tail=itail[-300:])
            else:
                rec["failure"] = "success"
            sc = re.search(r"\[project\.scripts\]\s*\n\s*([\w.-]+)\s*=", pp)
            if sc:
                crc, _, _ = sh(f"{d}/.venv/bin/{sc.group(1)} --help", cwd="/tmp", timeout=60, env=env)
                rec["cli"] = "ok" if crc == 0 else "fail"
            if any(os.path.isdir(f"{d}/{t}") for t in ("tests", "test", "src/tests")):
                sh(f"{UV} pytest", cwd=d, timeout=300, env=env)
                trc, ttail, _ = sh(f"{PY} -m pytest -q -x --maxfail=5 -p no:cacheprovider", cwd=d, timeout=600, env=env)
                rec["tests"] = {0: "pass", 1: "fail", 124: "timeout", 5: "none"}.get(trc, f"error{trc}")
                m1 = re.search(r"(\d+) passed", ttail); m2 = re.search(r"(\d+) failed", ttail)
                rec["n_pass"] = m1.group(1) if m1 else ""; rec["n_fail"] = m2.group(1) if m2 else ""
        res.append(rec)
        shutil.rmtree(d, ignore_errors=True); sh("uv cache prune -q", timeout=300)
        print(repo, rec["failure"], rec["tests"], flush=True)
    with open(out, "w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, list(res[0].keys()) if res else ["repo"], delimiter="\t"); w.writeheader(); w.writerows(res)

def merge(adir, out_dir, reuse_tsv, static_md):
    ex = []
    for f in sorted(glob.glob(f"{adir}/**/exec-*.tsv", recursive=True)):
        ex += list(csv.DictReader(open(f, encoding="utf-8"), delimiter="\t"))
    st = {r["repo"]: r for r in csv.DictReader(open(reuse_tsv, encoding="utf-8"), delimiter="\t")}
    for r in ex:
        s = st.get(r["repo"], {})
        for k in ("score", "kind", "published", "tags", "journal", "date", "title", "doi", "stars"): r[k] = s.get(k, "")
    cols = list(ex[0].keys()) if ex else ["repo"]
    with open(f"{out_dir}/exec.tsv", "w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, cols, delimiter="\t"); w.writeheader(); w.writerows(ex)
    n = len(ex); fc = Counter(r["failure"] for r in ex); tc = Counter(r["tests"] for r in ex if r["tests"])
    good = [r for r in ex if r["failure"] == "success" and r["tests"] in ("pass", "", "none") and r["cli"] != "fail"]
    good.sort(key=lambda r: -float(r["score"] or 0))
    pct = lambda a: f"{a}/{n} ({100 * a / n:.0f}%)" if n else "0"
    md = ["# 재사용성 분류 + 실행 시험 — reuse", "", f"- 생성 {datetime.now(timezone.utc):%Y-%m-%d %H:%M} UTC · 실행 대상 {n}",
          f"- 설치 성공 {pct(sum(r['install']=='ok' for r in ex))} · 설치+import 성공 {pct(fc['success'])} · 추천(성공, 테스트 통과 또는 없음) {pct(len(good))}",
          "- 실패 유형: " + " · ".join(f"{k} {v}" for k, v in fc.most_common()),
          "- 테스트: " + " · ".join(f"{k} {v}" for k, v in tc.most_common()), "",
          "## 추천 재사용 코드(설치·import 성공, 테스트 통과 또는 테스트 없음)", "",
          "| 점수 | 종류 | 배포 | 테스트 | 태그 | 저장소 | 논문 |", "|---|---|---|---|---|---|---|"]
    md += [f"| {r['score']} | {r['kind']} | {r['published']} | {r['tests'] or '-'} {r['n_pass']} | {r['tags']} | {r['repo']} | {r['journal']} {r['date'][:4]} {r['title'][:60]} |" for r in good]
    md += ["", "---", ""] + (open(static_md, encoding="utf-8").read().splitlines() if os.path.exists(static_md) else [])
    open(f"{out_dir}/summary.md", "w", encoding="utf-8").write("\n".join(md) + "\n")
    json.dump({"unfinished": False, "last_checkpoint": datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%S+0000")},
              open(f"{out_dir}/state.json", "w"))

if __name__ == "__main__":
    a = sys.argv
    if a[1] == "run":
        run(a[2], a[3], int(a[a.index("--shard") + 1]), int(a[a.index("--of") + 1]))
    else:
        merge(a[2], a[3], a[4], a[5])
