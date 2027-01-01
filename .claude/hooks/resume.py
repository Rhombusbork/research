#!/usr/bin/env python3
"""이어하기 훅 — 어느 기기·클라우드에서 열어도 멈춘 곳에서 잇는다. (study-system 과 research 에 같은 파일)

  resume.py start   SessionStart: 모든 원격 브랜치를 받아 '위치 기록'을 최근 순으로 보여 준다
  resume.py stop    Stop: 클라우드는 위치 기록을 스스로 커밋·push 하고, 그래도 빠진 것이 있으면 한 번 막는다. PC 는 오래 안 적었을 때만 알린다
  resume.py save "메시지" [파일…]   단계가 끝났을 때: 파일(안 쓰면 바뀐 공부 기록)을 커밋하고 push
  resume.py auto <폴더…>            PC cron(30분): 바뀐 공부 기록을 커밋하고, 밀린 커밋을 push. 토큰 0

위치 기록 = 지금.md · progress/*.md · *_questions.md (각 파일의 '지금 위치' 또는 '진행' 절, 없으면 첫머리)
push 는 그 브랜치에 이어진 원격으로만 한다(원격이 없는 브랜치는 PC 에서 올리지 않는다). 자동 작업(AUTO_RUN=1)에서는 start·stop 이 아무것도 안 한다.
같은 상태로는 두 번 막지 않는다. 훅 자체의 오류로 세션을 막지 않는다.
"""
import json
import os
import re
import subprocess
import sys
import time
from pathlib import Path

SHOW = 4          # 보여 줄 위치 기록 수
TURNS = 8         # 위치 기록을 안 고친 채 이만큼 답하면 한 번 알린다
AUTO_SHOW = 2     # 그중 자동 작업 기록은 이만큼까지
QUIET = 180       # cron 은 고친 지 이만큼(초) 지난 파일만 커밋
SECRET = re.compile(r"ghp_\w{20}|github_pat_|sk-ant-|AKIA[0-9A-Z]{16}|AIza[\w-]{30}|xox[bp]-|PRIVATE KEY-|eyJhbGci")
CLOUD = os.environ.get("CLAUDE_CODE_REMOTE") == "true"


def git(*a, timeout=30):
    r = subprocess.run(["git", "-c", "core.quotepath=off", *a], capture_output=True, text=True,
                       encoding="utf-8", errors="replace", timeout=timeout,
                       env={**os.environ, "GIT_TERMINAL_PROMPT": "0"})
    return r.stdout if r.returncode == 0 else ""


def is_pos(path):
    name = path.rsplit("/", 1)[-1]
    if path.startswith(("_archive/", "_hub/")) or name == "README.md":
        return False
    return name == "지금.md" or name.endswith("_questions.md") or bool(re.match(r"progress/[^/]+\.md$", path))


def by_hand(path):
    """사용자가 직접 공부한 기록인가 (아니면 자동 작업의 지금.md)."""
    return path.startswith("progress/") or path.endswith("_questions.md")


def is_record(path):
    """save·auto 가 알아서 커밋하는 공부 기록 (자동 작업의 지금.md 는 그 작업이 커밋한다)."""
    return (is_pos(path) and by_hand(path)) or (path.startswith("notes/") and path.endswith(".md"))


def run(*a, timeout=60):
    """(성공, 출력). index.lock 이 잡혀 있으면 잠깐 기다려 다시."""
    for _ in range(5):
        try:
            r = subprocess.run(["git", "-c", "core.quotepath=off", *a], capture_output=True, text=True, encoding="utf-8",
                               errors="replace", timeout=timeout, env={**os.environ, "GIT_TERMINAL_PROMPT": "0"})
        except subprocess.TimeoutExpired:
            return False, "시간 초과"
        if r.returncode == 0 or "index.lock" not in r.stderr:
            break
        time.sleep(2)
    return r.returncode == 0, (r.stdout if r.returncode == 0 else r.stderr or r.stdout).strip()


def changed():
    """커밋하지 않은 파일 (이름 바꾸기는 새 이름만)."""
    out, it = [], iter(git("status", "--porcelain", "-z", "--untracked-files=all").split("\0"))
    for x in it:
        if len(x) > 3:
            out.append(x[3:])
            if x[0] in "RC":
                next(it, None)
    return out


