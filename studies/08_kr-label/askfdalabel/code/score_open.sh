#!/bin/bash
# out/open/에 내려받은 답을 과제 폴더로 옮기고 채점한다. 사용: bash code/score_open.sh
cd "$(dirname "$0")/.." || exit 1
for t in dict ae; do
  [ -f "out/open/answers_$t.json" ] || { echo "답 없음: $t"; continue; }
  cp out/open/answers_$t.json* "data_$t/"
  python3 -I code/step6_$t.py data_$t 2>&1 | tee "out/채점_$t.txt"
done
