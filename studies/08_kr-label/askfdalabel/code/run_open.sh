#!/bin/bash
# 5단계(열린 모델)를 무료 Kaggle GPU에서 DICT와 AE 두 과제로 돌리고, 끝나면 6단계로 채점한다.
# 사용: bash code/run_open.sh      결과: data_dict/report_dict.json, data_ae/report_ae.json, out/채점_*.txt
S="$(cd "$(dirname "$0")/../.." && pwd)"
cd "$S/askfdalabel" || exit 1
mkdir -p out/open
# 7B로 돌던 첫 AE 실행이 남아 있으면 끝나기를 기다린다 (무료 GPU는 한 번에 하나)
while pgrep -f "kgpu.sh krlabel-ae " >/dev/null; do sleep 30; done
for t in dict ae; do   # 7B 답은 비교용으로 한 번만 옮겨 둔다
  f=data_$t/answers_$t.json
  [ -f "$f" ] && grep -q "Qwen2.5-7B" "$f" && mv "$f" "out/answers_${t}_7b.json"
  rm -f "$f.meta.json"
done
KGPU_ARGS="prompts_dict.json answers_dict.json dict prompts_ae.json answers_ae.json ae" \
KGPU_AFTER="bash '$S/askfdalabel/code/score_open.sh'; ~/tools/auto_run/깨우기.sh '$S'" \
  ~/tools/kaggle_gpu/kgpu.sh krlabel-open code/kgpu_answer.py out/open \
  data_dict/prompts_dict.json data_ae/prompts_ae.json || ~/tools/auto_run/깨우기.sh "$S"
