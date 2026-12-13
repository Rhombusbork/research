# 이 폴더는 백그라운드 작업이 쓰고 있다 (남은 것 10 — 합성 전 릴리스 측정)

## 상태 확인 (토큰 안 씀)
```bash
cat studies/01_answer-key-drift/work/results/2026-12-13_synthesis-all-releases/STATUS.txt   # 지금 어디까지
ls   studies/01_answer-key-drift/work/results/2026-12-13_synthesis-all-releases/DONE.txt    # 있으면 끝난 것
```

- `STATUS.txt` — 한 줄, 덮어쓰기. 현재 처리 중인 유전자 집합·날짜·누적 행 수.
- `GENESETS_DONE.txt` — 끝난 유전자 집합 목록.
- `synthesis_release_changes.tsv` — 결과. 유전자 집합마다 중간 저장되므로 끊겨도 남는다.
- `DONE.txt` — **끝나면 생긴다.** 원인 분해 최종값 + 환자 10% 이상 목록 + 다음 세션이 할 일 5단계.
- `synthesis_all_releases_out.txt` — 전체 로그.

## 끊겼으면
```bash
cd /home/neojun6007/research/.worktrees/cpic-answer-key-drift/studies/01_answer-key-drift/work
setsid nohup /home/neojun6007/research/.venv/bin/python -I -W ignore -u \
  scripts/synthesis_all_releases.py --rec-cache data/rec_xlsx_cache --dip-cache data/dip_xlsx_all \
  --out results/2026-12-13_synthesis-all-releases --resume < /dev/null \
  >> results/2026-12-13_synthesis-all-releases/synthesis_all_releases_out.txt 2>&1 &
```
`--resume`가 `GENESETS_DONE.txt`에 적힌 집합을 건너뛴다. xlsx는 전부 캐시에 있어 네트워크는 두 번만 쓴다.

## 끝난 뒤 할 일
`DONE.txt`의 5단계를 그대로 따른다. 핵심은 두 가지다.
1. 원인 분해 두 숫자(단일 58.6% / 다중 95.0%)를 전 릴리스 값으로 교체 — `cpic-drift_writeup.md` §4.3, `cpic-drift_claims.md` C2.
2. **환자 10% 이상이 2023-04-12 외에 더 있는지**. 없으면 결론 그대로, 있으면 폐기 조건 1 발동이라 판정을 다시 쓴다.
