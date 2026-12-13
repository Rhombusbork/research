# 늦게 시작한 유전자를 표현형 층 분모에 넣는다 (다음 단계 4)

2022-01-28판이 없는 유전자(ABCG2·G6PD·NAT2) 때문에 표현형 층 분모가 12/16에 머물렀다.
시작 날짜를 **2022-09-14**로 옮기면 ABCG2와 G6PD가 들어온다
[근거: `file_artifact_history` 조회 — ABCG2 최초 2022-02-16, G6PD 2022-09-14, NAT2 2025-09-08].

## 재현

```bash
cd /home/neojun6007/research/.worktrees/cpic-answer-key-drift
P=/home/neojun6007/research/.venv/bin/python; W=studies/01_answer-key-drift/work
$P -I -W ignore -u $W/scripts/cpic_phenotype_drift_pilot.py \
    --cache $W/data/dip_xlsx_g6pd --out $W/results/2026-12-13_phenotype-late-genes \
    --from 2022-09-14 --to 2026-12-11 > .../phenotype_late_genes_out.txt
```

캐시(`$W/data/dip_xlsx_g6pd/`)는 git 제외다. 다른 스크립트의 캐시와 **반드시 다른 폴더**를 쓴다.

## 결과

- 분모 유전자 **14/16**. 공통 유전형 **38,234개 중 표현형 변경 1,531개 (4.00%)**,
  새로 추가된 유전형 67,137개.
- 창이 2022-09-14 ~ 2026-12-11이므로 **2022-01-28 창의 8.14%와 비교하지 않는다.**
- 남은 제외 둘:
  - **MT-RNR1** — 파일은 두 날짜 모두 있다. 표 24행이 전부 단일 하플로타입(슬래시 0행)이어서
    이배체형 규칙으로 셀 수 없다. 구조적 제외다.
  - **NAT2** — 최초판이 2025-09-08이다. 이 창에도 없다.
- **G6PD 하한 주의:** 17,204행 중 183행이 슬래시 없는 남성 반접합 행이고 규칙이 이를 버린다.

산출: `cpic_phenotype_drift_pilot.tsv`, `phenotype_late_genes_out.txt`.
