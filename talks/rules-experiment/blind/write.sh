#!/bin/bash
# usage: write.sh <rules.md> <facts.md> <out.md>  — blind writer: no CLAUDE.md, no memory, no tools, empty cwd
D="$(cd "$(dirname "$0")" && pwd)"; R="$D/$1"; F="$D/$2"; O="$D/$3"
CWD=/tmp/claude-1000/-home-neojun6007-research/b04d994e-fe5b-454a-b78b-3bc34e2a2866/scratchpad/blindcwd
P="아래 [규칙]만 따라 한국어 발표문(낭독용 대본)을 써라. 사실·숫자는 [사실 목록]에서만 가져오고, 목록에 없는 사실을 지어내지 마라. 출력은 완성된 마크다운 대본 본문만(설명·인사 없이).

[규칙]
$(cat "$R")

[사실 목록]
$(cat "$F")"
cd "$CWD" && claude -p "$P" --setting-sources project --tools "" --strict-mcp-config --no-session-persistence --model claude-opus-5-5 < /dev/null > "$O" 2>"$O.err"
