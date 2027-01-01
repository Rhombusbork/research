#!/bin/bash
# AE 추출 과제용 자료 모으기: 논문이 쓴 그 setid 라벨 4건 → 섹션 분할 → 선택 → 프롬프트.
A=/home/neojun6007/research/.worktrees/kr-label/studies/08_kr-label/askfdalabel
cd "$A" || exit 1
set -x
python3 -I code/step1_setids.py data_ae \
  a7016010-ce43-4c09-8d21-aeb697ffed31:LUZU \
  10e39d3b-8621-16f8-e063-6294a90a254e:ENTEREG \
  a3e6d688-7e5e-4ca3-b27e-79756c322a32:BESIVANCE \
  68bbf6a0-c4b5-47c1-8a1c-08220fbdbce6:BEPREVE || exit 1
python3 -I code/step2_organize.py data_ae || exit 1
python3 -I code/step3_retrieve.py data_ae ae || exit 1
python3 -I code/step4_augment.py data_ae ae || exit 1
