#!/usr/bin/env python3
"""이어하기 훅 — 어느 기기·클라우드에서 열어도 멈춘 곳에서 잇는다. (study-system 과 research 에 같은 파일)

  resume.py start   SessionStart: 모든 원격 브랜치를 받아 '위치 기록'을 최근 순으로 보여 준다
  resume.py stop    Stop: 위치 기록이 빠졌거나 GitHub 에 안 올라갔으면 끝내기 전에 한 번 막는다

위치 기록 = 지금.md · progress/*.md · *_questions.md (각 파일의 '지금 위치' 또는 '진행' 절, 없으면 첫머리)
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


def excerpt(text):
    """'지금 위치'·'진행' 절, 없으면 첫머리. 길면 자른다."""
    m = re.search(r"^## (?:지금 위치|진행)[^\n]*\n(.*?)(?=^## |\Z)", text, re.M | re.S)
    lines = [x for x in (m.group(1) if m else text).splitlines() if x.strip()]
    return [x[:500] for x in lines[-8:]] if m else [x[:250] for x in lines[:5]]


def positions():
    """[(커밋 시각, 브랜치, 경로)] 직접 공부한 기록 먼저, 그다음 자동 작업. 각각 최근 순. 같은 경로는 가장 새 브랜치 하나만."""
    best = {}
    for ref in git("for-each-ref", "--sort=-committerdate", "--format=%(refname)", "refs/remotes/origin").split():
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
    ok = fetch(100)
    here = git("rev-parse", "--abbrev-ref", "HEAD").strip()
    print("# 이어하기: 멈춘 곳 (직접 공부한 것 먼저, 모든 브랜치에서)")
    if not ok:
        print("⚠️ GitHub 에서 새로 받지 못했다. 아래는 옛 기록일 수 있으니 사용자에게 그렇게 말할 것.")
    pos = positions()
    for t, ref, p in pos[:SHOW]:
        when = time.strftime("%Y-%m-%d %H:%M", time.gmtime(t + 9 * 3600))
        print(f"\n## {p}  [브랜치 {ref.removeprefix('refs/remotes/origin/')}, {when} KST]")
        print("\n".join(excerpt(git("show", f"{ref}:{p}"))))
    if not pos:
        print("위치 기록이 없다. 짐작하지 말고 사용자에게 어디까지 했는지 물을 것.")
    if pos[SHOW:]:
        print("\n그 밖: " + ", ".join(p for _, _, p in pos[SHOW:SHOW + 12]))
    print(f"\n지금 브랜치: {here}. 이어갈 기록이 다른 브랜치에 있으면 CLAUDE.md '이어하기' 절차대로 그 내용을 먼저 가져온다.")


def stop(inp):
    if inp.get("stop_hook_active"):
        return
    f = state_file(inp.get("session_id"))
    st = load(f)
    st["stops"] += 1
    dirty = [x[3:] for x in git("status", "--porcelain", "-z", "--untracked-files=all").split("\0") if len(x) > 3]
    done = [x for x in git("log", f"--since={st['ts']}", "--format=", "--name-only", "-z", "HEAD").replace("\n", "\0").split("\0") if x]
    unpushed = unpushed_commits()
    if unpushed and fetch(20):  # 얕은 복제는 push 해도 원격 정보가 안 바뀐다 → 받아서 다시 본다
        unpushed = unpushed_commits()
    why = []
    if unpushed:
        why.append(("push:" + unpushed[0], f"올리지 않은 커밋 {len(unpushed)}개 → push"))
    d = [p for p in dirty if CLOUD or is_pos(p)]  # PC 에는 다른 세션이 만지는 파일이 있어 위치 기록만 본다
    if d:
        why.append(("dirty:" + "|".join(sorted(d))[:300], f"커밋하지 않은 파일: {', '.join(d[:6])} → 이 세션 것이면 커밋·push"))
    if any(map(is_pos, dirty + done)):
        st["pos_at"] = st["stops"] if any(map(is_pos, dirty)) else st.get("pos_at", st["stops"])
    elif CLOUD and [p for p in dirty + done if not p.startswith((".claude/", "CLAUDE.md"))]:
        why.append(("nopos:" + git("rev-parse", "HEAD").strip(), "이 세션에서 파일을 바꿨는데 위치 기록을 안 고쳤다 → 멈춘 곳·다음 한 걸음·답 안 한 질문을 적고 커밋·push"))
    if st["stops"] - st.get("pos_at", 0) >= TURNS:
        st["pos_at"] = st["stops"]
        why.append((f"turns:{st['stops']}", f"위치 기록을 고친 지 {TURNS}번 넘게 답했다 → 공부·연구가 나아갔으면 지금 위치를 적고 커밋·push (아니면 무시)"))
    why = [(k, m) for k, m in why if k not in st["told"]]
    st["told"] = (st["told"] + [k for k, _ in why])[-50:]
    f.write_text(json.dumps(st))
    if why:
        print(json.dumps({"decision": "block", "reason": "이어하기 규칙 (CLAUDE.md '이어하기'):\n- " + "\n- ".join(m for _, m in why)},
                         ensure_ascii=False))


if __name__ == "__main__":
    try:
        sys.stdout.reconfigure(encoding="utf-8")
        raw = "" if sys.stdin.isatty() else sys.stdin.read()
        os.chdir(os.environ.get("CLAUDE_PROJECT_DIR") or Path(__file__).resolve().parents[2])
        {"start": start, "stop": stop}[sys.argv[1]](json.loads(raw or "{}"))
    except Exception as e:  # 훅이 깨져도 세션은 돌아야 한다
        print(f"이어하기 훅 오류: {e!r}", file=sys.stderr)
