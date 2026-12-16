#!/bin/bash
# blind judge: shuffles B/C into X/Y, fresh isolated claude sees only user_text + X + Y
D="$(cd "$(dirname "$0")" && pwd)"; cd "$D"
if [ $((RANDOM % 2)) -eq 0 ]; then X=iei_B.md; Y=iei_C.md; else X=iei_C.md; Y=iei_B.md; fi
echo "X=$X Y=$Y" > judge_key.txt   # 판정이 끝난 뒤에 연다
strip(){ sed '/^## 결과 한눈에/,$d' "$1"; }
P="아래 [사용자 글]은 한 사람이 직접 쓴 한국어 발표 대본이다. [X]와 [Y]는 다른 주제의 대본 두 편이다. 내용(사실)이 아니라 글쓰기 방식만 보고 판정하라.
1. X와 Y 중 어느 쪽이 [사용자 글]의 글쓰기 방식에 더 가까운가? 한 줄로 답하라.
2. 항목별 비교 표: 문단 구성(첫 문장의 역할·길이), 문장 길이와 잇는 방식, 연결어 사용, 정의하는 방식, 기전 설명의 깊이, 숫자 다루는 방식, 절과 절을 잇는 방식. 각 칸에 사용자 글 / X / Y의 특징과 짧은 예문을 인용하라.
3. X와 Y 각각에서 사용자라면 쓰지 않았을 문장 3개씩을 인용하고 이유를 한 줄로.
마크다운으로만 출력하라.

[사용자 글]
$(cat user_text.md)

[X]
$(strip $X)

[Y]
$(strip $Y)"
cd /tmp/claude-1000/-home-neojun6007-research/b04d994e-fe5b-454a-b78b-3bc34e2a2866/scratchpad/blindcwd && claude -p "$P" --setting-sources project --tools "" --strict-mcp-config --no-session-persistence --model claude-opus-5-5 < /dev/null > "$D/judge_result.md" 2>"$D/judge_result.err"
