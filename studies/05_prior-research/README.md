# 선행연구 탐색 (`prior-research`)

좋은 논문이 실제로 쓴 GitHub 저장소를 분야별로 모은다. 2026-12-13 시작, 브랜치 `study/prior-research`.

| 문서 | 내용 |
|---|---|
| [prior-research_plan.md](prior-research_plan.md) | 수집 계획과 방법: 정의, 관문, 분야, 수집 경로, 회차 절차, 기록 형식 |
| [prior-research_target.md](prior-research_target.md) | **현재 기준**: 목표(쓸 코드 + 만들 아이디어), 포함·제외 기준, 사용자 원문, 해당 논문 유형 |
| [prior-research_directions.md](prior-research_directions.md) | **방향별 판독**: 6개 방향(질문·방법·자원·벤치마크·연장·모델)과 방향별 최적 후보 |
| [prior-research_report.md](prior-research_report.md) | 현재 상태와 결과 수치. 최신이 위 |
| [prior-research_repro-plan.md](prior-research_repro-plan.md) | **재현 계획(S7)**: 후보 6편, 사전등록 목표 수치, 절차 R1~R6, 실패 분류 |
| [prior-research_stage1-review.md](prior-research_stage1-review.md) | 1단계 결과 분석: 총정리 + 상세 |
| [prior-research_existing-collections.md](prior-research_existing-collections.md) | 혼자 재현 가능한 연구를 모아 둔 기존 목록·DB 검색 |
| [prior-research_prior-work.md](prior-research_prior-work.md) | 같은 일을 한 선행 작업과 판정기 보완안 |
| [prior-research_explainer.md](prior-research_explainer.md) | 배경 없이 읽는 설명 |

수집·분류는 GitHub Actions에서 코드로만 돈다. 결과는 파일에 쌓이고 5분마다 커밋된다. 작업 상태: [prior-research_jobs.md](prior-research_jobs.md).

```
work/scripts/   collect.py(1단계 수집) · utility_axes.py(코드 효용 분류) · collect_verified.py · jobs_board.py
work/fields/    작업 설정 <작업>.json
work/queue/     실행 요청 표지 <작업>.run — 푸시하면 실행
work/results/   <날짜>_<작업>/ 산출 TSV, state.json, progress.md, summary.md
```
