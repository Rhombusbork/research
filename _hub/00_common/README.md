# 공통 — 연구 셋에 걸치는 기록

세 연구 중 어느 하나에 속하지 않는 것만 둔다. 한 연구에만 해당하면 그 연구 폴더로 옮긴다.

| 문서 | 내용 |
|---|---|
| [studies-status.md](studies-status.md) | **연구 현황 지도 (2026-12-15).** 착수한 연구 10개가 진행/완료/보류/폐기 중 어디에 있고 다음 수가 무엇인가. 세션 시작 때 먼저 본다 |
| [directions.md](directions.md) | **가능한 방향성 (2026-12-15~).** 주제를 낳는 구조만 한 문서에. 1 표준화된 자료의 재생산, 2 만드는 것 자체가 효용·감각 분야 |
| [direction-1-faers-example.md](direction-1-faers-example.md) | 방향 1 사례: FAERS가 재생산·현장에 쓰이는 경로와 모델링 비판 |
| [research-goals.md](research-goals.md) | **연구 목표와 조건.** 처지, 목표, 제외 조건, 사용자 원문(12-04~) |
| [research-advice.md](research-advice.md) | **연구 방향 조언 (2026-12-14).** 성공 사례 5건 분석, 문제 선택 문헌, 조언 10개 |
| [research-pitfalls.md](research-pitfalls.md) | **실패에서 뽑은 주의 방향 (2026-12-14).** 폐기 후보 25개·철회 69,130건·메타연구 12편, 새 주제 점검표 12문항 |
| [paper-lessons.md](paper-lessons.md) | **논문별 교훈 DB.** 51편(성공·실패·메타연구·선점)의 교훈, 점검표·단계별 색인. 원본 `resources/paper-lessons/` |
| [research-process-summary.md](research-process-summary.md) | **교수님 보고용 과정 요약.** Claude Code 활용 방식과 연구 시도별 판정 (2026-12-12) |
| [critique-log.md](critique-log.md) | 비판 요청 기록. CLAUDE.md가 저장소 전체에 요구하는 로그 |
| [next-study-candidates.md](next-study-candidates.md) | **다음 연구 후보 선별 (2026-12-12).** 후보 14개에 관문 A·B를 걸어 1개만 남겼다. CPIC 답지의 과거판 전체가 공개돼 있다는 발견과, 처방 지시 드리프트 11.54%의 원인 분해 |
| [label-lag-gate.md](label-lag-gate.md) | **E2 관문 A 판정 (2026-12-12).** CPIC→FDA 라벨 반영 지연. 미달·폐기. 미국 브랜드 라벨의 PGx 문구가 10~19년간 사실상 불변이라 잴 지연이 없다 |
| [research-candidates.md](research-candidates.md) | 폐기된 후보 11개와 폐기 사유. 같은 후보를 다시 내지 않기 위한 것 |
| [research-topics.md](research-topics.md) | 주제 공격 결과 표. 세 연구가 전부 여기서 갈라져 나왔다 |
| [prior-art-first.md](prior-art-first.md) | **주제를 고르기 전에 돌리는 선행연구 조회 절차.** pgx-audit이 9회차를 쓰고 남긴 것 |
| [connections.md](connections.md) | MCP 서버·플러그인 설정 |
| [research-code-archive.md](research-code-archive.md) | 유전자 관련 연구 전체의 분석 코드 109개(14,215줄)를 한 문서에. 각 코드가 하는 일을 영어 한 줄로 메모. `build_code_archive.py`로 다시 만든다 |
| [resources-jeju-univ.md](resources-jeju-univ.md) | 제주대 Claude 혜택·도서관 전자자원 97건, Anthropic 연구자 프로그램 (2026-12-11) |
| [debate-procedure/](debate-procedure/) | `evidence-debate` 스킬. 세 연구 모두 이 절차로 공격받았다 |

보관만 하는 것(수정하지 않음): 저장소 루트의 `공부법_전체.md`, `bioinformatics/`,
`pharmacometrics_1h/`, `principles/`, `templates/`, `reading/`.

## 연구별 브랜치와 작업 폴더

커밋은 **각 워크트리 안에서** 한다. 이 최상위 폴더(`study/free-topics`)에는 공통 문서와 `_hub/`만 둔다.

| `_hub` 입구 | 브랜치 | 작업 폴더 |
|---|---|---|
| `cyp2d6-activity-system/` | `study/cyp2d6-activity-system` | `.worktrees/cyp2d6-activity-system/` |
| ~~`pgx-answer-key-audit/`~~ **입구 제거(2026-12-15)** → `_archive/pgx-audit.md` | `study/pgx-answer-key-audit` | `.worktrees/pgx-answer-key-audit/` — **종료(2026-12-12).** 워크트리는 지우지 않는다(아래 두 링크가 그 안을 가리킨다). 그 뒤 후보 선별 2회차를 이 워크트리의 `studies/00_debates`에서 돌렸다 |
| `iei-structure-variant/` | `study/iei-structure-variant` | `.worktrees/iei-structure-variant/` |
| `cpic-answer-key-drift/` | `study/cpic-answer-key-drift` | `.worktrees/cpic-answer-key-drift/` — 2026-12-13 시작 |
| `pgx-reporting/` | `study/free-topics` (최상위 체크아웃) | `studies/03_pgx_reporting_reusability/` — 주제 03. S2까지 완료(2026-12-15) |
| `prior-research/` | `study/prior-research` | `.worktrees/prior-research/` — 선행연구 탐색(좋은 논문이 쓴 GitHub 저장소 수집). 2026-12-13 시작, 계획만 있음 |

앞의 세 브랜치는 `5d5ba91`에서 함께 갈라졌다. **그 이전 커밋에는 세 연구의 파일이 섞여 있고**
(`aa85fab`·`4cc8b19`·`73ec25b`), 소급 분리는 하지 않았다. 분리되는 것은 **앞으로의 커밋**이다.
따라서 각 워크트리에는 지금도 다른 연구의 파일이 보인다. 자기 폴더만 고치면 된다.

```bash
git worktree list                      # 현황
cd .worktrees/<이름> && git commit ...  # 작업은 여기서
```
