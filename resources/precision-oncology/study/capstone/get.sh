#!/usr/bin/env bash
# Actions 계산(Rhombusbork/loris-compute)을 지켜보다가: 실패한 묶음이 있으면 그 묶음만 다시 돌리고(최대 3번),
# 다 끝나면 결과 CSV를 받아 03_eval.py로 loris_results.md를 다시 쓰고 커밋·push한다. Claude 없이 혼자 돈다.
# 실행: nohup bash get.sh > results/get.log 2>&1 &
set -u
cd "$(dirname "$0")"
R=Rhombusbork/loris-compute
ST=results/status.txt
say() { echo "$(date '+%m-%d %H:%M') $*" | tee -a $ST; }
ID=$(gh run list -R $R -w loris.yml -L 1 --json databaseId -q '.[0].databaseId')
say "감시 시작 run=$ID"
for TRY in 0 1 2 3; do
  gh run watch "$ID" -R $R --interval 120 > results/watch.log 2>&1
  FAIL=$(gh run view "$ID" -R $R --json jobs -q '[.jobs[]|select(.name!="merge" and .conclusion!="success")]|length')
  say "시도 $TRY 끝: 실패·취소 묶음 $FAIL개"
  [ "$FAIL" = "0" ] && break
  [ "$TRY" = "3" ] && { say "3번 다시 돌려도 실패 — 손으로 확인 필요"; break; }
  gh run rerun "$ID" -R $R --failed && say "실패 묶음만 다시 실행" ; sleep 60
done
rm -rf .compute && mkdir .compute
gh run download "$ID" -R $R -p 'r-*' -D .compute
N=$(find .compute -name '*.csv' | wc -l)
find .compute -name '*.csv' -exec cp -n {} results/ \;
micromamba run -n precision-oncology python -I 03_eval.py
cd ../../../..
git add resources/precision-oncology/study/capstone/loris_results.md
git commit -q -m "LORIS results: Actions run $ID ($N CSV)

Co-Authored-By: Claude Opus 5.5 <noreply@anthropic.com>" && (git pull --rebase -q; git push -q)
cd - >/dev/null
say "결과 반영 끝: 받은 CSV $N개 → loris_results.md 커밋"
notify-send "LORIS 계산 끝" "받은 CSV $N개" 2>/dev/null || true