def commit(msg, paths):
    """paths 만 커밋 → 문제 설명 ('' = 됨). 다른 세션이 올려 둔(staged) 파일은 섞지 않는다."""
    for p in paths:
        if Path(p).is_file() and SECRET.search(Path(p).read_text(encoding="utf-8", errors="replace")):
            return f"{p} 에 비밀 키 같은 글자가 있어 커밋하지 않음"
    ok, out = run("add", "-A", "--", *paths)
    if ok:
        ok, out = run("commit", "-q", "-m", msg, "--", *paths)
    return "" if ok or "nothing to commit" in out or "no changes added" in out else "커밋 실패: " + out[-300:]


def merge_remote(up):
    """원격의 새 커밋을 합친다. 충돌하거나 저장 안 한 변경과 겹치면 아무것도 바꾸지 않고 설명을 돌려준다."""
    if run("merge-base", "--is-ancestor", "HEAD", up)[0]:
        target = up
    else:
        ok, tree = run("merge-tree", "--write-tree", "HEAD", up)
        if not ok:
            return "PC 와 GitHub 이 같은 곳을 다르게 고쳐 합치지 못함 → 채팅에서 합쳐야 함"
        ok, target = run("commit-tree", tree.split()[0], "-p", "HEAD", "-p", up, "-m", "Merge GitHub changes (이어하기)")
        if not ok:
            return "합치기 실패: " + target[-300:]
    ok, out = run("merge", "--ff-only", "-q", target)
    return "" if ok else "저장 안 한 변경과 겹쳐 합치지 못함: " + out[-300:]


def push():
    """지금 브랜치를 이어진 원격으로 → 문제 설명 ('' = 됨 또는 올릴 것 없음)."""
    b = git("symbolic-ref", "-q", "--short", "HEAD").strip()
    if not b:
        return "브랜치가 아닌 곳이라 올리지 못함"
    remote, ref = git("config", f"branch.{b}.remote").strip(), git("config", f"branch.{b}.merge").strip()
    if not (remote and ref):
        if not CLOUD:
            return f"{b}: 이어진 원격이 없어 올리지 않음"
        ok, out = run("push", "-q", "-u", "origin", f"HEAD:refs/heads/{b}")
        return "" if ok else "push 실패: " + out[-300:]
    up = f"refs/remotes/{remote}/{ref.removeprefix('refs/heads/')}"
    if git("rev-list", "-1", "HEAD", "--not", up) == "" and git("rev-parse", "-q", "--verify", up):
        return ""
    ok, out = run("push", "-q", remote, f"HEAD:{ref}")
    if not ok and re.search(r"rejected|fetch first|non-fast-forward", out):
        ok, out = run("fetch", "-q", remote, f"+{ref}:{up}")
        if ok:
            why = merge_remote(up)
            if why:
                return why
            ok, out = run("push", "-q", remote, f"HEAD:{ref}")
    return "" if ok else "push 실패: " + out[-300:]


def save(msg, paths):
    paths = paths or [p for p in changed() if is_record(p)]
    why = (commit(msg, paths) if paths else "") or push()
    print("⚠️ " + why if why else f"저장·push 됨 ({git('log', '-1', '--format=%h %s').strip()})")
    return 1 if why else 0


def auto(dirs):
    import shutil
    for d in dirs:
        os.chdir(d)
        old = [p for p in changed() if is_record(p) and not (Path(p).exists() and time.time() - Path(p).stat().st_mtime < QUIET)]
        why = (commit("진도 자동 저장", old) if old else "") or push()
        f = Path(git("rev-parse", "--absolute-git-dir").strip()) / "resume-warn"
        told = f.with_name("resume-told")
        if not why:
            f.unlink(missing_ok=True)
            told.unlink(missing_ok=True)
            continue
        again = f.exists()
        if not again or f.read_text() != why:
            print(time.strftime("%F %T"), d, why)
        f.write_text(why)
        bell = shutil.which("끝알림", path=os.path.expanduser("~/.local/bin"))  # cron 의 PATH 에는 없다
        if again and bell and not told.exists():  # 잠깐 끊긴 인터넷은 넘기고, 두 번 연속 실패하면 한 번만 알린다
            told.touch()
            subprocess.run([bell, "진도 저장 안 됨", f"{Path(d).name}: {why[:200]}"], capture_output=True, timeout=30)


