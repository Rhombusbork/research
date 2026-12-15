# 연구 작업

현황 전체는 [../studies-status.md](../studies-status.md) (`_hub/00_common/studies-status.md`). 이 README는 이 폴더만 설명한다.

| 폴더 | 주제 | 비용 | 상태 | 첫 관문 |
|---|---|---|---|---|
| [00_debates/](00_debates/) | 주제 선정·공격 공간 | $0 | 상시 | — |
| [02_cyp2d6_activity_system/](02_cyp2d6_activity_system/) | CYP2D6 활성체계 심판 | $0 | **보류** — 원 질문이 선점됐고 S8까지 돌렸다. 결정 대기 (`../studies-status.md` 3절) | 13개 연구가 같은 기질로 묶이는가 → 통과 |
| [03_pgx_reporting_reusability/](03_pgx_reporting_reusability/) | PK 문헌 유전형 보고 재사용성 | $0 | **진행 중** (S1 통과, S2 작업 중) | 큐레이터가 보고 형식을 바꾸는가 → **통과**: 스키마가 변환을 막는다 |

01(star allele 벤치마크)·04(PEAK 디지타이즈)는 2026-12-15에 `../_archive/`로 옮겼다. 사유는 `../_archive/README.md`.
02의 실제 작업은 워크트리 `.worktrees/cyp2d6-activity-system/`에서 했다 — 이 폴더에는 초기 자료만 남아 있다.

## 각 폴더 구성

| 파일 | 내용 |
|---|---|
| `CONTEXT.md` | 확정된 사실·열린 API·장애물. **세션 시작 시 먼저 읽는다.** 여기 있는 것은 다시 조사하지 않는다 |
| `PLAN.md` | 세션 6개 분할. 세션마다 완료 기준과 죽는 조건 |
| `RESUME.md` | 붙여넣을 이어가기 메시지 + 진행 표 |
| `NOTES.md` | 세션마다 기록 블록 추가 |
| `work/scripts/pkdb.py` | PK-DB 공통 클라이언트 (증분 저장·재시도 내장) |
| `work/{data,results,figs}/` | 산출물 |

## PK-DB 장애물 (02·04를 막았다)

**PK-DB의 관측 PK 값(`outputs`·`timecourses`)이 리스트 API로 나오지 않는다** (2026-12-06 실측).
`resources/pkdb-dump/README.md`에 시도한 것과 남은 경로가 있다.

- **03은 영향 없다** — 보고 형식만 세므로 `groups`만 필요하고 열려 있다.
- 02는 S4(실측 노출 대조)가 막혔고, 04는 S3·S4가 막힌 채 저장소까지 못 찾아 폐기됐다.

## 선별 과정

최종 주제표 [../research-topics.md](../research-topics.md) ·
토대 논문 [../topics/](../topics/) ·
폐기 13건과 사유 [../research-candidates.md](../research-candidates.md) ·
공격 기록 [../resources/lit-sweep/combos/attacks.md](../resources/lit-sweep/combos/attacks.md)
