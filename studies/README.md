# 연구 작업

| 폴더 | 주제 | 비용 | 상태 | 첫 관문 |
|---|---|---|---|---|
| [01_pgx_starallele_benchmark/](01_pgx_starallele_benchmark/) | star allele 호출기 벤치마크 | $0 | 보류 (후보 검증 단계에서 멈춤) | — |
| [02_cyp2d6_activity_system/](02_cyp2d6_activity_system/) | CYP2D6 활성체계 심판 | $0 | **S1 대기** | 13개 연구가 같은 기질로 묶이는가 (5개 미만 → 폐기) |
| [03_pgx_reporting_reusability/](03_pgx_reporting_reusability/) | PK 문헌 유전형 보고 재사용성 | $0 | **S1 대기** | 큐레이터가 보고 형식을 바꾸는가 (10건 중 3건 이상 → 주제 변경) |
| [04_peak_digitization/](04_peak_digitization/) | PEAK 디지타이즈 검증 | **미확정** (PEAK가 LLM 사용) | **S1 대기** | PEAK 저장소를 찾아 재현 (217건 대비 절반 미만 → 중단) |

02·03·04는 브랜치 `study/free-topics`에 함께 있다. **세 세션을 병렬로 돌릴 수 있다** — 각자 자기 폴더만 쓴다.

## 각 폴더 구성

| 파일 | 내용 |
|---|---|
| `CONTEXT.md` | 확정된 사실·열린 API·장애물. **세션 시작 시 먼저 읽는다.** 여기 있는 것은 다시 조사하지 않는다 |
| `PLAN.md` | 세션 6개 분할. 세션마다 완료 기준과 죽는 조건 |
| `RESUME.md` | 붙여넣을 이어가기 메시지 + 진행 표 |
| `NOTES.md` | 세션마다 기록 블록 추가 |
| `work/scripts/pkdb.py` | PK-DB 공통 클라이언트 (증분 저장·재시도 내장) |
| `work/{data,results,figs}/` | 산출물 |

## 세 주제의 공통 장애물

**PK-DB의 관측 PK 값(`outputs`·`timecourses`)이 리스트 API로 나오지 않는다** (2026-12-06 실측).
`resources/pkdb-dump/README.md`에 시도한 것과 남은 경로가 있다.

- 02번: S4(실측 노출 대조)가 막힌다 → S1에서 미리 진단한다
- 04번: S3·S4가 막힌다 → S1에서 미리 진단한다
- 03번: **영향 없다** (보고 형식만 세므로 `groups`만 필요하고 열려 있다)

## 선별 과정

최종 주제표 [../research-topics.md](../research-topics.md) ·
토대 논문 [../topics/](../topics/) ·
폐기 13건과 사유 [../research-candidates.md](../research-candidates.md) ·
공격 기록 [../resources/lit-sweep/combos/attacks.md](../resources/lit-sweep/combos/attacks.md)
