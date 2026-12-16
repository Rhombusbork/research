#!/usr/bin/env bash
# Actions 계산(Rhombusbork/loris-compute)이 끝나길 기다렸다가 결과 CSV를 받아 03_eval.py로 loris_results.md를 다시 쓰고 커밋·push한다.
# 실행: nohup bash get.sh > results/get.log 2>&1 &
set -u
cd "$(dirname "$0")"
R=Rhombusbork/loris-compute
ID=$(gh run list -R $R -w loris.yml -L 1 --json databaseId -q '.[0].databaseId')
gh run watch "$ID" -R $R --interval 60 --exit-status > results/watch.log 2>&1; S=$?
sleep 30
rm -rf .compute && gh repo clone $R .compute -- -q
N=$(ls .compute/results/*.csv 2>/dev/null | wc -l)
cp -n .compute/results/*.csv results/ 2>/dev/null
micromamba run -n precision-oncology python -I 03_eval.py
cd ../../../..   # research 저장소 뿌리
git add resources/precision-oncology/study/capstone/loris_results.md
git commit -q -m "LORIS results: Actions run $ID merged ($N CSV)

Co-Authored-By: Claude Opus 5.5 <noreply@anthropic.com>" && (git pull --rebase -q; git push -q)
echo "$(date '+%m-%d %H:%M') run=$ID 종료코드=$S 받은CSV=$N → loris_results.md 갱신" >> resources/precision-oncology/study/capstone/results/status.txt
notify-send "LORIS 계산 끝" "받은 CSV $N개, 종료코드 $S" 2>/dev/null || true