def excerpt(text):
    """'지금 위치'·'진행' 절, 없으면 첫머리. 길면 자른다."""
    m = re.search(r"^## (?:지금 위치|진행)[^\n]*\n(.*?)(?=^## |\Z)", text, re.M | re.S)
    lines = [x for x in (m.group(1) if m else text).splitlines() if x.strip()]
    return [x[:500] for x in lines[-8:]] if m else [x[:250] for x in lines[:5]]


def positions():
    """[(커밋 시각, 브랜치, 경로)] 직접 공부한 기록 먼저, 그다음 자동 작업. 각각 최근 순. 같은 경로는 가장 새 브랜치 하나만."""
    best = {}
    for ref in ["HEAD", *git("for-each-ref", "--sort=-committerdate", "--format=%(refname)", "refs/remotes").split()]:
        if ref.endswith("/HEAD"):
            continue
        for p in filter(is_pos, git("ls-tree", "-r", "-z", "--name-only", ref).split("\0")):
            t = int(git("log", "-1", "--format=%ct", ref, "--", p).strip() or 0)
            if t > best.get(p, (0, ""))[0]:
                best[p] = (t, ref)
    return sorted(((t, r, p) for p, (t, r) in best.items()), key=lambda x: (by_hand(x[2]), x[0]), reverse=True)


def state_file(sid):
    d = Path(git("rev-parse", "--absolute-git-dir").strip()) / "resume"
    d.mkdir(exist_ok=True)
    return d / (re.sub(r"\W", "_", sid or "none") + ".json")


def load(f):
    try:
        return json.loads(f.read_text())
    except (OSError, ValueError):
        return {"ts": int(time.time()), "stops": 0, "told": []}


def fetch(timeout):
    try:
        return subprocess.run(["git", "fetch", "-q", "--prune", "origin", "+refs/heads/*:refs/remotes/origin/*"],
                              capture_output=True, timeout=timeout,
                              env={**os.environ, "GIT_TERMINAL_PROMPT": "0"}).returncode == 0
    except subprocess.TimeoutExpired:
        return False


def unpushed_commits():
    return git("log", "--format=%h", "HEAD", "--not", "--remotes=origin").split()


def start(inp):
    f = state_file(inp.get("session_id"))
    if not f.exists():
        f.write_text(json.dumps(load(f)))
    if git("rev-parse", "--is-shallow-repository").strip() == "true":  # 얕은 복제는 파일마다의 시각을 모른다 → 이력만(내용 빼고) 받는다
        run("fetch", "-q", "--unshallow", "--filter=blob:none", "origin", "+refs/heads/*:refs/remotes/origin/*", timeout=70)
    ok = fetch(40)
    here = git("rev-parse", "--abbrev-ref", "HEAD").strip()
    print("# 이어하기: 멈춘 곳 (직접 공부한 것 먼저, 모든 브랜치에서)")
    if not ok:
        print("⚠️ GitHub 에서 새로 받지 못했다. 아래는 옛 기록일 수 있으니 사용자에게 그렇게 말할 것.")
    warn = Path(git("rev-parse", "--absolute-git-dir").strip()) / "resume-warn"
    if warn.exists():
        print("⚠️ 진도 저장이 막혀 있다: " + warn.read_text())
    pos, n = [], 0
    for x in positions():  # 자동 작업 기록은 AUTO_SHOW 개만 앞에, 나머지는 뒤로
        n += not by_hand(x[2])
        pos.append((n > AUTO_SHOW and not by_hand(x[2]), x))
    pos = [x for _, x in sorted(pos, key=lambda v: v[0])]
    show = min(SHOW, AUTO_SHOW + sum(by_hand(x[2]) for x in pos))
    for t, ref, p in pos[:show]:
        when = time.strftime("%Y-%m-%d %H:%M", time.gmtime(t + 9 * 3600))
        print(f"\n## {p}  [브랜치 {here if ref == 'HEAD' else ref.removeprefix('refs/remotes/').removeprefix('origin/')}, {when} KST]")
        print("\n".join(excerpt(git("show", f"{ref}:{p}"))))
    if not pos:
        print("위치 기록이 없다. 짐작하지 말고 사용자에게 어디까지 했는지 물을 것.")
    if pos[show:]:
        print("\n그 밖: " + ", ".join(p for _, _, p in pos[show:show + 12]))
    print(f"\n지금 브랜치: {here}. 이어갈 기록이 다른 브랜치에 있으면 CLAUDE.md '이어하기' 절차대로 그 내용을 먼저 가져온다.")


