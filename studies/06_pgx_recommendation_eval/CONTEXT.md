# 확정된 사실 — 임상 권고 층 (방향 B)

작성 2026-12-10. 계획은 [../PROGRAM_pgx_capability.md](../PROGRAM_pgx_capability.md), 훈련 규칙은 [../05_pgx_function_translation/METHOD.md](../05_pgx_function_translation/METHOD.md).

## 재현 대상

Corpas et al. 2026, bioRxiv `10.64898/2026.06.11.731523` (Cell Genomics 심사 중). 상세는 [../../resources/lit-sweep/round2/candidates.md](../../resources/lit-sweep/round2/candidates.md) A1.

| 항목 | 확인값 |
|---|---|
| 코드 | `manuelcorpas/24-AGENTIC-PGX-BENCHMARK` — **274파일, 50.7 MB, MIT, push 2026-10-08, 별 1** (2026-12-10 GitHub API) |
| 들어 있는 것 | `CORRECTIONS.md`, `MANIFEST`, 조건별 지출 기록, 블라인드 채점, `FIGURES-realgenome/` |
| 규모 | CPIC Level A 사례 110개 · 개정판 5조건 × 8모델 × 3반복 = **13,199건** · 초판 LLM 9종 × 44,550회 |
| 비용 (실측) | 전체 **$55.30** |
| 핵심 결론 | 신뢰성은 모델이 아니라 **파이프라인 구조**의 속성. RAG로 가이드라인을 주면 표현형 정확도는 오르는데 **치명 등급 오류가 늘었다**. 검증된 결정 논리를 버전 스킬로 코드 실행하면 매핑이 정확·감사가능·모델 불변이 되고, 오류 전부가 **입력 해석 한 단계**로 몰린다 |
| 저자 명시 공백 | 비정형 입력 · 실제 임상 데이터 · 사람 비교군 · 다기관 일치 |
| 확인된 공백 | 검증 집단이 유럽·라틴아메리카·동아프리카계. **동아시아 없음** |
| 재현성 역설 | 저자 재실행에서 원문·토큰·비용이 동일한 건 **0/3,959** |

## 훈련에 쓰는 이유

이 층에서 내가 빠뜨릴 것이 이미 숫자로 드러나 있다. 모집단 3,278편 측정값([../../resources/ai-genomics-patterns/data/signals_2026-12-10.txt](../../resources/ai-genomics-patterns/data/signals_2026-12-10.txt)):
음성 대조·순열 **1.3%**, 누출·순환 경계 **1.7%**, 단순 기준선 비교 **2.1%**.

## 보조 평가 대상 (B1이 막힐 때)

| 대상 | 게재 | 상태 |
|---|---|---|
| PGxQA | Pac Symp Biocomput 2025, `10.1142/9789819807024_0017` | 피인용 8 |
| 가이드라인 기반 PGx 권고 재현 벤치마크 | Pharmacogenomics J 2025, `10.1038/s41397-025-00383-0` | 피인용 3 |
| PGx 권고 자동 생성 에이전트 | npj Digit Med 2026 | 전문가 평가 **24건**뿐 |

## 주의

- 유전형 → 표현형 **매핑** 구간은 Corpas et al.이 이미 답했다(결정적 코드 실행이 이김). 그 구간을 다시 "발견"하려 하지 않는다. 훈련 대상은 **평가 설계**다.
- LLM 경로의 검증 천장은 외부 정답지다 ([patterns.md](../../resources/ai-genomics-patterns/patterns.md) R1: LLM·에이전트 43편 중 실험 검증 0건). 이 층에서 직교 실측을 기대하지 않는다.

## 실행 요건 (2026-12-10, 저장소 `requirements.txt` 직접 확인)

```
anthropic · openai · requests · numpy · pandas · matplotlib · seaborn · python-docx
```

의존성이 가볍다. **필요한 것은 Anthropic·OpenAI API 키 두 개**다. 원 논문의 8개 모델 패널 중 다른 공급자 모델은 별도 키가 필요할 수 있다 — B1에서 확인한다 [모름].
