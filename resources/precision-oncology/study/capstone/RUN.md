# 01_cv_long.py 실행 카드

- 명령: `cd resources/precision-oncology/study/capstone && nohup micromamba run -n precision-oncology python -I 01_cv_long.py > results/run.log 2>&1 &`
- 시작: 2026-12-17. 예상 3~5시간(12코어, 추정).
- 단계: A LLR6 탐색 770조합 → B LLR6 2,000회 반복 CV → C RF16 → D RF6 → E RF6 탐색 10,000조합.
- 출력: `results/` (단계별 CSV, 100회 반복 또는 탐색 묶음마다 한 파일).
- 진행 확인: `tail -3 results/run.log` · `ls results | wc -l` (전부 끝나면 log 끝에 `all done`).
- 이어 돌리기: 같은 명령을 다시 실행하면 이미 있는 CSV는 건너뛴다.
- 멈추기: `pkill -f 01_cv_long.py`
