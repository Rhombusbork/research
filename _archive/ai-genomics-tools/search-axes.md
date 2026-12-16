# 도구 탐색 축 목록

- 작성: 2026-11-29 · 갱신: 2026-11-30 (9회차) · 쓰는 법: 회차마다 축 하나를 골라 "도구 탐색 N회차: <축 번호와 이름>"으로 요청한다.
- 원칙: **한 회차 = 한 축 = 한 경로.** 넓게 찾기는 검색을 넓히는 것이 아니라 들어가는 문을 바꾸는 것이다.
- 모든 회차는 끝에 [출판 근거 평가 절차](tools-detailed.md#출판-근거-평가-절차)를 새 후보에 적용한다.

## 1. 경로를 바꾸는 축 (어디서 찾나)

검색엔진 하나로는 같은 상위 결과만 돈다. 들어가는 문 자체를 바꾼다.

| # | 축 | 방법 | 이 문으로만 보이는 것 |
| --- | --- | --- | --- |
| 1-1 | 큐레이션 목록 교차 | awesome 목록 3~5개를 합쳐 한 곳에만 있는 항목 찾기 | 목록 하나의 사각지대 (1회차는 GoekeLab 하나에 의존) |
| 1-2 | 논문 인용 역추적 ✅3회차 | BixBench, Biomni, Paper2Agent, SkillsBench를 **인용한** 논문 목록 (OpenAlex, Semantic Scholar) — `scripts/citers.py` | 논문으로만 나온 에이전트 (GitHub 목록에 없음) |
| 1-3 | 논문 본문 검색 | Europe PMC 전문에서 "LLM agent" AND (GWAS OR scRNA-seq) | 도구 이름을 모를 때의 실사용 사례 |
| 1-4 | 학회 프로그램 | NeurIPS/ICML AI4Science, ISMB, RECOMB, ICLR 워크숍 채택 논문 | 아직 학술지에 안 나온 최신 시스템 |
| 1-5 | 공식 레지스트리 | BioContextAI registry, MCP 공식 registry, Agent Skills 마켓플레이스, Smithery | 등재 기준을 통과한 MCP·스킬 |
| 1-6 | 기업·연구소 공개물 | Anthropic, OpenAI, DeepMind, FutureHouse/Edison, Arc Institute, CZI, Broad, Genentech | 대형 주체의 공식 도구와 벤치마크 |
| 1-7 | GitHub 주제·의존성 | topic 태그(bioinformatics + mcp/agent), 핵심 라이브러리를 import하는 저장소 | 별은 적지만 실제 쓰이는 도구 |
| 1-8 | 비영어권 | 중국(BioMaster, 상하이 AI Lab), 한국(국내 생물정보 커뮤니티, 기업), 일본 | 영어 검색에 안 잡히는 도구 |
| 1-9 | 패키지 저장소 | PyPI, Bioconductor, CRAN, bioconda에서 llm/agent/mcp 키워드 | 논문 부속 도구 (MRAgent처럼 PyPI에만 있는 것) |

## 2. 증거를 바꾸는 축 (어떻게 평가하나)

| # | 축 | 방법 | 얻는 것 |
| --- | --- | --- | --- |
| 2-1 | 출판 근거 집계 | `scripts/evidence.py`로 언급 수·프리프린트 비율·피인용 측정 | 규모와 성숙도 (절차 E1~E4) |
| 2-2 | 사용 유형 판독 | 언급 논문 10편 표본을 읽고 사용/비교/언급만/자기팀 분류 | **독립 사용률** (절차 E5) |
| 2-3 | 독립 비판 수집 | "outperformed by simple baseline", "fails", 경쟁 시스템의 비교 실험 | 반증 (절차 E7) |
| 2-4 | 실패 사례 | 각 저장소 GitHub Issues에서 wrong result, hallucination, reproducib | 현장의 실제 고장 패턴 |
| 2-5 | 현직자 의견 | Reddit r/bioinformatics, Biostars, X, Bluesky, 블로그, 학회 발표 | 기사에 안 나오는 사용감 |
| 2-6 | 기사·논평 | Nature/Science 뉴스, GenomeWeb, STAT, Retraction Watch | 과장과 반론의 지형 |
| 2-7 | 직접 설치 시험 | 후보 2~3개에 같은 과제를 주고 결과와 시간·비용 비교 | **내 손으로 얻은 근거** (최고 등급) |
| 2-8 | 재현 시험 | 도구가 낸 논문 결과 하나를 다시 돌려서 같은 값이 나오는지 | 재현성 직접 확인 |
| 2-9 | **기반 모델 비교** (3회차 신설, ✅4회차 문헌 정리 · 실행은 2-7에서) | 같은 과제(예: BaisBench 일부, 내 MR 과제)를 모델 2~3개로 돌려 비교 | 성능을 가장 크게 정하는 변수 (추론 능력 41.4%, 과제 범위 30.1%, 구조 1.5%) |
| 2-10 | **스킬 전후 비교** (3회차 신설) | 스킬 하나를 넣고 빼고 같은 과제를 각각 여러 번 실행, 차이를 검정 | 그 스킬이 이로운지·무효인지·해로운지 (SWE-Skills-Bench 방식) |
| 2-11 | 본문 문장 판독 (3회차 신설) | `scripts/context.py`로 언급 문장을 뽑아 U/B/R/S/X 분류 | E5를 초록이 아니라 본문으로 |

## 3. 대상을 바꾸는 축 (무엇을 찾나)

| # | 축 | 1회차 상태 |
| --- | --- | --- |
| 3-1 | 스킬 (SKILL.md) | 1회차에서 다룸 |
| 3-2 | MCP 서버 | 1회차에서 일부 |
| 3-3 | 연구 에이전트 시스템 | 1회차에서 일부, 논문 기반 에이전트 누락 |
| 3-4 | 벤치마크·검증기 | 1회차에서 다룸 |
| 3-5 | **AI가 조작하는 기존 도구** (nf-core, Snakemake, scverse, TwoSampleMR, coloc) | 누락. 검증의 바탕인데 빠졌다 |
| 3-6 | **데이터 소스와 접근 API** (OpenGWAS, CELLxGENE Census, GTEx, UKB-PPP, recount3, ARCHS4) | 누락 |
| 3-7 | **생물학 기초모델** (scGPT, Geneformer, AlphaGenome, Evo 2, ESM) | 누락. 독립 비판이 많은 분야 |
| 3-8 | **상용 플랫폼** (Claude Science, Edison/Kosmos, Seqera AI, LatchBio, HyperLab) | 누락 |
| 3-9 | 재현성 인프라 (Docker/Apptainer, renv/conda-lock, Quarto, DVC) | 누락 |
| 3-10 | 문헌 에이전트 (PaperQA, Elicit, Consensus, Semantic Scholar API) | 누락 |
| 3-11 | 실험 설계 에이전트 (CRISPR-GPT, BioDiscoveryAgent) | 누락, 습식 실험이라 우선순위 낮음 |
| 3-12 | **자기 진화 스킬** (SkillOpt, Trace2Skill, CoEvoSkills, CASCADE) | 3회차 발견. 검증기가 붙은 진화인지가 관건 |
| 3-13 | **스킬·에이전트 보안** (SkillJect, SkillAttack, SHADE-Arena) | 3회차 발견. 남의 스킬을 설치하기 전 점검법 |
| 3-14 | 검증 설계가 좋은 신생 에이전트 (OpenScientist, SpatialAgent, CellVoyager) | 3회차 발견. 깃허브 코드 판독으로 검증 모듈 구조 확인 |

## 4. 연구 분야를 바꾸는 축 (어디에 쓰나)

| # | 분야 | 확인할 것 |
| --- | --- | --- |
| 4-1 | MR·약물 표적 MR | 저질 양산 지대 여부, 학술지 정책, 삼각검증 도구 |
| 4-2 | 공개 전사체 재분석 | "hub gene" 양산 논문과 구분되는 좋은 재분석의 조건 |
| 4-3 | 단일세포 아틀라스 재분석 | CELLxGENE 기반 메타분석 사례 |
| 4-4 | 변이 해석·약물유전체 | AlphaGenome, ClinVar, PharmGKB 연동 (약학과 직결) |
| 4-5 | 단백질 설계 | 생성-필터 루프가 가장 성숙한 분야, 비교 기준으로 |
| 4-6 | 약동학 모델링과 유전체 연결 | 이 저장소의 pharmacometrics 학습과 이음 |

## 5. 메타 축 (탐색 자체를 점검)

| # | 축 | 방법 |
| --- | --- | --- |
| 5-1 | 탐색 방식 메타 평가 | 지난 회차의 편향(씨앗, 별 수, README, 언어)을 점검 — 2회차에서 수행 |
| 5-2 | 판정 재검토 | 3개월 뒤 같은 스크립트를 다시 돌려 등급이 바뀐 도구 확인 |
| 5-3 | 추천 반증 | 내가 ★5를 준 도구에 대해 일부러 반대 근거만 찾기 |

## 추천 순서

1회차의 가장 큰 구멍은 **논문 경로(1-2)**와 **독립 근거(2-2, 2-3)**였다. 1-2는 3회차에서 마쳤다. 3회차에서 "기반 모델이 성능 대부분을 정한다"가 확인돼 **2-9가 앞으로 올라왔다.**

1. ~~1-2 논문 인용 역추적~~ (3회차 완료)
2. ~~2-9 기반 모델 비교~~ (4회차 문헌 정리 완료. 결론: 문헌으로 못 정함 → [직접 비교 과제](round4/model-comparison-task.md)를 2-7에서 실행)
3. ~~2-2 / 2-11 사용 유형 판독~~ (5회차 완료: GeneAgent B, scGPT C, bioSkills D)
4. ~~4-1 MR 분야 검증~~ (5회차 E6 완료: 사용 논문 27% 무신호, 독립 반복 10% → 삼각검증 기본값)
5. ~~3-14 검증 설계 판독~~ (6회차 완료: 강한 검증은 도구가 아니라 연구 설계에서 나옴 → 검증기 설계 원칙 4개)
6. 2-7 직접 설치 시험 + 2-10 스킬 전후 비교
7. ~~3-6 데이터 소스~~ (7회차 완료: MR 삼각검증 데이터 조합, OpenGWAS 한도 → 로컬 캐시)
8. ~~2-5 현직자 의견~~ (8회차 HN 1개 원문, 9회차 HN·Stack Exchange API로 49건 분류. Reddit·Biostars는 사용자가 붙여 넣으면 추가)
