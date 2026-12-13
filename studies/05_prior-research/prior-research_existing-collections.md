# 혼자 돌려 볼 수 있는 연구를 모아 둔 곳이 이미 있나

2026-12-14. 찾는 것: 코드·자료가 공개돼 있고 개인 자원(내 PC·소액 클라우드)으로 처음부터 끝까지 재현할 수 있다고 **확인되었거나 걸러진** 연구 논문의 목록이나 데이터베이스. 생명·의약 분야 우선.

## 총정리

- **그런 데이터베이스는 못 찾았다**(아래 검색 기록 범위). 특히 "좋은 학술지 + 생의학 + 혼자 재현 가능"을 함께 거른 목록은 없다.
- 가장 가까운 것은 셋이다. ① **Code Ocean Open Science Library**: 실행 가능하다고 검증된 연구 캡슐 수천 개, 무료 계정으로 클라우드에서 바로 실행. 다만 논문 중요도로 거르지 않고 분야가 섞여 있다. ② **재현이 확인된 논문 묶음(벤치마크)**: CORE-Bench 90편, ClaroAI-Bench 35편(NIH 생의학), HeurekaBench 22편(Nature·Cell 단일세포). 작지만 "실제로 돌려서 맞았다"가 확인된 목록이다. ③ **공동체 목록**: ReproHack(저자가 재현해 보라고 내놓은 논문), CODECHECK(독립 재현 인증 60여 건), awesome-reproducible-research.
- 약학 쪽 수확: Haibe-Kains 연구실의 약물유전체·약물반응 논문 약 18편이 Code Ocean 캡슐로 공개돼 있다(PDX 약물유전체, 세포주 약물 감수성 등).
- 결론: 우리 1단계 결과(1등급 9개지 3년 치, 8,039편 자동 등급)와 겹치는 기존 목록은 없다. 위 ①·②는 "이미 재현 확인된 후보"로 우리 목록에 별도 문으로 합치는 편이 낫다[추론: ①은 실행 검증이 끝난 캡슐이고 ②는 재현 결과가 공개돼 있어, 우리 R3 정적 판정보다 강한 근거라는 점에서].

## 1. 실행 검증된 모음

| 이름 | 무엇 | 규모 | 혼자 재현 관점 | 한계 |
|---|---|---|---|---|
| Code Ocean Open Science Library[^b] | 코드·환경·자료를 묶은 "캡슐". 게재 전 실행 검증 | 2022년 3,000개 돌파, 이후 보도자료 4,000개 이상 | 무료 계정으로 클라우드 실행. 무료 시간은 출처마다 다름(월 10시간 등, 현행 미확인) | 학술지 등급·분야로 거른 목록 아님. 슈퍼컴퓨터·장시간 계산은 캡슐에 안 맞음 |
| CORE-Bench (arXiv 2409.11363)[^b] | Code Ocean 캡슐 중 제한된 자원에서 돌아가는 것을 골라 재현 과제화 | 90편, 270과제(CS·사회과학·의학) | 목록 자체가 "작은 자원에서 돌아감"으로 걸러짐 | 생의학 비중 작음 |
| ClaroAI-Bench (bioRxiv 10.64898/2026.05.08.723611)[^b] | NIH 지원 생의학 논문을 에이전트가 자료 찾기→코드→환경→실행→결과 대조 | 35편(유전체·영상·임상/EHR·역학·습식) 중 계산 논문 33편 | Claude Code가 20/33편(60.6%) 재현. 목록·로그 공개(Zenodo 10.5281/zenodo.20071236, HF `kyleaoconnell22/claroai-bench`) | 비동료심사, 표본 작음 |
| HeurekaBench (arXiv 2601.01678)[^b] | Nature·Cell 계열 2024–2025 단일세포 논문의 핵심 결과와 코드를 뽑아 사람이 재실행 검증 | 22편 | 1등급 + 재현 확인 | 단일세포만 |
| CODECHECK 등록부[^b] | 독립 검사자가 그림·표 1개 이상 재현하면 인증서 | 60여 건, CSV 공개 | 재현 확인됨 | 분야 혼합, 규모 작음 |
| ReproHack Hub (reprohack.org)[^b] | 저자가 "코드·자료 공개됨, 재현해 보라"고 올린 논문 + 참가자 재현 점수(0–10) | 현행 수 미확인 | 혼자 하루 안에 시도하는 행사 기준 | 분야 혼합, 점수는 주관 평가 |
| ReScience C[^b] | 재현 시도 자체를 출판하는 학술지. ML Reproducibility Challenge 보고서 포함 | 2022 특별호 45편 등 | 개인 재현 기록 | CS·계산신경 위주, 생의학 목록은 확인 못 함 |

