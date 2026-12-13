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
