#!/bin/sh
# 러너가 GitHub에 올린 결과를 이 PC로 당겨 오고 작업 목록을 갱신한다. Claude·토큰 없이 cron이 5분마다 실행.
# fast-forward만 한다: 로컬에 안 올린 커밋이나 겹치는 수정이 있으면 아무것도 바꾸지 않고 로그만 남긴다.
# 설치: crontab에 `*/5 * * * * /bin/sh <이 파일 절대경로> >> $HOME/.cache/prior-research-sync.log 2>&1`
cd "$(dirname "$0")/../../../.." || exit 1
old=$(git rev-parse HEAD)
out=$(git pull --ff-only -q origin study/prior-research 2>&1)
# 바뀐 것이 있을 때만 한 줄 남긴다(끝난 뒤 5분마다 같은 줄이 쌓이던 것을 막는다)
if [ "$old" != "$(git rev-parse HEAD)" ] || [ -n "$out" ]; then echo "$(date '+%F %T') $out $(git log --oneline -1)"; fi
/usr/bin/python3 -I studies/05_prior-research/work/scripts/jobs_board.py
