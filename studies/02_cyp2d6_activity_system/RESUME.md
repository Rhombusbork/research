# 이어가기 — 주제 02. CYP2D6 활성체계 심판

새 세션에서 아래를 그대로 붙여넣는다.

---

```
워크트리 .worktrees/cyp2d6-activity-system (브랜치 study/cyp2d6-activity-system) 에서 작업하고,
studies/02_cyp2d6_activity_system/CONTEXT.md, PLAN.md, NOTES.md 를 먼저 읽어.
진행 표에서 다음 세션을 찾아 그 세션만 끝까지 수행하고, 끝나면 NOTES.md에 기록 블록을 추가하고, 진행 표를 갱신해.
내 폴더 밖의 파일은 건드리지 마. 커밋은 내가 할게.

배경이 필요하면 topics/01_cyp2d6_activity_system.md 를 읽어.
근거 꼬리표는 항상 붙이고, 비판은 내가 요청할 때만 해.
```

---

## 진행 표

| 세션 | 내용 | 상태 | 산출물 | 판정 |
|---|---|---|---|---|
| S1 | 13개 연구 비교 가능성 (생사 판정) | **완료** | `work/results/s1_13studies.tsv`, `s1_verdict.md` | **통과** — 덱스트로메토르판 7개. 단 13개 전부 `licence: closed`로 PK 값 미공개 |
| S2 | 활성표 디지털화 (CEPAM APA + CPIC AV) | **완료** | `work/data/activity_tables.tsv`, `s2_tables.md` | **완료.** CPIC API가 디플로타입 16,836행을 완성품으로 줬다. 최대 불일치는 ***2 −35.8%p** |
| S3 | 두 체계 적용, 재분류율 | **완료** | `work/results/2026-12-11_s3_reclassification/` | 피험자 22.5% 재분류, **전부 하향**. 단 157명 중 141명이 경계 ±0.10 안 → 실질 차이 판정은 S4로 |
| S4 | 실측 노출 대조 | **다음 (수집 진행 중)** | `work/results/s4_exposure.tsv` | 사용자 승인으로 PK-DB 원본 150개 일괄 수집. 먼저 판정할 것: `*1/*10`(128명, 차이 0.018), 복제 4행 |
| S5 | 인구집단 축 | 대기 | `work/results/s5_population.tsv` | — |
| S6 | 쓰기 | 대기 | `work/results/draft.md` | — |

## 다음 세션이 알아야 할 것

**S4가 이 연구의 승부처다.** S3이 두 체계가 갈릴 수 있는 지점을 둘로 좁혔고
(`*1/*10` 128명 · 복제 4행), 실측 노출만이 어느 쪽이 맞는지 판정한다.
수집 스크립트는 `work/scripts/fetch_pkdb_datafiles.py`, 받은 파일은 `work/data/pkdb_datafiles/`
(licence=closed라 커밋하지 않는다. 목록·체크섬은 `work/results/2026-12-11_s4_fetch/manifest.tsv`).
서버가 48KB 즈음에서 응답을 끊으므로 Range 이어받기가 필수다.

이미 확인된 사실 (다시 조사하지 않는다):
- PK-DB에 `cyp2d6 genotype`(실제 디플로타입)이 **85행 / 연구 13개**. `cyp2d6 phenotype`(em/pm/um 범주)은 137행 / 31연구인데 **활성 계산 입력이 못 된다**
- 확인된 디플로타입 보유 연구 3건: Molanaei2010(*1/*4,*1/*1,*4/*4) · Tseng1996(*1/*1,*1/*10,*10/*10) · Wu2014(*1/*1,*1/*10,*10/*10)
- CEPAM APA 대 CPIC AV: *9 52.1%대0.25 · *10 23.2%대0.25 · *41 16.2%대0.25 · *17 29.4%대0.5 · *7 16.2%대**0** · 복제 추가는 첫 복제의 **68%**
- 타목시펜은 PK-DB에 **없다** → APA를 다른 기질에 적용하는 것이 비순환인 이유
- 조건 ③은 하향됐다: 활성값 재배정 제안 논문이 **139편** 있다. 이것은 발견이 아니라 재현·확장이다

## 폴더 구성

| 파일 | 내용 |
|---|---|
| `CONTEXT.md` | **먼저 읽는다.** 확정된 사실·열린 API·장애물. 여기 있는 것은 다시 조사하지 않는다 |
| `PLAN.md` | 세션 6개 분할. 완료 기준과 죽는 조건 |
| `RESUME.md` | 이 파일. 이어가기 메시지와 진행 표 |
| `NOTES.md` | 세션마다 기록 블록을 추가한다 |
| `work/scripts/pkdb.py` | PK-DB 공통 클라이언트. 증분 저장·재시도 내장. `python3 -I work/scripts/pkdb.py`로 자기점검 |
| `work/{data,results,figs}/` | 산출물 |

## 세 주제는 같은 브랜치(`study/free-topics`)에 있다

| 폴더 | 주제 |
|---|---|
| `studies/02_cyp2d6_activity_system/` | CYP2D6 활성체계 심판 |
| `studies/03_pgx_reporting_reusability/` | PK 문헌 유전형 보고 재사용성 |
| `studies/04_peak_digitization/` | PEAK 디지타이즈 검증 |

**자기 폴더 밖은 건드리지 않는다.** 세 세션이 병렬로 돌 수 있다.