def stop(inp):
    if inp.get("stop_hook_active"):
        return
    f = state_file(inp.get("session_id"))
    st = load(f)
    st["stops"] += 1
    dirty = changed()
    done = [x for x in git("log", f"--since={st['ts']}", "--format=", "--name-only", "-z", "HEAD").replace("\n", "\0").split("\0") if x]
    mine = [p for p in dirty + done if is_pos(p) and not p.startswith("auto/")]
    why = []
    if CLOUD:  # 클라우드는 꺼지면 사라진다 → 기록은 스스로 올리고, 남은 것은 말해 준다. PC 는 cron 이 올린다
        rec = [p for p in dirty if is_record(p)]
        bad = commit("진도 저장", rec) if rec else ""
        unpushed = unpushed_commits()
        if unpushed and not bad:
            bad = push()
            unpushed = unpushed_commits()
            if unpushed and fetch(20):  # 얕은 복제는 push 해도 원격 정보가 안 바뀐다 → 받아서 다시 본다
                unpushed = unpushed_commits()
        if bad or unpushed:
            why.append(("push:" + (unpushed or [bad])[0], f"올리지 않은 커밋 {len(unpushed)}개 → push" + (f" ({bad})" if bad else "")))
        d = [p for p in changed()]
        if d:
            why.append(("dirty:" + "|".join(sorted(d))[:300], f"커밋하지 않은 파일: {', '.join(d[:6])} → 이 세션 것이면 커밋·push"))
        if not mine and [p for p in dirty + done if not p.startswith((".claude/", "CLAUDE.md"))]:
            why.append(("nopos:" + git("rev-parse", "HEAD").strip(), "이 세션에서 파일을 바꿨는데 위치 기록을 안 고쳤다 → 멈춘 곳·다음 한 걸음·답 안 한 질문을 적고 커밋·push"))
    at = max([int(Path(p).stat().st_mtime) for p in mine if Path(p).exists()], default=0)
    if at > st.get("pos_time", st["ts"]):  # 지난번 뒤로 위치 기록을 고쳤다
        st["pos_time"], st["pos_at"] = at, st["stops"]
    if st["stops"] - st.get("pos_at", 0) >= TURNS:
        st["pos_at"] = st["stops"]
        why.append((f"turns:{st['stops']}", f"위치 기록을 고친 지 {TURNS}번 넘게 답했다 → 공부·연구가 나아갔으면 지금 위치를 적는다 (아니면 무시)"))
    why = [(k, m) for k, m in why if k not in st["told"]]
    st["told"] = (st["told"] + [k for k, _ in why])[-50:]
    f.write_text(json.dumps(st))
    if why:
        print(json.dumps({"decision": "block", "reason": "이어하기 규칙 (CLAUDE.md '이어하기'):\n- " + "\n- ".join(m for _, m in why)},
                         ensure_ascii=False))


if __name__ == "__main__":
    try:
        sys.stdout.reconfigure(encoding="utf-8")
        cmd, args = sys.argv[1], sys.argv[2:]
        if cmd == "auto":
            sys.exit(auto(args))
        if cmd in ("start", "stop") and os.environ.get("AUTO_RUN"):
            sys.exit(0)
        raw = "" if cmd == "save" or sys.stdin.isatty() else sys.stdin.read()
        os.chdir(os.environ.get("CLAUDE_PROJECT_DIR") or Path(__file__).resolve().parents[2])
        if cmd == "save":
            sys.exit(save(args[0] if args else "진도 저장", args[1:]))
        {"start": start, "stop": stop}[cmd](json.loads(raw or "{}"))
    except Exception as e:  # 훅이 깨져도 세션은 돌아야 한다
        print(f"이어하기 훅 오류: {e!r}", file=sys.stderr)
