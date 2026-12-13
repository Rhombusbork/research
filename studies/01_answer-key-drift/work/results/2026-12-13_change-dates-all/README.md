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

## 중간 결과 (약물 40/109 끝난 시점, 2026-12-13)

**버전 3,200개 파싱 · 수신 실패 400개.** 실패는 그 약물의 권고 파일이 그 날짜에 없던 것이다
(날짜 90개는 109약물의 합집합이므로, 약물마다 없는 날짜가 있다). 6약물판의 "수신 실패 0개"는
그 6개가 2020-10-01부터 계속 있었기 때문이다.

권고**등급**이 바뀐 릴리스가 **8개** 나왔다:

| 릴리스 | 약물 (바뀐 키 수) |
|---|---|
| 2021-06-14 | fosphenytoin 9 |
| 2021-08-18 | fosphenytoin 1 |
| 2022-09-14 | fosphenytoin 1 |
| 2023-02-27 | fosphenytoin 1 |
| 2023-03-09 | fosphenytoin 1 |
| **2023-04-12** | citalopram 6 · escitalopram 6 |
| 2026-02-03 | azathioprine 11 |
| 2026-02-05 | azathioprine 7 |

→ **보고서의 "다른 릴리스에는 없다"는 문장은 6약물 범위에서만 참이었다.** 그 문장은
"환자 10% 이상에 닿는 세 약물"로 범위를 좁혀 다시 써야 한다. 전수가 끝나면 이 표를 갱신한다.
