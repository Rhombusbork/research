# 유전체 AI 연구 도구 추천표

- 기준일: 2026-11-30 (6회차 반영) · 상세 근거: [tools-detailed.md](tools-detailed.md) · 탐색 축: [search-axes.md](search-axes.md)
- **추천** = 내 목표(AI 반복 + 검증 가능한 유전체 연구) 기준 ★1~5
- **근거** = 출판 근거 등급. A 독립 사용·검증 다수 / B 독립 사용 일부 / C 개발팀·프리프린트 위주 / D 출판 근거 없음 ([절차](tools-detailed.md#출판-근거-평가-절차))
- **V** = FEV 틀의 검증 단계. 1 실행 성공 / 2 재실행 가능 / 3 과학적 평가(기준 데이터·숨겨진 코호트) / 4 전향적 실험·외부 코호트. "논문 4 / 내장 1~2"는 논문 속 검증(사람이 설계)과 도구에 들어 있는 검증을 나눈 것 (6회차)
- 추천과 근거는 다르다. 신생 도구는 근거가 C여도 V가 높으면 추천이 높을 수 있다.

## 먼저 정할 것: 기반 모델

에이전트 구조보다 기반 모델이 성능을 훨씬 크게 좌우한다. 한 독립 연구에서 설명된 분산 중 모델의 추론 능력이 41.4%, 과제 범위가 30.1%, 스캐폴드가 1.5%였다(화학 분야 중심, 모델 3개 · 스캐폴드 2개). 생물정보 벤치마크 BixBench3에서도 상위권 모델끼리 과제마다 순위가 크게 뒤바뀌었다. **도구를 고르기 전에, 내 과제에서 모델 2~3개를 직접 비교한다** ([4회차 과제 설계](round4/model-comparison-task.md)).

## 핵심 구조: AI가 A등급 도구를 조작하고, 결과는 외부 검증으로 거른다

| 도구 | 층 | 추천 | 근거 | V | 장점 | 단점 |
| --- | --- | --- | --- | --- | --- | --- |
| TwoSampleMR + coloc | 기존 도구 | ★★★★★ | A | — | 언급 1.1만·4.7천 건, MR의 표준 | 2025~26 사용 논문 27%가 보완 근거 단어조차 없음, 독립 반복 10%뿐 → 삼각검증을 기본값으로 |
| Scanpy / nf-core | 기존 도구 | ★★★★★ | A | — | 언급 7천·4천 건, 재현성 표준 | AI 기능 없음 (그래서 바탕이 됨) |
| [Paper2Agent](https://github.com/jmiao24/Paper2Agent) | 에이전트 | ★★★★★ | C | 3 | 논문 코드를 튜토리얼 실행으로 검증된 도구로 변환, Nature 2026 | 비교 실험을 개발팀이 함 |
| [OpenScientist](https://github.com/openscientist-io/openscientist) | 에이전트 | ★★★★☆ | C | 논문 4 / 내장 1~2 | 숨겨진·외부 코호트 검증, 블라인드 비교, 오픈 모델로 망 분리 실행, Nature Medicine 2026 | 출시 직후, 언급 2건 |
| [GeneAgent](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC12328209/) | 에이전트 | ★★★★☆ | **B** | 3 | DB 자기 검증 루프가 모범, Nature Methods | 유전자 집합 분석 전용 |
| [GPTomics/bioSkills](https://github.com/GPTomics/bioSkills) | 스킬 | ★★★☆☆ | **D** | — | coloc·SuSiE·cis-MR 삼각검증 스킬 | 보관됨, 넣기 전후 비교 필요 |
| [Seqera MCP](https://docs.seqera.io/platform-cloud/seqera-mcp/) | MCP | ★★★★☆ | — | — | AI가 nf-core 파이프라인을 고르고 실행 | 업체 서비스, 독립 평가 없음 |

## 검증기 (내 결과를 재는 것)

| 도구 | 추천 | 근거 | 장점 | 단점 |
| --- | --- | --- | --- | --- |
| [BixBench3](https://doi.org/10.48550/arxiv.2608.25286) | ★★★★☆ | C | 원논문 결과물과 프로그램으로 대조 채점, 비용·토큰 보고 | 과제 20개, 대용량 |
| [BaisBench](https://github.com/EperLuo/BaisBench) | ★★★★☆ | C | 단일세포, 대학원생 5명 기준선 | 객관식 위주 |
| [SWE-Skills-Bench](https://doi.org/10.48550/arxiv.2603.15401) 방식 | ★★★★☆ | C* | **스킬 하나씩 넣기 전후 비교**하는 방법론 | 소프트웨어 분야 |
| [SkillsBench](https://github.com/benchflow-ai/skillsbench) | ★★★☆☆ | C* | 사람이 다듬은 스킬 +16.2점 | SWE-Skills-Bench와 상충 |
| [HeurekaBench](https://github.com/mlbio-epfl/HeurekaBench) | ★★★☆☆ | C | 열린 질문, 비평 모듈 효과 측정 | 별 22 |
| [NatureBench](https://github.com/FrontisAI/NatureBench) | ★★★☆☆ | C | 논문 단위 컨테이너 환경 | 생물 전용 아님 |
| [LABBench2](https://github.com/EdisonScientific/labbench2) | ★★★☆☆ | C | 1,900문항, 분야 표준의 후속 | 개발사(Edison) 제작 |

*arXiv 위주라 Europe PMC 언급 0, OpenAlex 피인용(SkillsBench 455, SWE-Skills-Bench 114)으로 판단

## 목적별 보조

| 도구 | 층 | 추천 | 근거 | 장점 | 단점 |
| --- | --- | --- | --- | --- | --- |
| Claude Code (범용) | 에이전트 | ★★★★☆ | **B** | 2026년 오픈액세스 논문 323편에 등장, 본문 판독 10편 중 9편이 분석 코드에 실제 사용 | 코드를 어떻게 검증했는지 적은 논문이 없음 |
| [SpatialAgent](https://github.com/Genentech/SpatialAgent) | 에이전트 | ★★★★☆ | C | 논문은 전향적 실험(V4), Genentech | 내장 검증은 LLM이 그림·CSV 앞 5개씩만 보고 판정(6회차 코드 판독), 공간전사체 전용 |
| [Biomni](https://github.com/snap-stanford/Biomni) | 에이전트 | ★★★☆☆ | **B** | 본문 판독 15편 중 5편이 실제 분석에 사용 (3회차) | 독립 비교 점수 낮음(37.3%), 정규화 결함 지적 |
| MR-MAS | 에이전트 | ★★★☆☆ | C | 반복 실행·모델 간 일관성 보고 | **원고 작성까지 자동화** → 양산 위험 |
| [CellVoyager](https://github.com/zou-group/CellVoyager) | 에이전트 | ★★★☆☆ | C | Nature Methods 2026, 별 277 | 미판독, 이름이 현미경과 겹쳐 측정 어려움 |
| [Virtual Biotech](https://github.com/harrisongzhang/TheVirtualBiotech) | 에이전트 | ★★★☆☆ | C | Science 2026, 임상시험 5.6만 건 주석, 약학 직결 | 관찰 연구 수준 |
| [K-Dense skills](https://github.com/K-Dense-AI/scientific-agent-skills) | 스킬 | ★★★☆☆ | D | 활발, 테스트 CI, PK/PD 스킬 | 별 5.9만인데 논문 언급 3건 |
| [biomcp](https://github.com/genomoncology/biomcp) | MCP | ★★★☆☆ | D | 문헌·변이·임상시험 조회 | 출판 근거 없음 |
| [ToolUniverse](https://github.com/mims-harvard/ToolUniverse) | 에이전트 | ★★★☆☆ | C | OpenGWAS·MR 스킬 | 거대함, 프롬프트 주입 지적 |
| [MRAgent](https://pypi.org/project/mragent/) | 에이전트 | ★★☆☆☆ | C | MR 자동화 선례 | 표준 2SMR 위주 → 양산 위험 |
| [DeepMind science-skills](https://github.com/google-deepmind/science-skills) | 스킬 | ★★★☆☆ | — | AlphaGenome·gnomAD·GTEx | AlphaGenome 자체가 신생(C) |
| [CellAgent](https://arxiv.org/abs/2407.09811) | 에이전트 | ★★★☆☆ | C | scRNA-seq 자동화 | 프리프린트 |
| scGPT / Geneformer | 기초모델 | ★★☆☆☆ | **C** | 언급 500건 안팎 | 본문 판독 10편 중 실사용 1편, 나머지는 리뷰·비교 기준선. zero-shot에서 단순 기준선에 짐 |
| [BioContextAI](https://github.com/biocontext-ai/registry) | MCP | ★★★☆☆ | C | 등재 기준 있는 레지스트리 | 작음 |
| [GEOmcp](https://github.com/MCPmed/GEOmcp) | MCP | ★★★☆☆ | — | GEO 재분석에 정확히 맞음 | 2026-04 이후 정체 |
| [ClawBio](https://github.com/ClawBio/ClawBio) | 스킬 | ★★★☆☆ | — | 스킬별 벤치마크 공개 | 라이선스 불명확 |
| [AI co-scientist 구현 (Kaimen)](https://github.com/Kaimen-Inc/Co-Scientist) | 에이전트 | ★★☆☆☆ | C | 가설 토너먼트 루프 체험 | LLM 아이디어는 실행 후 점수 하락 (ICLR 2026) |
| [SciAgent-Skills](https://github.com/jaechang-hits/SciAgent-Skills) | 스킬 | ★★☆☆☆ | D | BixBench 92% 주장 | 논문 언급 0건, 자체 측정 |
| [anthropics/life-sciences](https://github.com/anthropics/life-sciences) | 스킬 | ★★☆☆☆ | — | 연구 주제 선택 스킬 | 유전체 스킬 삭제됨 |
| CRISPR-GPT | 에이전트 | ★★☆☆☆ | C | 습식 실험 검증, Nature BME | 목표와 거리 |

## 쓰지 않을 것

| 도구 | 추천 | 이유 |
| --- | --- | --- |
| [OpenClaw-Medical-Skills](https://github.com/FreedomIntelligence/OpenClaw-Medical-Skills) | ★☆☆☆☆ | 872개 재수집, 중복, 출처 추적 어려움 → 독성 스킬 위험 (SkillJect) |
| [gget-mcp](https://github.com/longevity-genie/gget-mcp) | ★☆☆☆☆ | 1년 넘게 정체 |
| gwas-mcp (zaeyasa) | ★☆☆☆☆ | GitHub 저장소 조회 안 됨, 출처 불명 |
| 별 0~6 개인 스킬 저장소 | ★☆☆☆☆ | 출판·검증 근거 없음, 공급망 공격 통로 |
