# ai-genomics-patterns — 유전체 × AI 연구의 구조 지도 (폐기, 2026-12-10)

브랜치 `study/ai-genomics-patterns`, 워크트리 `.worktrees/ai-genomics-patterns/`, 자료 `resources/ai-genomics-patterns/`.

## 왜 죽었나

모집단을 정의하고 무작위 표본을 전부 판독해 설계 축으로 코딩하는 **scoping review**였는데,
같은 모집단·같은 축의 리뷰를 **Frontiers가 5개월 앞서, 5배 규모로** 냈다
(판정 커밋 `c10395d` "Prior art for the genre", `resources/ai-genomics-patterns/patterns.md` 5절).
산출물이 분류표인 연구는 규모에서 지면 남는 것이 없다.

## 살아남은 것

| 자산 | 어디 | 상태 |
|---|---|---|
| **시작할 세 방향** (방향마다 모델 논문 + 첫 관문) | `resources/ai-genomics-patterns/directions.md` | **살아 있는 후보.** 1번(G3 2026 약물유전자 DMS 4,421 CYP2C9 + 2,844 NUDT15, MaveDB 공개, 원저자가 CPIC/PharmVar 대조를 제안만 하고 안 했다)은 `pgx-function-translation`이 이어받았다 |
| 구조 지도 `patterns.md` + 코딩 자료 | 같은 폴더 | 측정은 끝났고 출판 가치는 없다. 패턴 분포는 주제 고를 때 참고용 |
| 절차 7단계 (corpus → sample → 판독 → analyze → signals → slice → exemplars) | `resources/ai-genomics-patterns/README.md` | 재사용 가능. `prior-research`가 비슷한 모양으로 돌렸다 |

**교훈 한 줄:** 산출물이 분류표면 규모 큰 리뷰에 진다. 수치나 규범을 내는 설계로 바꿔야 한다
(`directions.md` 기준 4번이 이 교훈이다).
