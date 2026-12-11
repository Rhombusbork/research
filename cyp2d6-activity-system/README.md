# CYP2D6 활성체계 검증 — 문서 모음

이 폴더는 2026-12-11 대화에서 만든 문서를 모아 둔 곳이다.
연구 작업 폴더 자체는 [studies/02_cyp2d6_activity_system/](../studies/02_cyp2d6_activity_system/)이다.

## 한 줄

CYP2D6 유전형을 임상 표현형으로 번역하는 두 체계(CPIC 범주형 활성값, CEPAM 연속 활성백분율)를
PK-DB의 실측 약물 노출로 대조한다.

## 문서

| 문서 | 읽는 순서 | 내용 |
|---|---|---|
| [cyp2d6_explainer.md](cyp2d6_explainer.md) | **먼저** | 사전 지식 없이 읽는 설명. 토대 논문 5편을 발표 순서대로, 왜 다른 유전자로 바꾸지 않는지, 약점까지 |
| [cyp2d6_report.md](cyp2d6_report.md) | 다음 | 같은 내용의 보고서판. 요약·설계·수행 내역·선행연구·진행 상태·한계·다음 작업 |
| [other-gene-survey/README.md](other-gene-survey/README.md) | 참고 | 설계를 다른 약물유전자로 옮길 수 있는지 전수 조사. 원자료와 재현 스크립트 포함 |
| [cyp2d6_s4-route.md](cyp2d6_s4-route.md) | 참고 | PK-DB 관측값 접근 장벽 재진단. **원본은 study 02의 결과 폴더에 있고 여기서는 심볼릭 링크다** (CLAUDE.md 분석 규칙: 결과는 `work/results/<날짜>_<주제>/`에 둔다) |

S4 문서 안의 상대 링크 3개는 원본 위치
`../studies/02_cyp2d6_activity_system/work/results/2026-12-11_s4_route/README.md`에서만 풀린다.
링크를 따라가려면 원본을 열어야 한다.

## 이 대화에서 확정된 것

| 항목 | 결과 |
|---|---|
| 분석 단위 | 연구 13개가 아니라 **유전형 군 70개 / 피험자 790명**(85행). 덱스트로메토르판만 군 50개 / 650명 |
| S4 장벽 | 공식 API는 막혀 있으나 **큐레이션 원본 TSV가 열려 있다**. 적법성 판단이 선행 조건 |
| 다른 유전자 | **이전 가능한 유전자 없음.** CYP2D6이 최선 (상세: `other-gene-survey/`) |
| 선행연구 | 2026년에 세 그룹이 인접 영역 진입. 전부 CYP2C9 쪽. 실측 노출 대조는 아직 없음 |

## 결정 대기

| # | 결정 | 선택지 |
|---|---|---|
| 1 | S4 측정값 수집 방식 | (a) 일괄 수집 (b) PK-DB 운영자 문의 (c) 원 논문 판독 — 권고는 (b)+(c) 동시 |
| 2 | 다음 작업 | S3(두 체계 적용)를 먼저 할지, PK-DB 개인 수준 데이터를 먼저 셀지 |

## 원자료·스크립트 위치

| 내용 | 경로 |
|---|---|
| 다른 유전자 조사 원자료 4종, 스크립트 4종 | `other-gene-survey/` |
| S1·S2 산출물, S4 진단 스크립트, PK-DB 파일 색인 | `../studies/02_cyp2d6_activity_system/work/` |
| PK-DB 유전형 전량 집계 | `../resources/lit-sweep/round2/pkdb_genotype_rows.tsv` |
| 토대 논문 정리 | `../topics/01_cyp2d6_activity_system.md` |
