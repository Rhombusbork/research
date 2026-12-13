# 권고 변경이 어느 릴리스에서 일어났는가 — 전 약물 (진행 중)

6약물판(`2026-12-13_change-dates`)을 권고 파일이 있는 **약물 109개 전부**로 넓힌 것.
단일 실행이 몇 시간 걸린다. 끊기면 같은 명령을 다시 돌린다 — 받은 xlsx는 건너뛴다.

```bash
cd /home/neojun6007/research/.worktrees/cpic-answer-key-drift
P=/home/neojun6007/research/.venv/bin/python; W=studies/01_answer-key-drift/work
$P -I -u $W/scripts/rec_change_dates.py --cache $W/data/rec_xlsx_cache \
    --out $W/results/2026-12-13_change-dates-all --drugs all \
    > $W/results/2026-12-13_change-dates-all/rec_change_dates_all_out.txt
# 중간 상태 읽기 (네트워크 안 씀)
python3 -I $W/scripts/rec_change_dates_interim.py \
    --out-txt $W/results/2026-12-13_change-dates-all/rec_change_dates_all_out.txt
```

## 최종 결과 (약물 109/109, 2026-12-13)

**버전 8,269판 파싱 · 수신 실패 1,541건**(약물당 평균 14.1). 실패는 그 약물의 권고 파일이 그 날짜에
없던 것이다 — 날짜 90개는 109약물의 합집합이다.

- 권고문(문구 포함)이 한 번이라도 바뀐 약물 **24개**
- 권고**등급**이 바뀐 약물 **9개** (azathioprine · citalopram · escitalopram · fosphenytoin ·
  mercaptopurine · paroxetine · phenytoin · rasburicase · thioguanine), 릴리스 **11개**

| 릴리스 | 등급이 바뀐 약물 (키 수) |
|---|---|
| 2021-06-14 | fosphenytoin 9 · phenytoin 9 |
| 2021-08-18 | fosphenytoin 1 |
| 2022-09-14 | fosphenytoin 1 · rasburicase 1 |
| 2023-02-27 | fosphenytoin 1 |
| 2023-03-09 | fosphenytoin 1 · phenytoin 1 |
| **2023-04-12** | **citalopram 6 · escitalopram 6 · paroxetine 16** |
| 2023-05-10 | phenytoin 1 |
| 2023-06-05 | phenytoin 1 |
| 2023-10-02 | phenytoin 1 |
| 2026-02-03 | azathioprine 11 · mercaptopurine 7 · thioguanine 7 |
| 2026-02-05 | azathioprine 7 · mercaptopurine 7 · thioguanine 7 |

환자 비율은 `../2026-12-13_discard-conditions/`에서 붙인다. 10%를 넘는 것은 깃발(구조 개편·환산 불가)
제외 후 2023-04-12의 세 건뿐이고, 깃발 없는 11건의 분포는 0.46% 여덟 · 47~97% 셋이다.

