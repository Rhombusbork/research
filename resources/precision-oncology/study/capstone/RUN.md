# 계산 실행 카드

## Actions (현재 방식, 2026-12-17~)
- 계산 저장소: `Rhombusbork/loris-compute` (비공개). 작업 75개를 동시에 돌린다: C 나머지 5묶음(rep 1500~1900), D 20묶음, E 50묶음. A·B와 C 0~1400은 노트북에서 끝났다.
- 진행 확인: `gh run list -R Rhombusbork/loris-compute -L 1`
- 받기: `get.sh`가 자동으로 기다렸다가 결과 CSV를 `results/`로 받고 `03_eval.py`로 [loris_results.md](loris_results.md)를 다시 쓰고 커밋·push한다. 끝나면 `results/status.txt`에 한 줄과 데스크톱 알림.
  - 다시 받기: `nohup bash get.sh > results/get.log 2>&1 &`
- 실패한 묶음만 다시: 계산 저장소에서 `gh run rerun <ID> --failed -R Rhombusbork/loris-compute`, 그 뒤 get.sh 다시.

## 노트북 (예전 방식)
- `nohup micromamba run -n precision-oncology python -I 01_cv_long.py > results/run.log 2>&1 &` — A→E 전부 순서대로. 이미 있는 CSV 묶음은 건너뛴다.
- 한 묶음만: `python -I 01_cv_long.py C 1500`
- 멈추기: `pkill -f "python -I 01_cv_long"`
