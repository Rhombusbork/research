# 연구 현황 지도 (2026-12-15)

착수한 연구 10개가 지금 어디에 있는가. **새 세션은 이 표를 먼저 본다.**
폐기된 것은 여기 요약만 두고 본체는 `_archive/README.md`에 있다 — 평소에 열지 않는다.

## 1. 진행 중 — 다음 수가 정해져 있다

| 연구 | 어디까지 | 다음 수 | 들어가는 곳 |
|---|---|---|---|
| **iei** 구조기반 변이해석 | **원고 초안 v0.1 (12-15).** 3단계 대신 원고화로 정함(R8: OR ≥ 2.08 0/2,000). H1 OR 1.391, 짧은 보고 형식, 그림 1, 참고문헌 20개 Crossref 대조. S10은 9개 중 1개만 복원(EBI 접속 문제, 로컬 재실행 중) | S10 결과를 원고 4.3절에 반영(Claude). **지도 연구자 찾기(사용자)** → 투고처·영문화 | `.worktrees/iei-structure-variant/iei-structure-variant/` · 원고 `iei_manuscript.md` |
| **prior-research** 선행연구 탐색 | 초록 360편 판독 완료 (12-15). 방향 6개별 후보, 상위 29개 저장소 확인 | 고른 후보의 **선행 점유 확인** (`prior-art-first.md` 4축). 본문은 아직 안 읽었다 | `.worktrees/prior-research/studies/05_prior-research/` |
| **pgx-reporting** (주제 03) PK 문헌 유전형 보고 재사용성 | **S2 완료 (12-15).** 476행 등급 부여: A 199 · B 200 · C 16 · D 61. 보고 형식은 연구가 아니라 **유전자**가 정한다(CYP 100% star, 수송체 100% 변이 수준, SLCO1B1만 28 대 30으로 쪼개짐). 축 셋 중 둘 폐기(`source` 비노출, 코멘트 8개) | S3 분모 확정 — 유전자마다 다른 기능 체계를 쓴다. 10건 원문 대조는 `study_descriptions.tsv`(서술문 192개)로 전문 없이 가능 | `studies/03_pgx_reporting_reusability/` · 입구 `_hub/pgx-reporting/` |

## 2. 결론이 고정됨 — 더 재지 않는다

| 연구 | 결론 | 남은 것 |
|---|---|---|
| **cpic-drift** CPIC 답지 버전 드리프트 | 환자 처방에 닿는 드리프트는 **2023-04-12 SSRI 개정 하나**에 거의 전부 들어 있다. 나머지 약물의 등급 변경은 어떤 집단에서도 환자 4% 이하 (12-14, 키 결함 5건 수정 후 재계산) | 정리 문서 4종 완비. 외부로 낼지 여부만 남았다 |

## 3. 보류 — 결정이 있어야 움직인다 (애매한 것들)

| 연구 | 왜 애매한가 | 되살리거나 닫으려면 |
|---|---|---|
| **cyp2d6** 활성체계 검증 | **원래 질문은 선점됐다** (선행 7건, 특히 Abduljalil 2010이 같은 기질·같은 대립유전자를 popPK로 정량). 그런데 대신 돌린 S8이 결과를 냈다 — 활성표를 바꾸면 환자 2.5~46.2%가 재분류되고 **표 선택이 집단 간 순서를 뒤집는다**(CEPAM에서 최고인 East Asian이 다른 표 다섯에서는 최저) | 둘 중 하나를 고른다. ① S8 결과를 본 결과로 삼아 "표 선택의 임상 전파" 연구로 **주제를 바꿔 원고화** ② S1~S8을 설계 감사 기록으로 **봉인하고 종료**. 보고서 §7.2가 두 선택지를 이미 적어 뒀다 |
| **pgx-function-translation** 기능 번역 | 사용자가 직접 설계를 쓰는 **학습형 프로그램**이다. Claude가 먼저 수치를 보여 주면 안 된다(RESUME 규칙). 입력 선취(MaveDB 점수·AlphaMissense 조각)는 12-14에 Actions에 걸어 뒀다 | **사용자가 B1 S0을 해야 한다** — CYP2C9 논문 초록 첫 두 문장만 읽고 설계를 쓴다. 그 전에는 Claude가 진행할 수 없다. Actions 결과만 확인해 두면 된다 |
| **prior-analysis** 선행연구 분석 | 12-15에 원고 틀만 만들었다. **주제가 아직 후보 상태** — 위 `prior-research`의 선행 점유 확인 결과에 달려 있다 | `prior-research`의 다음 수가 끝나야 주제가 정해진다. 그 전까지는 원고의 사용자 칸을 비워 둔다 |

## 4. 폐기 — `_archive/`로 옮겼다 (2026-12-15)

`_hub/`에서 입구를 뺐다. 같은 주제가 다시 올라오거나 자산을 꺼내 쓸 때만 연다.

| 연구 | 사유 한 줄 |
|---|---|
| 01 star allele 호출기 벤치마크 | 배제 이유(indel 정규화)가 원 논문에 이미 적혀 있었다 |
| 04 PEAK 디지타이즈 검증 | 저장소를 못 찾아 재현 불가 (bioRxiv 전문 403, GitHub·Zenodo 0건) |
| pgx-audit 답지 감사 | 논지를 Hajto 2026(PMID 41803106)이 선점. 후보 A~G 전멸 |
| ai-genomics-patterns 구조 지도 | 같은 scoping review를 Frontiers가 5개월 앞서 5배 규모로 냈다 |

**죽은 연구가 남긴 자산은 살아 있다**: `prior-art-first.md`(pgx-audit), `evidence_query.py`,
후보 선별 문서 2종, `resources/ai-genomics-patterns/directions.md`. 목록은 `_archive/pgx-audit.md`·`_archive/ai-genomics-patterns.md`.