## 2. 사람이 만든 목록

| 이름 | 내용 | 쓸모 |
|---|---|---|
| leipzig/awesome-reproducible-research (GitHub 418★, 2026-12 갱신)[^a] | 재현성 사례 연구, 비공식 재현 시도, "Runnable Papers"(연구실별 실행 가능 논문), 저널·포털 목록 | Runnable Papers의 Haibe-Kains 연구실 약물유전체 캡슐 약 18편이 PGx·약물반응 쪽 바로 쓸 후보 |
| crazyhottommy/papers_to_replicate_figures (GitHub)[^a] | 그림을 다시 그려 볼 만한 최근 논문 9편 + GEO 등 자료 번호 | 개인 목록. 단일세포·후성유전 위주, 자료 접근이 적혀 있음 |
| Galaxy Training Network "How to reproduce published Galaxy analyses"[^b] | 공개 Galaxy 워크플로로 출판 분석 재현하는 튜토리얼. 워크플로는 WorkflowHub에 자동 등록 | 브라우저만으로 재현 가능. 논문 목록으로는 정리돼 있지 않음 |

## 3. 원재료 데이터셋(재현 가능 여부는 안 거름)

| 이름 | 규모 | 비고 |
|---|---|---|
| A Study of Scientific Computational Notebook Quality (arXiv 2603.22726)[^b] | Nature 2024 논문 1,239편 → 저자 자기 저장소 518개 수작업 선별. 노트북 19개 실행 중 2개만 재현 | 우리 1단계와 가장 비슷한 출발점(1등급 + 동반 코드). 목록 공개 여부 미확인 |
| OpenDORS (arXiv 2512.01570, Zenodo 17560612)[^b] | 연구 소프트웨어 134,352개, 저장소 134,154개를 인용 논문과 연결 | 동반/사용 구분 없음 |
| paper-code-graph (Hugging Face)[^a] | 논문 418,755편–저장소, 공식 라벨 | arXiv 중심 |

## 4. 우리 작업에 주는 것

1. 1단계 목록에 **"재현 확인" 문**을 더한다: ClaroAI-Bench·HeurekaBench·CORE-Bench 논문, CODECHECK·ReproHack 항목 중 생의학. 이들은 R4 후보로 바로 넣을 수 있다.
2. **Code Ocean 캡슐을 별도 수집원으로**: 우리 1단계에서 Code Ocean 링크는 15개뿐이었다. 1등급지 논문과 연결된 캡슐을 따로 찾으면 실행 검증된 후보가 늘어난다[모름: 1등급지 3년 치 중 캡슐이 있는 논문 수. Code Ocean 탐색 페이지 수집으로 확인].
3. **PGx 쪽 시작점**: Haibe-Kains 캡슐 묶음. 2단계 F1 PGx 회차의 첫 후보로 둔다.

## 검색 기록

- 2026-12-14, GitHub 검색(`gh search repos`): "awesome reproducible research", "reproducible papers list", "reproducibility challenge reports", "reproduce paper bioinformatics", "awesome computational biology", "replication database", "papers to reproduce", "reprohack", 주제 태그 reproducible-paper·paper-reproduction·reproducibility-study·replication-study·reproducible-science, "reproduce figures paper single-cell", "paper reproduction colab biology", "list of papers with code and data genomics", "reproducibility bioinformatics papers curated". 결과 없는 질의는 4건.
- 같은 날 웹 검색 9건: ReproHack 논문 목록, 랩톱 재현 가능 계산생물학 연구 카탈로그(extended), ReScience·MLRC, Code Ocean 캡슐 규모·무료 사용량(2건), Michael Frank 2026 AI 재현 감사, Galaxy·WorkflowHub, Nature 2024 노트북 연구, ClaroAI-Bench, OpenDORS.
- Undermind 심층 검색(재현성 선행 연구, 2026-12-13 완료, 188편): 위 표의 Kas26·ClaroAI-Bench·OpenDORS가 여기서 나왔다. 원문 질의는 Undermind 무료 사용 한도에 걸려 못 했다.
- 못 본 곳: Kaggle 노트북, Zenodo 커뮤니티, OSF, Hugging Face Spaces, nf-core(파이프라인이지 논문 목록이 아님), Code Ocean 탐색 페이지 실제 목록(로그인 필요 가능).
- awesome-reproducible-research에 "Michael Frank 2026, 79편 Claude Code 감사, 자료·코드 있는 58편 중 31편 완전 재실행"이 실려 있으나 원문은 못 찾았다(미확인).

[^a]: 저장소 README 직접 확인(2026-12-14).
[^b]: 검색 결과 요약 기준, 원문 미확인. 인용 전 대조 필요.
