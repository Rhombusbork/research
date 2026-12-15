# 폐기 보관소 — 평소에 참고하지 않는다

끝났거나 막혀서 **더 밀지 않기로 한 연구**를 모은다. 2026-12-15 개설.

## 이 폴더의 규칙

- `_hub/`에 링크를 걸지 않는다. 사용자의 창에 보이지 않는다 (`docs/placement.md` "archive only → no link").
- **세션을 시작할 때 읽지 않는다.** 여기를 여는 경우는 둘뿐이다.
  1. 같은 주제가 새 후보로 다시 올라왔을 때 — 왜 죽었는지 확인하려고
  2. 살아남은 자산(코드·자료·절차)을 다른 연구에서 가져다 쓸 때
- 여기 있는 문서는 **고치지 않는다.** 판정 당시의 기록이다.
- 폐기 **후보**(연구로 승격되기 전에 죽은 주제)는 여기가 아니라
  `research-candidates.md`·`_hub/00_common/next-study-candidates.md`에 있다. 이 폴더는 **착수한 연구**만 받는다.

## 보관 목록

| 연구 | 폐기일 | 사유 | 원본 위치 |
|---|---|---|---|
| **01 star allele 호출기 벤치마크** | 2026-12-06 이전 (보류) | 배제 이유(indel 정규화)가 원 논문에 이미 적혀 있었다 — 측정할 빈 칸이 없다 (`research-topics.md` 31행) | `_archive/01_pgx_starallele_benchmark/` (빈 뼈대만. 도구 조사 본체는 브랜치 `study/ai-genomics-tools` = `study/pgx-starallele-benchmark`, 최종 2026-11-30) |
| **04 PEAK 디지타이즈 검증** | 2026-12-06 (S1 중단) | PEAK 저장소를 찾지 못했다. bioRxiv 전문 403(Cloudflare), Europe PMC 비OA, GitHub·Zenodo 검색 0건 → 재현 자체가 불가 | `_archive/04_peak_digitization/` (판정문 `work/results/s1_reproduce.md`) |
| **pgx-audit 약물유전자 답지 감사** | 2026-12-12 (8차 종료, 9차 재확인) | 후보 A~G 전부 닫힘. 감사의 **논지 자체**를 Hajto 2026(PMID 41803106)이 선점 — 정답지 3층으로 예측기 10종을 평가하고 순환까지 설계로 막았다. 겨눈 결함 대부분은 CPIC가 먼저 출판 | 브랜치 `study/pgx-answer-key-audit`, 워크트리 `.worktrees/pgx-answer-key-audit/studies/00_debates/` (`pgx-audit.md` 참조) |
| **ai-genomics-patterns 구조 지도** | 2026-12-10 | 같은 모집단·같은 축의 scoping review를 Frontiers가 5개월 앞서 5배 규모로 냈다 | 브랜치 `study/ai-genomics-patterns`, `resources/ai-genomics-patterns/` (`ai-genomics-patterns.md` 참조) |

## 대체된 계획 브랜치 (워크트리 없음, 손대지 않는다)

`study/cyp2d6-activity`·`study/pgx-reporting`·`study/peak-digitization` (셋 다 2026-12-06): 주제 02·03·04의 **초기 계획만** 담긴 브랜치.
실제 작업은 `study/free-topics`와 각 워크트리로 옮겨갔다. 지우지 않고 두되 체크아웃하지 않는다.

`study/pharmacometrics-1h`·`study/pharmacometrics-links`·`meta/workflow`: 학습 모드 시절의 것. 저장소 루트의
`pharmacometrics_1h/`·`principles/`·`templates/`와 같은 성격이다.
