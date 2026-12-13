# 연결 목록 (MCP·플러그인)

설정 파일: [.mcp.json](.mcp.json) (MCP), [.claude/settings.json](.claude/settings.json) (플러그인). research 폴더에서만 켜진다.
처음 쓸 때 `/mcp`에서 승인. 계정이 필요한 것은 첫 호출 때 로그인 창이 뜬다.

## MCP 서버
| 이름 | 용도 | 계정 | 운영 |
|---|---|---|---|
| pubmed | 의학·생명과학 문헌 검색 | 불필요 | Anthropic |
| chembl | 화합물·표적·생리활성 데이터 | 불필요 | Anthropic |
| clinical-trials | ClinicalTrials.gov 임상시험 | 불필요 | Anthropic |
| biorxiv | bioRxiv/medRxiv 프리프린트 | 불필요 | Anthropic |
| opentargets | 표적-질병 연관 근거 | 불필요 | Open Targets |
| consensus | 논문 근거 종합 검색 | 무료 계정 | Consensus |
| wiley-scholar | Wiley 학술지 본문 접근 | 무료 계정 | Wiley Scholar Gateway |
| synapse | Sage 연구 데이터 저장소 | 무료 계정 | Sage Bionetworks |
| biorender | 과학 일러스트 | 무료 계정 | BioRender |
| owkin | 병리·임상 AI 데이터 | 계정 | Owkin |
| playwright | 헤드리스 브라우저 (기존) | 불필요 | 로컬 |

주소 출처: anthropics/knowledge-work-plugins `bio-research/.mcp.json` (2026-12-11 확인).

## 플러그인
| 이름 | 종류 | 용도 |
|---|---|---|
| scientific-problem-selection@life-sciences | 스킬 | 연구 주제 선정 |

## 넣지 않은 것
- Benchling: 기업용, 서버 주소가 공개되지 않음.
- scRNA·nextflow·allotrope 스킬: 현재 연구 주제와 무관. 마켓플레이스에서도 제거됨.
- UniProt, Ensembl, gnomAD: 공식 MCP 없음 → 공개 REST API를 스크립트로 호출 (CLAUDE.md 분석 규칙).

## 관리
- 추가: `claude mcp add --transport http --scope project <이름> <URL>` 후 이 표에 한 줄.
- 제거: `claude mcp remove <이름> --scope project`.
- 상태: `claude mcp list`.

## 서브에이전트 (2026-12-13 사용자 지시로 차단)
- Agent/Task 도구는 `~/.claude/hooks/block-agents.py`(PreToolUse 훅, `~/.claude/settings.json`에 등록)가
  **모든 폴더에서** 막는다. 사용량 절감 목적.
- 유일한 예외는 `web-fetch`다. 이 환경에는 WebFetch 도구가 없어서, 막으면 논문·웹 페이지를 읽을 수 없다.
- 완전 차단: 그 파일의 `ALLOW`를 `set()`으로. 해제: 훅 등록을 `~/.claude/settings.json`에서 지운다.
- 되돌릴 설정 백업: `~/.claude/settings.json.bak-agents`.

## 도구를 보수적으로 부르는 설정 (2026-12-13)
- MCP 도구는 **이름만** 세션에 올라오고 스키마는 호출 직전에 받는다(ToolSearch). 그래서 서버를 많이 꽂아도
  변동비는 작지만, 각 서버의 **지침문은 세션마다 통째로** 들어온다.
- 쓰지 않는 서버는 `~/.claude/settings.json`의 `disabledMcpjsonServers`로 끈다.
  현재 끈 것: `biorender`(그림 생성, 안 씀), `synapse`(안 씀), `owkin`(인증 안 됨 → 호출 불가).
  `.mcp.json`은 그대로 둔다 — 목록이 기록으로 남고, 이름 한 줄만 지우면 다시 켜진다.
- **2026-12-13 사용자 요청으로 나머지 8개도 모두 기본으로 끔**: `pubmed`, `consensus`, `biorxiv`, `chembl`, `clinical-trials`, `opentargets`, `wiley-scholar`, `playwright`.
  지침문이 세션마다 들어오는 것을 막기 위해서다. 필요할 때 채팅의 `/mcp`에서 그 서버만 켠다.
  자주 켤 것: `playwright`(API 없는 웹 UI 출처 — FDA Safety Labeling Changes 등), `consensus`·`wiley-scholar`(본문 접근).
  문헌 검색 기본은 `WebSearch`와 PubMed E-utilities REST 스크립트다.
  되돌리기: `~/.claude/settings.json`의 `disabledMcpjsonServers`에서 이름을 지운다.
- 끄지 못한 것: 계정에 동기화된 스킬 묶음(`zizi-skills` 45개 등)은 로컬 설정으로 끌 수 없다.
  claude.ai 쪽 플러그인 설정에서 빼야 한다. 세션당 1만 토큰 안팎을 차지한다 [추론: SKILL.md description 길이 합산].
