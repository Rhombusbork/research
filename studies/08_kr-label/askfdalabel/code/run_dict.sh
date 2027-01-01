#!/bin/bash
# DICT 과제용 자료 모으기: DailyMed 수집 → 섹션 분할 → 라벨 선택 → 프롬프트.
A=/home/neojun6007/research/.worktrees/kr-label/studies/08_kr-label/askfdalabel
cd "$A" || exit 1
set -x
python3 -I code/step1_collect.py data_dict tigecycline capreomycin fulvestrant streptomycin || exit 1
python3 -I code/step2_organize.py data_dict || exit 1
python3 -I code/step3_retrieve.py data_dict dict || exit 1
python3 -I code/step4_augment.py data_dict dict || exit 1
