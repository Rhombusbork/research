# 주제 문서

살아남은 5개 주제의 토대 논문과 실행 계획. 선별 과정은 [../research-topics.md](../research-topics.md),
공격 기록은 [../resources/lit-sweep/combos/attacks.md](../resources/lit-sweep/combos/attacks.md)에 있다.

| # | 주제 | 비용 | n | 조건 통과 | 첫 관문 |
|---|---|---|---|---|---|
| [01](01_cyp2d6_activity_system.md) | CYP2D6 활성체계 심판 (CPIC AV 대 CEPAM APA) | $0 | 연구 13개 | 6/8 (③⑦ 실패) | 13개 연구가 같은 기질로 묶이는가 (5개 미만이면 폐기) |
| [02](02_pgx_reporting_reusability.md) | PK 문헌의 유전형 보고 재사용성 | $0 | 85연구 / 11,059명 | 6/8 | PK-DB 큐레이터가 보고 형식을 변환하는가 |
| [03](03_peak_digitization_validation.md) | PEAK 디지타이즈 검증과 파라미터 전파 | $0 | 물질 81종 | 7/8 (③ 부분) | PEAK 재현 가능한가 |
| [04](04_rag_lethal_error_replication.md) | "RAG가 치명 오류를 늘린다" 독립 재현 | **$27** | 사례 110 × 모델 8 | **8/8** | 저장소가 도는가 |
| [05](05_model_generation_replication.md) | 모델 세대 교체 후 결론 유지 | **$55** | 평가 13,199 | 7/8 (⑧ 역설) | 원 패널 8개 중 몇 개가 아직 접근 가능한가 |

## 조건

① 서로 다른 답 · ② 정답지 · ③ 아무도 안 함 · ④ 실행 가능 · ⑤ 빈 이유 미설명 ·
⑥ 비순환 · ⑦ 모집단 충분 · ⑧ 재현성

## 공통된 성격

다섯 개 모두 **"발견"이 아니다.** 탐색적 분석(01), 자원 기술(02), 도구 검증(03),
주장 재현(04), 세대 안정성 검증(05)이다.
단독 후보 11개와 조합 질문 9개를 공격한 결과 **기여 규모가 큰 것은 전부 죽고 작은 것만 남았다.**

## 공유 자산

| 자원 | 위치 |
|---|---|
| PK-DB 유전형 전량 집계 (476행 / 85연구 / 11,059명) | [pkdb_genotype_rows.tsv](../resources/lit-sweep/round2/pkdb_genotype_rows.tsv) |
| PK-DB 물질 통계 (800종 / output 132,170) | [pkdb_substances_2026-12-05.tsv](../resources/lit-sweep/combos/pkdb_substances_2026-12-05.tsv) |
| 데이터 소스 접근성 실측 (약 60곳) | [db_access_2026-12-05.md](../resources/lit-sweep/round1/db_access_2026-12-05.md) |
| 후보 논문 30건 목록 | [candidates.md](../resources/lit-sweep/round2/candidates.md) |
| 폐기 13건과 사유 | [research-candidates.md](../research-candidates.md) |
