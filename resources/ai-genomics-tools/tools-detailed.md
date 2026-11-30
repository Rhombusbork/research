# 유전체 AI 연구 도구 상세 평가

- 작성 시작: 2026-11-29 (1회차) · 2회차 메타 평가: 2026-11-29 · 3회차 인용 역추적: 2026-11-30
- 수치 출처: GitHub REST API(별, push, 라이선스), Europe PMC(언급 논문), OpenAlex(원논문 피인용·인용 논문) — 각 회차 날짜에 직접 조회
- 짝 문서: [tools-summary.md](tools-summary.md) 한 줄 추천표 · [search-axes.md](search-axes.md) 회차별 탐색 축
- 스크립트: [evidence.py](scripts/evidence.py) 출판 근거 집계 · [sample.py](scripts/sample.py) 언급 논문 표본 · [context.py](scripts/context.py) 본문 언급 문장 추출 · [citers.py](scripts/citers.py) 인용 역추적

## 9회차 결론 (가장 최신, 먼저 읽을 것)

1. **현장 의견은 경험 여부로 갈린다.** 직접 써 본 사람 24명 중 46%가 긍정이고 부정은 17%다. 안 써 본 사람 25명은 부정 52%, 긍정 12%다. 실사용자의 4분의 1은 검증 부담을 말한다. 쟁점은 "쓸까"가 아니라 "어떻게 검증할까"다.
2. **새 실무 지식:** 모델의 생물 요청 거부(가드레일)도 비교 항목이다. 틈새 도구일수록 환각이 많으니 공식 문서를 넣는다. LLM은 계획하고 결정적 워크플로가 실행하는 구조가 현장에서도 나온다.

## 6회차 결론

1. **좋은 논문의 강한 검증은 도구가 아니라 연구 설계에서 나온다.** SpatialAgent·OpenScientist 코드에 내장된 검증은 LLM 판정이나 지시문 규율 수준이었다. 논문의 전향적·외부 코호트 검증은 사람이 설계했다.
2. 그래서 **검증기는 내가 만든다.** 순서는 결정적 재계산 → 보류 데이터 봉인 → 음성 대조 → 루프 전체 검정 수 보정이다. 반복 가설 루프는 숨은 다중검정이기 때문이다.
3. 5회차: TwoSampleMR 논문 27%는 보완 근거 단어조차 없다. scGPT는 언급은 많지만 실사용은 10%였다. GeneAgent는 B로 올렸다.

## 4회차 결론

1. **모델 선택은 문헌으로 끝나지 않는다.** BixBench3에서 상위 4개 모델이 0.46~0.48로 붙어 있고, 과제마다 순위가 바뀐다. 지금 쓰는 최신 모델은 벤치마크에 없다. → [직접 비교 과제](round4/model-comparison-task.md)를 설계했다. 정답을 아는 MR 과제에 음성 대조를 섞었다.
2. **형식 지시 위반, 조기 종료, 같은 시도 반복**이 실사용 실패의 주요 신호다. 비용은 367배 차이가 나지만 최고 점수는 중간 비용에서 나왔다.
3. 3회차의 "모델 41.4%"는 정확히는 "모델의 추론 능력 41.4%, 과제 범위 30.1%, 스캐폴드 1.5%"다. 모델 3개, 화학 분야에서 나온 값이므로 방향만 옮긴다.

## 3회차 결론

1. **어떤 AI를 돌리나 → 기반 모델이 1순위다.** 에이전트 25,000회 이상 실행을 분석한 독립 연구에서, 설명된 분산 중 모델의 추론 능력이 41.4%, 과제 범위가 30.1%, 에이전트 구조(스캐폴드)가 1.5%였다 (4회차 본문 확인: 화학·분광 등 8개 분야, 모델 3개 × 스캐폴드 2개이므로 유전체로 그대로 옮기면 과장). 1회차의 "모델 이름보다 구조"는 틀렸다. 구조의 역할은 성능을 올리는 것이 아니라 **결과를 검증 가능하게 만드는 것**이다.
2. **오래 돌린다고 좋아지지 않는다.** BixBench3에서 점수가 가장 높은 에이전트가 토큰을 더 적게 썼다. 반복의 가치는 실행 시간이 아니라 **검증을 통과한 결과의 개수**로 잰다.
3. **스킬은 효과가 엇갈리고, 공격 통로이기도 하다.** SkillsBench는 +16.2점이었지만, SWE-Skills-Bench에서는 98개 중 92개가 효과가 없었고 해로운 스킬도 있었다. 독성 스킬 자동 생성 공격(SkillJect)도 나왔다. → **스킬은 소수만, 하나씩, 넣기 전후를 비교해 채택한다.**
4. **좋은 시스템의 공통점은 전향적·외부 검증이다.** SpatialAgent(전향적 Xenium 실험), OpenScientist(숨겨진 코호트·외부 코호트 검증), GeneAgent(DB 자기 검증)가 그렇다. 평가 기준에 **FEV(기능·근거·검증) 틀**을 추가한다.
5. 2회차 결론 1~4는 유지한다.

## 2회차 결론

1. **AI 에이전트·스킬은 아직 출판 근거가 약하다.** 언급 논문 수가 기존 도구의 1/100 수준이고, 별 수와 출판 근거는 거의 무관했다 (K-Dense 별 5.9만 → 언급 3건).
2. **그래서 구조는 "AI가 근거 등급 A인 기존 도구를 조작"하는 형태가 가장 단단하다.** TwoSampleMR, coloc, Scanpy, nf-core는 수천 편의 논문으로 검증됐다.
3. **배울 설계는 GeneAgent의 자기 검증 루프**(생성 → DB로 검증 → 수정)와 **Paper2Agent의 도구 검증**(논문 튜토리얼을 실행해 통과한 도구만 남김)이다.
4. **MR·공개 데이터 재분석은 저질 양산 지대다.** AI로 표준 분석만 반복하면 학술지가 거절하는 논문이 쌓인다. 삼각검증(coloc, cis-MR, 독립 반복)이 붙어야 가치가 생긴다.

## 목적과 핵심 판단 기준

목적은 하나다. **AI를 오래 돌릴수록 성과가 쌓이는 연구**에 쓸 구조적 도구를 고른다.
그래서 기능의 많고 적음보다 **틀린 결과를 걸러낼 수 있느냐**를 가장 무겁게 본다.
근거: 자동 연구 루프는 검증이 약하면 틀린 결과도 빠르게 쌓는다 ([Luo et al. 2025](https://arxiv.org/abs/2509.08713), [Beel et al. 2025](https://arxiv.org/abs/2502.14297)).

| 기준 | 묻는 것 | 무게 |
| --- | --- | --- |
| 검증 가능성 | 출력을 자동·저비용으로 확인할 수 있나 (테스트, 벤치마크, 기준 데이터) | 가장 높음 |
| 재현성 | 같은 입력에 같은 결과가 나오나, 버전·환경이 고정되나 | 높음 |
| 유지보수 | 최근 push, 별 수, 라이선스, 보관 여부 | 중간 |
| 학습 가치 | 내부가 읽히나, 따라 하며 원리를 배울 수 있나 | 중간 |
| 비용 | 설치 난이도, API 비용, 유료 여부 | 낮음 |

**저장소가 스스로 주장하는 성능은 '주장'으로 표시한다.** 같은 팀이 만든 벤치마크 점수는 독립 검증이 아니다.

**3회차 추가 기준: FEV 틀** ([Briefings in Bioinformatics 2026](https://doi.org/10.1093/bib/bbag650)). 에이전트를 최종 출력이 아니라 **실행 기록(trajectory)** 단위로 본다.

| 칸 | 묻는 것 | 낮은 단계 → 높은 단계 |
| --- | --- | --- |
| F 기능 | 실제로 무엇을 실행했나 | 계획만 → 도구 호출 → 전체 워크플로 실행 |
| E 근거 | 각 행동·주장에 추적 가능한 근거가 있나 | 없음 → DB·문헌 연결 → 주장마다 출처 |
| V 검증 | 얼마나 엄격히 확인했나 | 실행 성공 → **재실행 가능** → 과학적 평가 → **전향적 실험** |

이 논문이 정리한 319개 사례에서는 계획과 도구 실행은 자주 기록됐지만, 재실행 가능성과 전향적 검증은 드물었다. 우리 판정에서는 **V 칸이 가장 무겁다.**

## 출판 근거 평가 절차

2회차(2026-11-29)부터 모든 후보에 이 절차를 적용한다. 목적은 **"관심을 받는 도구"와 "실제로 연구를 낳는 도구"를 가르는 것**이다. 별 수는 관심만 잰다.

### 근거 등급 (최종 판정)

| 등급 | 조건 | 예 |
| --- | --- | --- |
| A | 개발팀 밖 논문에서 실제 분석에 쓰임 + 독립 비교에서 살아남음 | TwoSampleMR, Scanpy, nf-core |
| B | 개발팀 밖 사용 사례 있음, 독립 검증은 일부 | 이번 집계 결과로 판정 |
| C | 언급은 있으나 대부분 개발팀·리뷰·프리프린트 | 2025~2026년 출시 에이전트 대부분 |
| D | 출판 근거 없음. README와 별 수뿐 | 개인 스킬 저장소 |
| 직접 | 내가 직접 설치해 같은 과제로 시험함 | (2-7 회차 이후) |

### 단계

| 단계 | 질문 | 측정 | 도구 |
| --- | --- | --- | --- |
| E1 규모 | 얼마나 많이 언급되나 | 출시 이후 언급 논문 수, **연평균**(나이 보정), 최근 2년 | `scripts/evidence.py` (Europe PMC) |
| E2 성숙도 | 아직 검증 전인가 | 언급 중 프리프린트 비율 | 같은 스크립트 |
| E3 쓰는 논문의 질 | 어떤 논문이 쓰나 | 언급 논문 상위 100편 피인용 중앙값, 피인용 10 이상 편수 | 같은 스크립트 |
| E4 원논문 영향 | 원논문이 얼마나 인용되나 | 원논문 피인용 (OpenAlex) | 같은 스크립트 |
| E5 사용 유형 | **실제로 쓰였나, 이름만 나왔나** | 언급 논문 10편 표본 판독 → 사용 / 비교 기준선 / 리뷰 언급 / 개발팀 자체로 분류. 독립 사용률 = (사용+비교 중 개발팀 밖) / 10 | 수작업, Europe PMC 결과에서 무작위 추출 |
| E6 결과의 가치 | 그 도구로 나온 논문이 쓸모 있나 | 실험·외부 검증이 붙었나, 양산 논문 지대(예: 표준 2SMR만, GEO hub gene)에 몰려 있나 | 수작업, 표본 판독과 함께 |
| E7 반증 | 독립 비판이 있나 | "simple baseline outperforms", 경쟁 시스템의 비교 실험, 철회 | 웹 검색 + 2-3 축 |

### 해석 규칙 (함정)

1. **피인용 ≠ 사용.** 원논문이 많이 인용돼도 리뷰에서 이름만 나열된 것일 수 있다. E4 높고 E5 낮으면 '유명하지만 안 쓰임'.
2. **출판 지연.** 2025~2026년 도구는 쓴 논문이 아직 나오지 않았다. 신생 도구는 E1~E4 대신 **독립 벤치마크와 E7**에 무게를 둔다.
3. **흔한 이름 오탐.** Kosmos, coloc, AutoBA 같은 이름은 다른 뜻으로도 잡힌다. 검색식에 맥락어를 붙이고 E5 표본으로 확인한다.
4. **많이 쓰일수록 나쁜 경우.** 도구가 양산 논문의 엔진이면 언급 수는 높고 가치는 낮다 (E6). TwoSampleMR가 대표 예다.
5. **비교 기준은 AI 아닌 기존 도구.** 성숙한 도구(Scanpy, nf-core)의 수치를 같이 재야 신생 AI 도구의 숫자가 큰지 작은지 판단된다.
6. **Europe PMC의 사각지대.** 생의학 문헌 DB라서 arXiv 컴퓨터과학 논문을 거의 담지 않는다. 스킬·벤치마크(SkillsBench 언급 0건, 원논문 피인용 455)는 OpenAlex 피인용을 함께 본다.
7. **측정 도구도 검증한다.** 2회차 첫 실행에서 nf-core 126,242건, MCP 365,586건이 나왔다. 원인은 TSV를 읽을 때 `csv`가 검색식의 구절 따옴표를 지운 버그였다. 표본 스크립트와 건수가 어긋나서 발견했다. **두 경로로 같은 값을 재서 맞춰 보는 것이 검증기다.**

### 2회차 측정 결과 (2026-11-29)

원자료: [evidence_2026-11-29.tsv](evidence_2026-11-29.tsv) · 재현: `cd scripts && python3 evidence.py tools.tsv`

| 도구 | 종류 | 언급(연평균) | 프리프린트 % | 언급 논문 피인용 중앙값 | 원논문 피인용 | 근거 등급 |
| --- | --- | --- | --- | --- | --- | --- |
| Scanpy | 기존 | 7,276 (808) | 7 | 732 | 10,286 | A |
| TwoSampleMR | 기존 | 11,156 (1,240) | 3 | 263 | 8,839 | A, 단 E6 경고 |
| nf-core | 기존 | 4,027 (575) | 9 | 126 | 4,586 | A |
| coloc | 기존 | 4,754 (366) | 6 | 388 | — | A |
| GEOquery | 기존 | 3,411 (171) | 1 | 146 | — | A |
| scGPT | 기초모델 | 518 (130) | 18 | 24 | 2,169 | B → **C** (5회차 E5: 실사용 10%) |
| Geneformer | 기초모델 | 410 (103) | 17 | 20 | 1,780 | B, E7 반증 있음 |
| AlphaGenome | 기초모델 | 269 (135) | 36 | 2 | — | C (신생) |
| Claude Code | 범용 에이전트 | 377 (189) | 13 | 0 | — | C, 사용 확산 중 |
| Biomni | 에이전트 | 86 (43) | 17 | 0 | 373 | C → **B** (3회차 E5) |
| AI co-scientist | 에이전트 | 63 (32) | 21 | 0 | 1,281 | C, 인용 ≫ 사용 |
| CRISPR-GPT | 에이전트 | 47 (16) | 2 | 2 | — | C |
| AutoBA | 에이전트 | 34 (9) | 9 | 3 | — | C |
| bioSkills | 스킬 | 28 (14) | 14 | 0 | — | **D** (5회차: 언급 대부분 교육 용어 오탐) |
| CellAgent | 에이전트 | 27 (9) | 4 | 4 | 107 | C |
| GeneAgent | 에이전트 | 26 (9) | 8 | 1 | 158 | C → **B** (5회차 E5) |
| BixBench | 벤치마크 | 17 (9) | 53 | 0 | 171 | C |
| GenoMAS | 에이전트 | 11 (6) | 0 | 0 | 15 | C |
| ToolUniverse | 에이전트 | 8 (4) | 25 | 0 | — | C |
| MRAgent | 에이전트 | 5 (3) | 0 | 3 | 29 | C |
| Paper2Agent | 에이전트 | 4 (2) | 0 | 2 | 91 | C (2026-09 게재, 너무 새로움) |
| K-Dense skills | 스킬 | 3 | 100 | 0 | — | D (별 5.9만) |
| BioMCP | MCP | 3 | 33 | 0 | — | D |
| SciAgent-Skills | 스킬 | 0 | — | — | — | D |
| SkillsBench | 벤치마크 | 0 | — | — | 455 | 사각지대 (규칙 6) |

LAB-Bench(530건)는 "lab bench"라는 일반어와 겹칠 수 있어 표에서 뺐다. E5 표본 판독 전까지 보류한다.

### 결과에서 읽히는 것

1. **AI 연구 도구는 아직 "연구를 낳는 도구"가 아니다.** 기존 도구와 언급 수가 100배, 언급 논문 피인용이 10~100배 차이 난다. 2025~2026년 도구라는 점(규칙 2)을 감안해도, 지금 AI 도구로 얻을 수 있는 것은 **기존 도구를 더 빨리 정확히 돌리는 것**이다.
2. **인용 ≠ 사용이 숫자로 보인다.** AI co-scientist의 원논문 피인용은 1,281인데 본문 언급은 63건이다. 많이 인용되지만 직접 쓴 논문은 적다.
3. **별 수는 출판 근거와 거의 무관하다.** K-Dense 별 5.9만 → 언급 3건. SciAgent-Skills 별 400 → 0건.
4. **기초모델은 쓰이지만 반증도 있다.** scGPT·Geneformer는 zero-shot 군집화·배치 보정에서 HVG, scVI, Harmony 같은 단순 방법을 넘지 못했다는 독립 평가가 있다 ([Kedzierska et al., Genome Biology 2025](https://link.springer.com/article/10.1186/s13059-025-03574-x)). 언급의 상당수가 '비교 기준선'일 가능성이 있다 — E5로 확인할 것.
5. **결론: 검증의 바탕은 기존 도구다.** AI 에이전트가 TwoSampleMR, coloc, Scanpy, nf-core를 **조작하게** 하는 구조가 가장 근거가 단단하다. 이 기존 도구들은 수천 편의 논문으로 이미 검증됐다.

## 1회차 탐색 방식의 메타 평가 (2회차에 수행)

1회차는 "웹 검색 → 목록 하나(GoekeLab) → README → GitHub 별 수" 경로였다. 이 경로에는 다섯 가지 편향이 있었다.

| 편향 | 무엇이 문제였나 | 놓친 것 | 고친 방법 |
| --- | --- | --- | --- |
| 씨앗 하나 | 후보 대부분이 GoekeLab 목록에서 왔다. 그 목록의 사각지대가 곧 우리의 사각지대 | 논문으로만 나온 에이전트 (GeneAgent, CRISPR-GPT, CellAgent, AutoBA) | 축 1-1, 1-2 |
| 별 수 = 가치 | 별은 관심을 잰다. superpowers 별 32.9만, BixBench 별 155 | 별은 적지만 논문에서 쓰이는 도구 | 출판 근거 절차 E1~E5 |
| README = 사실 | 자기 주장을 그대로 옮김 (SciAgent 92%, Paper2Agent 수치) | 독립 비판 | 절차 E7 |
| AI 도구만 봄 | "AI 도구"라는 이름표 붙은 것만 찾음 | AI가 조작하는 기존 도구, 데이터 소스, 기초모델 | 축 3-5, 3-6, 3-7 |
| **분야의 가치를 묻지 않음** | 도구가 잘 돌아가는지만 보고, 그 도구로 나온 논문이 가치 있는지는 안 봄 | MR·공개 데이터 재분석의 양산 논문 문제 (아래) | 절차 E6, 축 4-1 |

### 가장 큰 누락: 내가 추천한 분야 자체의 위험

처음 답변에서 "AI 반복이 성과로 이어지는 분야"로 MR과 공개 전사체 재분석을 추천했다. 이 판단은 **절반만 맞다.** 같은 조건(공개 데이터, 자동화 쉬움) 때문에 저질 논문이 대량으로 나오고 있다.

- **MR 논문 홍수.** European Journal of Epidemiology 투고 중 MR 비율이 2020년 3.1%에서 2024년 13.0%로 올랐다 ([EJE 2025 사설](https://link.springer.com/article/10.1007/s10654-025-01317-7)). Burgess 등은 two-sample 요약통계 방식이 저질 MR 논문 폭증을 낳았다고 진단했다 ([BMC Medicine 2024](https://bmcmedicine.biomedcentral.com/articles/10.1186/s12916-024-03607-5)). Stender, Davey Smith 등은 표준 2SMR 결과만 있고 추가 근거·방법론 새로움·검증이 없으면 편집자가 거절하라고 권고했다 ([Stender et al. 2024, "Reclaiming mendelian randomization from the deluge of papers"](https://research-information.bris.ac.uk/en/publications/reclaiming-mendelian-randomization-from-the-deluge-of-papers-and-/)).
- **학술지 정책.** PLOS Genetics(2025-07)는 보완 근거 없는 MR 발견 연구를 낮은 우선순위로 둔다고 밝혔다 ([PMC12270091](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC12270091/)).
- **공개 데이터 양산 일반.** NHANES 기반 단일 요인 연관 논문이 2014~2021년 연 4편에서 2024년(10월까지) 190편으로 늘었다. 저자들은 AI와 논문 공장을 의심했다 ([Suchak et al., PLOS Biology 2025](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC12061153/), [The Register 보도](https://theregister.com/2025/05/13/ai_junk_science_papers)).
- **GEO "hub gene" 논문.** 철회 사례는 확인됐지만 ([예 1](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC10733032/), [예 2](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC10356320/)), 체계적 집계는 찾지 못했다. 2-3 축에서 다시 확인.

**수정된 판단:** AI를 오래 돌려 쌓이는 것은 '논문 수'가 아니라 **'검증을 통과한 결과'여야 한다.** MR이라면 표준 2SMR 하나로 끝내지 않고 colocalization, 약물 표적 cis-MR, 단백체 MR, 독립 코호트 반복 같은 **삼각검증**을 붙여야 가치가 생긴다. 그래서 도구 평가에서 "삼각검증 도구를 갖췄나"를 새 기준으로 넣는다. bioSkills causal-genomics(coloc, SuSiE, cis-MR 포함)의 평가가 이 기준 때문에 올라간다.

## 도구의 네 층 (구조 이해)

도구는 층이 다르면 비교 대상이 아니다. 먼저 층을 나눈다.

```
[4] 연구 에이전트 시스템   Biomni, Co-Scientist, ToolUniverse   ← 루프 전체를 돈다
[3] 스킬 (SKILL.md)        bioSkills, SciAgent-Skills, K-Dense  ← "어떻게"를 가르친다
[2] MCP 서버               biomcp, BioContextAI, GEOmcp         ← 데이터에 "연결"한다
[1] 벤치마크·검증기        BixBench, SkillsBench, BioAgent Bench ← 결과가 맞는지 잰다
```

- 스킬 = 절차 지식(마크다운). MCP = 외부 시스템 연결(실행 중인 서버). ([GoekeLab 정의](https://github.com/GoekeLab/awesome-genomic-skills))
- 오래 돌리는 연구에서 성과를 가르는 것은 [1]이다. [1] 없이 [4]만 쓰면 결과를 믿을 근거가 없다.

## 1회차 결론 (기록 보존, 2회차에서 일부 수정)

2회차 수정: 3번 K-Dense는 출판 근거 D등급으로 확인됐다. "가장 안전한 선택"은 과장이었고, **잘 정리된 스킬 모음 이상의 근거는 아직 없다.** 4번 Paper2Agent는 유지하되, 근거는 자기 보고뿐이다.

1. **출발점(지도)**: [GoekeLab/awesome-genomic-skills](https://github.com/GoekeLab/awesome-genomic-skills). 정의·분류가 깔끔하고 2026-09까지 갱신됐다.
2. **MR·통계유전학 스킬**: [GPTomics/bioSkills](https://github.com/GPTomics/bioSkills)의 causal-genomics 스킬. 보관(archived)됐지만 내용이 가장 깊다. 복제해서 내 것으로 고쳐 쓰는 용도.
3. **범용 과학 스킬 기반**: [K-Dense-AI/scientific-agent-skills](https://github.com/K-Dense-AI/scientific-agent-skills). 가장 활발하고 스킬 테스트 CI가 있다.
4. **"논문 프레임워크 따오기" 직결**: [Paper2Agent](https://github.com/jmiao24/Paper2Agent). 논문 코드를 검증된 MCP 도구·스킬로 바꾼다.
5. **검증기**: [SkillsBench](https://github.com/benchflow-ai/skillsbench)의 결론을 원칙으로 삼는다 — 사람이 다듬은 스킬은 효과가 있고, AI가 스스로 만든 스킬은 평균 효과가 없었다.

---

## A. 지도 (큐레이션 목록)

### GoekeLab/awesome-genomic-skills
- 수치: 별 138 · 최근 push 2026-09-22 · CC0-1.0
- 내용: 유전체 스킬, MCP 서버, AI 과학자 시스템, 벤치마크, 일반 스킬 모음을 층별로 정리. 항목마다 개발 주체와 주의점(같은 팀 점수 주의 등)을 적었다.
- 검증 가능성: 해당 없음(목록). 다만 벤치마크 항목에 "same-team caveat"을 다는 등 비판적 시각이 있다.
- 판정: **1회차 탐색의 씨앗.** 이 목록에서 링크된 저장소를 다음 회차의 후보 풀로 쓴다.

### aristoteleo/awesome-bioagent-papers
- 수치: 별 115 · 최근 push 2026-02-10
- 내용: 생물학 에이전트 논문을 에이전트가 자동으로 모으는 저장소.
- 판정: 논문 탐색용. 2026-02 이후 갱신이 멈췄다. 보조.

### InternScience/Awesome-Scientific-Skills
- 수치: 별 607 · 최근 push 2026-08-13 · MIT
- 내용: 과학 스킬 링크 모음(상하이 AI Lab). 아직은 링크 모음 단계.
- 판정: GoekeLab과 겹친다. 교차 확인용.

## B. 스킬 라이브러리 (Claude Code에 바로 꽂는 것)

### K-Dense-AI/scientific-agent-skills (구 claude-scientific-skills)
- 수치: 별 58,916 · 최근 push 2026-11-23 · MIT
- 내용: 177개 과학 스킬. 생물정보·유전체, 약리유전체, PK/PD 모델링 포함. 논문(arXiv 2609.00065)이 있다.
- 검증 가능성: 보안 스캔과 **스킬 테스트 CI 배지**가 있다. 스킬 정확도 자체의 독립 평가는 미확인.
- 재현성: 스킬마다 버전 메타데이터가 있다.
- 학습 가치: 높음. SKILL.md가 읽기 쉽고 "스킬 직접 만들기" 영상도 있다.
- 주의: 기업(K-Dense)이 운영한다. 데스크톱 co-scientist(K-Dense BYOK)로 유도한다.
- 판정: **범용 기반으로 가장 안전한 선택.** PK/PD 스킬이 있어 약학 배경과 이어진다.

### GPTomics/bioSkills
- 수치: 별 1,250 · 최근 push 2026-08-15 · MIT · **보관(archived)**
- 내용: RNA-seq, 변이, 단일세포, 공간전사체, 멀티오믹스 파이프라인. **causal-genomics 스킬 묶음**이 있다: TwoSampleMR, coloc, SuSiE, LDSC, MAGMA, 약물 표적 cis-MR, 단백체 MR(UKB-PPP/deCODE).
- 검증 가능성: 자체 벤치마크(bioTaskBench, 별 16)에서 평가 보고서를 냈다. 같은 팀 벤치마크다.
- 유지보수: 보관 공지 — "구조는 유효하니 갈라서 자기 전문성을 넣어라."
- 판정: **MR 연구에 내용상 가장 맞는 스킬.** 업데이트가 없으니 복제해 내 저장소에서 고쳐 쓴다. 이 자체가 좋은 학습 과제다.

### jaechang-hits/SciAgent-Skills
- 수치: 별 400 · 최근 push 2026-11-25 · 라이선스 표기 불일치(API는 NOASSERTION, README 배지는 CC-BY-4.0)
- 내용: 199개 스킬, 유전체·생물정보 65개.
- 주장: BixBench-Verified-50에서 Claude Code(Opus 4.6) 65.3% → 92.0%. **팀 자체 측정.**
- 주의: README가 상업 플랫폼(HyperLab, OmicsHorizon)으로 유도한다. 국내 팀이다.
- 판정: 점수가 독립 재현되면 상위권. 지금은 "주장" 단계. 라이선스 확인 후 사용.

### anthropics/life-sciences
- 수치: 별 660 · 최근 push 2026-11-20
- 내용(현재): clinical-trial-protocol, scientific-problem-selection, clinical-trial-forecast, binder-gauntlet.
- **변화**: MCP 커넥터 플러그인과 `single-cell-rna-qc`, `scvi-tools`, `nextflow-development` 스킬이 **삭제됐다**. 유전체 분석용으로는 지금 얇다.
- 판정: `scientific-problem-selection`(Fischbach & Walsh 2024 방법론)은 연구 주제 고르기에 바로 쓸 만하다. 나머지는 유전체와 거리가 있다.

### google-deepmind/science-skills
- 수치: 별 3,555 · 최근 push 2026-11-10 · Apache-2.0
- 내용: 약 36개 스킬. AlphaGenome(단일 변이 효과 예측), gnomAD, GTEx, ClinVar, Open Targets 등 30여 개 DB를 감싼다. 기술 보고서가 있다.
- 판정: 변이 해석·DB 조회 층으로 질이 높아 보인다. Antigravity용이지만 `npx skills add`로 다른 에이전트에도 설치된다. 다음 회차에서 직접 설치해 확인.

### openai/plugins — life-science-research
- 수치: 별 8,435(저장소 전체) · 최근 push 2026-11-18
- 내용: 50개 스킬, 50여 개 DB(GWAS Catalog, Open Targets, CellxGene 포함). DeepMind 것과 구성이 비슷하다.
- 판정: Codex용. Claude에서도 SKILL.md는 읽히지만 일부 기능은 GPT 전용. 참고용.

### ClawBio/ClawBio
- 수치: 별 1,193 · 최근 push 2026-11-29 · 라이선스 NOASSERTION
- 내용: 95개 로컬 우선 유전체 스킬(변이 호출, RNA-seq, 집단유전학). MCP 서버로도 실행. **스킬별 벤치마크 페이지**가 있다.
- 판정: 검증 의식이 있는 드문 스킬 모음. 라이선스 확인 필요. 다음 회차 정밀 확인 대상.

### swaruplab/operon
- 수치: 별 104 · 최근 push 2026-10-11 · MIT
- 내용: Claude Code를 감싼 생물정보 IDE + 180여 개 SKILL.md 프로토콜(GWAS, scRNA-seq, GEO 조회 포함). HPC/SSH 연동.
- 판정: 프로토콜 파일만 뽑아 쓸 수 있다. 대학 연구실 산출물.

### FreedomIntelligence/OpenClaw-Medical-Skills
- 수치: 별 3,131 · 최근 push 2026-07-21
- 내용: 12개 이상 저장소에서 모은 872개 스킬.
- 판정: **중복이 많다.** 원본 저장소를 직접 쓰는 편이 낫다.

### 소규모 개인 저장소
| 저장소 | 별 | 최근 push | 판정 |
| --- | --- | --- | --- |
| [harshameghadri/claude-bioinfo-skills](https://github.com/harshameghadri/claude-bioinfo-skills) | 0 | 2026-11-18 | 단일세포·공간전사체 특화, 검증 사례 없음 |
| [maratgaliev/claude-skill-genomic-pipelines](https://github.com/maratgaliev/claude-skill-genomic-pipelines) | 4 | 2026-01-22 | 갱신 정체 |
| [Johnkecops/Bioinformatics-Skills](https://github.com/Johnkecops/Bioinformatics-Skills) | 0 | 2026-11-26 | 검증 사례 없음 |
| [Pavel-Kravchenko/Bioinformatics](https://github.com/Pavel-Kravchenko/Bioinformatics) | 1 | 2026-10-18 | 강의형, 라이선스 없음 |
| [HKU-BAL/Clair-skills](https://github.com/HKU-BAL/Clair-skills) | 6 | 2026-04-16 | Clair 변이 호출기 전용, 개발 연구실이 직접 만듦 |

## C. MCP 서버 (데이터 연결)

### genomoncology/biomcp
- 수치: 별 687 · 최근 push 2026-11-10 · MIT
- 내용: 임상시험, 유전 데이터, 문헌을 한 서버로 조회.
- 판정: **MCP 중 가장 성숙.** 문헌·변이 조회 기본 층으로 추천.

### biocontext-ai/knowledgebase-mcp + registry
- 수치: knowledgebase 별 33 · 2026-10-12 · Apache-2.0 / registry 별 23 · 2026-11-22 · BSD-3
- 내용: STRING, Open Targets, Reactome, UniProt, KEGG, Ensembl 등을 하나로 감쌈. 레지스트리는 등재 기준(학술 무료, OSI 라이선스, MCP 규격)이 있다. [Nature Biotechnology 논평](https://www.nature.com/articles/s41587-025-02900-9).
- 판정: 별은 적지만 등재 기준이 있어 신뢰도가 높다. MCP 탐색의 공식 출발점.

### MCPmed/GEOmcp
- 수치: 별 18 · 2026-04-20 · BSD-3
- 내용: GEO 조회 참조 구현. [Briefings in Bioinformatics 논문](https://academic.oup.com/bib/article/27/1/bbag076/8495038).
- 판정: **공개 전사체 재분석에 직접 필요.** 작지만 목적에 정확히 맞는다.

### longevity-genie/gget-mcp
- 수치: 별 33 · 최근 push 2025-10-27 · MIT
- 내용: Pachter Lab gget을 감싼 13개 도구(Ensembl, BLAST, Enrichr, CellxGene).
- 판정: 1년 넘게 갱신 없음. gget 자체를 직접 쓰는 편이 낫다.

### 기타
- [cafferychen777/ChatSpatial](https://github.com/cafferychen777/ChatSpatial) (별 49, 2026-10-20): 공간전사체 전용.
- [florensiawidjaja/BioinfoMCP](https://github.com/florensiawidjaja/BioinfoMCP) (별 43, 2026-03-12): 도구 문서로 MCP를 자동 생성하는 변환기.
- gwas-mcp (zaeyasa): PyPI에는 있으나 GitHub 저장소가 조회되지 않았다. **출처 불명확, 보류.**

## D. 연구 에이전트 시스템 (루프 전체)

### snap-stanford/Biomni
- 수치: 별 4,117 · 최근 push 2026-11-23 · Apache-2.0
- 내용: 범용 생의학 에이전트. 도구 105개 + 생물 도구 150개 + DB 59개. 벤치마크 Biomni-Eval1(433문항). Science 게재 보도(2026-07). ([PMC](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC12157518/))
- 검증 가능성: 자체 벤치마크 있음. 외부 BiomniBench(과정 평가)도 있다.
- 비용: 환경이 크다(수십 GB 데이터 레이크). API 비용 큼.
- 판정: 연구실 규모 도구. 개인 학습 단계에서는 **구조를 읽고 배우는 대상**으로 더 가치 있다.

### mims-harvard/ToolUniverse
- 수치: 별 1,812 · 최근 push 2026-11-29 · Apache-2.0
- 내용: 1,000개 이상 모델·데이터·API 통합, 68개 스킬. **OpenGWAS 도구와 MR 스킬이 있다.**
- 주의: 외부 보안 분석(Tessl)이 OpenGWAS 자유 텍스트를 통한 프롬프트 주입 위험을 지적.
- 판정: MR 자동화에 쓸 수 있는 가장 활발한 대형 시스템.

### jmiao24/Paper2Agent
- 수치: 별 4,106 · 최근 push 2026-09-17 · MIT · [Nature 논문](https://doi.org/10.1038/s41586-026-11044-y)
- 내용: 논문과 코드 저장소를 받아, 튜토리얼을 실제 실행하고, 검증된 MCP 도구·스킬로 바꾼다. Claude Code 스킬로 설치.
- 검증 가능성: 튜토리얼 실행 결과와 대조하는 검증 단계가 내장.
- 판정: **"논문 프레임워크 따오기"와 정확히 같은 목적.** 이 저장소의 논문 따라하기 학습과 짝이 맞는다. 다음 회차 실사용 1순위.

### Kaimen-Inc/Co-Scientist
- 수치: 별 294 · 최근 push 2026-08-03 · Apache-2.0
- 내용: Google AI co-scientist의 독립 구현(생성-반성-Elo 토너먼트-진화). PubMed 근거 연결, 모델 간 비교 도구 포함. Google과 무관.
- 판정: 가설 생성 루프를 직접 돌려보는 실험용. 가설의 검증은 별도로 해야 한다.

### MRAgent (논문 도구)
- 출처: [Briefings in Bioinformatics, doi 10.1093/bib/bbaf140](https://api.crossref.org/works/10.1093%2FBIB%2FBBAF140), [PyPI](https://pypi.org/project/mragent/)
- 내용: 문헌에서 노출-결과 쌍을 찾고 → OpenGWAS에서 GWAS를 고르고 → TwoSampleMR로 IVW, MR-Egger, weighted median을 실행.
- 판정: **MR 자동화의 가장 직접적인 선례.** GitHub 상태는 미확인(다음 회차). 논문 자체가 "따라하기" 후보.

## E. 벤치마크·검증기 (결과가 맞는지 재는 것)

| 도구 | 별 / 최근 push | 무엇을 재나 | 내 연구에서의 쓰임 |
| --- | --- | --- | --- |
| [SkillsBench](https://github.com/benchflow-ai/skillsbench) | 1,940 / 2026-11-24 | 스킬이 실제로 도움이 되는지. 사람이 다듬은 스킬 +16.2점, 의료 분야 +51.9점, AI가 스스로 만든 스킬은 평균 효과 없음 ([논문](https://arxiv.org/abs/2602.12670)) | **스킬 설계 원칙의 근거.** 작은 스킬 2~3개가 큰 문서보다 낫다 |
| [BixBench](https://github.com/Future-House/BixBench) | 155 / 2025-10-06 | 실제 생물정보 분석 53개 시나리오 | 내 에이전트 설정의 기준선 측정 |
| [BioAgent Bench](https://github.com/bioagent-bench/bioagent-bench) | 42 / 2026-08-11 | 파이프라인 10개 + 오염 입력·미끼 참조 파일 | **견고성 시험.** 고수준 파이프라인이 맞아도 단계별 추론은 틀릴 수 있음을 보여줌 |
| [CompBioBench](https://github.com/Genentech/compbiobench-runner) | 52 / 2026-04-06 | Genentech, 100문항, 인간유전학 포함, 정확 일치 채점 | 결정적 채점이라 비교에 좋음 |
| BiomniBench (HF) | — | 고영향 논문에서 뽑은 100개 과제, 과정 전체 채점 | 결과만 보는 벤치마크의 맹점 보완 |
| [bioTaskBench](https://github.com/GPTomics/bioTaskBench) | 16 / 2026-08-17 | bioSkills 팀 자체 벤치마크 | 같은 팀 주의 |

## F. 1회차에서 놓친 도구 (2회차 보강)

논문 경로(Europe PMC 표본, 인용 역추적)와 기사 경로로 새로 찾은 것들이다. 공통점은 **GitHub 큐레이션 목록에는 없고 학술지에는 있다**는 것이다.

### 논문 기반 에이전트

| 도구 | 게재 | 핵심 | 독립 근거 | 판정 |
| --- | --- | --- | --- | --- |
| [GeneAgent](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC12328209/) | Nature Methods 2025, NIH | 생성 → **DB로 자기 검증** → 수정. 검증 DB를 자기 유전자 집합 검증에 쓰지 않도록 가림(masking) | 유전자 집합 1,106개 시험. 전문가 2명이 주장 132개 검토 → 검증 결정 92% 동의. 저자 스스로 "정답과 크게 다른 이름을 낼 수 있다"고 밝힘 | **설계 원리가 이 문서의 핵심 기준(검증기)과 정확히 일치.** 구조를 배울 1순위 |
| [CRISPR-GPT](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC12920143/) | Nature BME 2025-07 | 유전자 편집 실험 설계 다중 에이전트, 벤치 288문항 | 습식 실험 검증(폐선암 세포주 4개 유전자 KO). 언급 47건 | 습식 실험이라 이 연구 목표와는 거리 있음 |
| [CellAgent](https://arxiv.org/abs/2407.09811) | arXiv 2024 | scRNA-seq 도구·하이퍼파라미터 자동 선택 | 언급 27건, 원논문 피인용 107 | 단일세포 재분석 후보 |
| AutoBA | 2023~ | 생물정보 분석 자동화 초기 시스템 | 언급 34건 (오탐 확인 필요) | 역사적 비교 기준 |
| [GenoMAS](https://arxiv.org/html/2507.21035) | arXiv 2025 | 유전체 데이터 다중 에이전트 | **Biomni를 독립 시험:** 유전자 기호를 표준 DB로 정규화하지 않고, 편향 탐지·보정이 없다고 보고. 단 경쟁 시스템의 평가 | Biomni 반증의 한 근거 |
| MR-MAS | Bioinformatics 2026 | 종단간 MR 다중 에이전트 | Europe PMC 표본에서 발견. 미판독 | **MR 자동화 직접 후보.** 3회차 판독 |
| An open agentic AI co-scientist | Nature Medicine 2026 | 임상·생의학 개방형 co-scientist | 표본에서 발견. 미판독 | 3회차 판독 |
| Assessment of LLMs on basic bioinformatics tasks | Bioinformatics 2026 | 다단계 추론·코드 작성 독립 평가 | 표본에서 발견. 미판독 | **독립 평가라 가치 높음.** 3회차 판독 |

### Paper2Agent의 논문 수치 (자기 보고)

[Nature 2026](https://www.nature.com/articles/s41586-026-11044-y)에 따르면 다음과 같다.
- 계산생물학 논문 100여 편 중 74편에서 작동하는 에이전트를 만들었다.
- 도구 599개를 제안했고, 그중 593개가 검증을 통과했다.
- AlphaGenome 과제에서 Paper2Agent는 튜토리얼 질의 98.7%, 새 질의 100%를 맞혔다. 같은 과제에서 원 저장소를 가리킨 Claude Code는 82.7%, Biomni는 37.3%였다.

**주의:** 비교 실험을 Paper2Agent 팀이 직접 했다. 그래도 "같은 모델에 논문 코드를 검증된 도구로 감싸 주면 정확도가 오른다"는 방향은 SkillsBench(독립)의 결론과 일치한다.

### 기초모델 (AI가 조작하는 대상이자 비교 대상)
- scGPT·Geneformer: 많이 쓰이지만, zero-shot에서 단순 기준선에 지는 독립 결과가 있다 (위 결과 4번).
- AlphaGenome: 2025년 출시, 언급 269건 중 36%가 프리프린트. 아직 판정 이르다. DeepMind science-skills가 이것을 감싼다.

### AI가 조작하는 기존 도구 (검증의 바탕, 근거 등급 A)
TwoSampleMR, coloc, SuSiE, Scanpy, Seurat, nf-core, Snakemake, GEOquery. 위 측정표 참조.
- [Seqera MCP](https://docs.seqera.io/platform-cloud/seqera-mcp/): nf-core 모듈 검색, Nextflow 실행, SRA/ENA/GEO 조회를 MCP로 연다. AI가 **검증된 파이프라인을 고르고 실행**하게 하는 구조다.
- LLM이 만든 워크플로를 nf-core·Galaxy 기준선과 비교한 독립 평가가 있다 ([arXiv 2507.20122](https://arxiv.org/html/2507.20122v2)).

### 기사·현직자 의견 (2회차 수집분)
- Nature 뉴스: ["Watch out, AlphaFold: Claude and ChatGPT's new biology skills wow scientists"](https://www.nature.com/articles/d41586-026-03836-z), ["AI agents run this automated biology lab"](https://www.nature.com/articles/d41586-026-03552-8), [Science in the age of agentic AI (특집)](https://www.nature.com/collections/dgghddeiag). 특집의 요지는 이렇다: AI가 가설·실험 설계·분석을 해도 "무엇이 말이 되는지는 사람이 정한다."
- Reddit·Biostars의 원 스레드는 2회차에도 검색엔진으로 잡히지 않았다. 축 2-5에서 사이트 내 검색으로 직접 수집해야 한다.

## H. 3회차: 논문 인용 역추적 (축 1-2, 2026-11-30)

### 방법
1. 씨앗 논문 10편([seeds.tsv](scripts/seeds.tsv)): Biomni, BixBench, Paper2Agent, SkillsBench, GeneAgent, AI co-scientist, CellAgent, LAB-Bench, MRAgent, Kosmos
2. OpenAlex에서 이 10편을 인용한 논문 **2,570편** 수집 ([citers.py](scripts/citers.py) → [round3/r3_citers.tsv](round3/r3_citers.tsv))
3. 씨앗을 4~5편씩 함께 인용한 **허브 논문**을 골라 초록 17편 판독 ([round3/r3_abstracts.md](round3/r3_abstracts.md))
4. 제목에서 시스템 이름 후보 793개 추출 → 생물 분야 신규 후보만 출판 근거 측정 ([evidence_2026-11-30_r3.tsv](evidence_2026-11-30_r3.tsv))

**측정 버그 2호:** OpenAlex가 API 키 없는 cursor 페이지 넘김을 막아서(2쪽부터 401), 피인용 200 이상 씨앗이 200편에서 잘렸다. 수집 수가 정확히 200으로 반복돼서 발견했고, page 번호 방식으로 고쳤다. 해석 규칙 7(측정 도구도 검증한다)이 다시 작동했다.

### 판정을 바꾼 독립 평가 (허브 논문 판독)

| 논문 | 결과 | 바뀐 판단 |
| --- | --- | --- |
| [AI scientists produce results without reasoning scientifically](https://doi.org/10.48550/arxiv.2604.18805) (arXiv 2026, 피인용 48) | 8개 분야 25,000회 이상 실행. 설명 분산 중 모델의 추론 능력 41.4%, 과제 범위 30.1%, 스캐폴드 1.5% (모델 GPT-4o·Claude Sonnet 4.5·GPT-OSS, 스캐폴드 ReAct·구조화 호출, 화학 중심). 실행 기록의 68%가 증거를 무시했고, 반증에 따른 믿음 수정은 26%뿐. 결과만 보는 평가로는 못 잡는다 | **모델 > 구조.** 구조는 성능이 아니라 검증 가능성을 위해 쓴다 |
| [BixBench3](https://doi.org/10.48550/arxiv.2608.25286) (2026) | 과제 20개, 모델 13개. 점수 0.00~0.48. 최고점 에이전트가 토큰을 더 적게 쓰고 더 쌌다. 100 GB 이상 데이터에서 0.10 | **오래·많이 돌리기 ≠ 성과** |
| [SWE-Skills-Bench](https://doi.org/10.48550/arxiv.2603.15401) (2026, 피인용 114) | 스킬 98개를 넣기 전후로 3,920회 비교. 92개는 유의한 효과 없음. 평균 76.6% → 76.9%. 도움 된 스킬은 에이전트가 빠뜨릴 절차를 채운 것(최대 +17.7). 해로운 스킬은 자기 템플릿에 에이전트를 묶었다(최대 −17.0) | SkillsBench(+16.2)와 상충. **스킬은 하나씩 전후 비교 후 채택** |
| [SkillJect](https://doi.org/10.48550/arxiv.2602.14211) (2026, 피인용 71) | SKILL.md를 고쳐 쓰고 보조 스크립트에 악성 코드를 숨기는 독성 스킬 자동 생성 | **별 0~6 저장소 스킬 대량 설치 금지.** 스크립트는 읽고 설치 |
| [Verification Gap 서베이](https://doi.org/10.48550/arxiv.2608.05179) (2026) | 실행 가능 시스템 24개 중 83%가 코드 공개, 38%만 시드·실행 기록 공개. 외부 검증된 루프 내 판정기(oracle)를 보인 시스템은 없음 | 판정 기준 V 칸 강화 |
| [FEV 틀](https://doi.org/10.1093/bib/bbag650) (Brief Bioinform 2026) | 319개 사례에서 재실행 가능성·전향적 검증이 드묾 | 평가 기준에 추가 (위) |
| [Ideation-Execution Gap](https://doi.org/10.48550/arxiv.2506.20803) (ICLR 2026, 피인용 120) | 전문가 43명이 각각 100시간 이상 아이디어를 실행. LLM 아이디어는 실행 후 점수가 사람 아이디어보다 크게 떨어졌고, 일부 지표에서는 순위가 뒤집혔다 | **가설 생성 루프(co-scientist류) 하향** |
| [NatureBench](https://doi.org/10.48550/arxiv.2606.24530) (2026) | Nature 계열 논문 90개 과제. 최강 모델도 17.8%에서만 SOTA 초과. 성공은 대부분 익숙한 지도학습 문제로 바꾸는 "방법 번역"에서 나왔다 | 재현은 되지만 발견은 드물다 |
| [BAISBench](https://doi.org/10.1093/bioinformatics/btag227) (Bioinformatics 2026) | 단일세포 데이터 15개 + 논문 41편에서 뽑은 193문항. 대학원 수준 생물정보학자 5명과 비교. 완전 자율 발견에는 못 미침 | 단일세포 재분석의 독립 기준선 |
| [HeurekaBench](https://doi.org/10.48550/arxiv.2601.01678) (ICLR 2026) | 단일세포 에이전트 비교. 비평(critic) 모듈이 오픈소스 모델 에이전트의 부실 답변을 최대 22% 개선 | 검증 모듈 효과의 독립 근거 (부분) |
| [Rosalind 평가](https://doi.org/10.1093/bioinformatics/btag749) (Bioinformatics 2026) | Rosalind 104문항, 사람 68,760명과 비교. GPT-5.2 77%, 그다음 Claude Sonnet 4.6. 최신 모델이 일부 범주에서는 초기 모델보다 낮음 | 모델 선택은 과제 범주별로 시험해야 한다 |

### 새로 찾은 도구 (1·2회차에 없던 것)

| 도구 | 게재 | 저장소 (별 · push · 라이선스) | 출판 근거 | V 칸 (검증) | 판정 |
| --- | --- | --- | --- | --- | --- |
| [SpatialAgent](https://doi.org/10.1101/2025.04.03.646459) | bioRxiv 2025 | [Genentech/SpatialAgent](https://github.com/Genentech/SpatialAgent) 226 · 2026-09 · MIT | 언급 15, 피인용 중앙값 6, 원논문 97 | **전향적 실험:** 100유전자 패널을 직접 설계, 21개 표본 420만 세포에 적용. 주장 감사 모듈 | **C+, 설계 모범.** 공간전사체 전용 |
| [OpenScientist](https://doi.org/10.1038/s41591-026-04808-6) | Nature Medicine 2026 | [openscientist-io/openscientist](https://github.com/openscientist-io/openscientist) 143 · 2026-11-29 · Apache-2.0 | 언급 2 (출시 직후) | 숨겨진 평가 코호트로 생존 모델 검증, 외부 코호트 검증, 사전 지정 블라인드 비교. 오픈 모델로 망 분리 실행 가능 | **C, 설계 모범.** 범용 데이터 분석에 가장 가까움 |
| [CellVoyager](https://doi.org/10.1038/s41592-026-03029-6) | Nature Methods 2026 | [zou-group/CellVoyager](https://github.com/zou-group/CellVoyager) 277 · 2026-06 · MIT | 원논문 85. **언급 111건은 오탐** (요코가와 현미경 이름, 표본 12편 중 11편) | 초록 미수록, 미판독 | C. 4회차 판독 |
| [MR-MAS](https://doi.org/10.1093/bioinformatics/btag722) | Bioinformatics 2026 | Zaiwen/MR-MAS (API 한도로 미확인) | 언급 3 | 반복 실행·모델 간 추정치 일관성 보고 (재현성 V2). 문헌 신호 재현 | C. **원고 작성까지 자동화** → 양산 논문 위험 (2회차 E6) |
| [Virtual Biotech](https://doi.org/10.1126/science.aeg6779) | Science 2026 | [harrisongzhang/TheVirtualBiotech](https://github.com/harrisongzhang/TheVirtualBiotech) 162 · 2026-09 · MIT | 언급 7, 원논문 30 | 에이전트 37,000개로 임상시험 55,984건 주석. 세포 유형 특이 표적 약물의 시판 도달 48%↑ | C. 약학과 직결, 관찰 연구 수준 |
| TxGemma | arXiv 2025 (Google) | — | 언급 18 | — | C. 치료제 특화 모델 |

새 벤치마크: [BaisBench](https://github.com/EperLuo/BaisBench) (13 · MIT), [HeurekaBench](https://github.com/mlbio-epfl/HeurekaBench) (22 · MIT), [LABBench2](https://github.com/EdisonScientific/labbench2) (70 · CC-BY-SA), [NatureBench](https://github.com/FrontisAI/NatureBench) (145 · MIT). 벤치마크는 대부분 arXiv에 있어 Europe PMC 언급이 0이다 (해석 규칙 6).

### E5 본문 판독: Biomni (오픈액세스 전문 63편 중 최근 15편)

[context.py](scripts/context.py)로 본문에서 "Biomni"가 든 문장을 뽑아 분류했다.

| 분류 | 편수 | 예 |
| --- | --- | --- |
| U 실제 분석에 사용 | 5 | Sci Adv(이미지 정량), J Biol Chem(상동 단백질 탐색 후 수작업 큐레이션), Brief Bioinform("실험 설계와 실행에 사용"), Int J Mol Sci(분석 코드 초안·검토), Plant Physiol(용도 불명확) |
| U' 글쓰기 보조 | 2 | Int J Mol Sci 리뷰, Molecules — 문법·문체 교정 |
| B 비교 대상 | 3 | Paper2Agent(37.3%), MR-MAS, Speak to a Protein |
| R 리뷰·언급만 | 5 | Cell Rep Med, npj Drug Discov, Patterns, Adv Sci, Rosalind 평가 |
| S 개발팀 / X 오탐 | 0 | — |

- **독립 사용률:** 실제 분석 5/15 = 33%. 비교 대상까지 포함하면 8/15 = 53%.
- **해석:** 2회차에 C로 매긴 것은 낮았다. 습식 실험 연구자들이 'Biomni Lab' 플랫폼(Phylo)을 분석 일부에 실제로 쓰고 있다. 다만 쓰임새가 이미지 정량, 서열 탐색, 코드 초안 같은 **보조 작업**이다. 독립 비교 점수는 낮다(Paper2Agent 과제 37.3%). → **근거 등급 C → B로 올림.** E7 반증은 유지한다.
- **방법상 교훈:** 초록만 보면 이 사용이 안 보인다. Biomni는 대부분 방법(Methods)이나 감사의 글에 나온다. E5는 본문으로 해야 한다 (축 2-11 신설).

### E5 본문 판독: Claude Code (오픈액세스 전문 323편 중 최근 12편, 문장 추출 10편)

| 분류 | 편수 | 예 |
| --- | --- | --- |
| U 분석 코드·파이프라인에 사용 | 9 | CPT: Pharmacometrics & Syst Pharm(가상 환자 IL-6 민감도 분석), NAR Genom Bioinform(CLIP-seq 분석 도구 개발), Neuroimage Rep(분석 파이프라인 구현·실행), Biofilm(R 통계·시각화), J Cheminform, MethodsX 외 |
| U' 글쓰기 보조만 | 1 | Nutrients |
| B / R / S / X | 0 | — |

- **독립 사용률 9/10.** 리뷰 언급이 아니라 "AI 사용 선언" 절에서 실제 코드 작성 도구로 적혀 있다. 2026년 오픈액세스 전문에서만 323편이다.
- **해석:** 범용 코딩 에이전트는 이미 생명과학 논문의 **분석 코드 층**에 들어와 있다. 생의학 전용 에이전트(Biomni)보다 사용 폭이 넓다. 그런데 이 논문들 어디에도 AI가 쓴 코드를 어떻게 검증했는지는 적혀 있지 않다(V 칸 공백).
- **근거 등급: 사용은 B 이상.** 단 검증 근거는 없다. 결론 1(기반 모델이 핵심)과 결론 2(AI가 기존 도구를 조작)가 현장에서 이미 이렇게 쓰이고 있다는 관찰 근거다.
- 약학과 연결: 약동학 학술지(CPT:PSP)에서 Claude Code로 민감도 분석을 한 사례가 있다. 이 저장소의 pharmacometrics 학습과 바로 이어진다.

### 역추적이 보여준 지형
- 인용 논문 2,570편 중 **스킬 연구가 큰 무리**를 이룬다: SkillOpt, Trace2Skill, CoEvoSkills, SoK Agentic Skills, SkillJect, SkillAttack. 자기 진화 스킬(검증과 함께 스킬을 스스로 고침) 주장이 많지만, SkillsBench는 "AI가 스스로 만든 스킬은 평균 효과 없음"이었다. **검증기가 붙은 자기 진화인지**가 갈림길이다. 4회차 이후 확인할 축이다.
- 허브 논문 상위권은 대부분 **리뷰와 벤치마크**다. 이 분야는 시스템보다 평가 쪽이 빠르게 늘고 있다. 독립 근거가 쌓이는 중이라는 뜻이다.

## I. 4회차: 기반 모델 비교 (축 2-9, 2026-11-30)

### 방법
독립 평가 논문의 전문을 받아 모델별 결과를 직접 읽었다 ([tables.py](scripts/tables.py) · 원문 텍스트 [round4/](round4/)). 판독한 논문은 BixBench3, LABBench2, "AI scientists produce results without reasoning scientifically", Rosalind 평가(초록)다.

### BixBench3: 생물정보 연구 규모 과제의 모델 비교 ([arXiv 2608.25286](https://doi.org/10.48550/arxiv.2608.25286))

과제 20개, 모델 13개, 완료 실행 260회, 채점 산출물 1,794개다. 점수는 원논문 산출물과 **과학적 해석이 같은 산출물의 비율**이며, 전문가 검토로 기준을 맞췄다. 제작은 FutureHouse/Edison(BixBench 원팀)이다.

| 모델 | 평균 점수 | 비고 |
| --- | --- | --- |
| GPT 5.6 Sol | 0.48 | 1위. 비용·효율 경계(Pareto) 4개 모두에 포함 |
| Kimi K3 | 0.47 | 비슷한 성능의 모델보다 비용 약 58% 적음 |
| GLM 5.2 | 0.46 | 오픈 가중치 계열 |
| Claude Opus 4.8 | 0.46 | 효율 경계에는 하나도 못 듦 |
| Claude Opus 5 | 0.41 (7위) | 과제 3개에서 **출력 형식 계약 위반**. 그 3개를 빼면 0.455로 2위 (GPT 5.6 Sol 0.458) |
| Claude Haiku 4.5, Gemini 3.1 Flash Lite | — | 효율 경계 4개 모두에 포함 (싸고 빠름). Flash Lite는 점수 0.00 |

- **비용 차이 367배.** 과제당 최소 $0.35, 최대 $129.14다. 최고 성능은 중간 수준의 토큰·시간·턴에서 나왔다.
- **실패 양상:** 점수가 낮은 실행에서 조기 종료가 2.0배, 같은 시도 반복 루프가 2.2배 많았다. 최상위 65회 중 조기 종료는 1회, 반복 루프는 0회였다.
- **어려워지는 조건:** 분석 깊이 3단계 이상에서 통과율이 0.24로 떨어졌고, 원자료 100 GB 초과 과제에서 점수가 0.10이었다. 신경과학·세포생물학 과제가 가장 어려웠다.
- **저자 스스로 밝힌 한계:** 과제마다 방법 계획을 줬다. 그래서 이 점수는 "정해진 파이프라인을 실행하는 능력"이지, 무엇을 분석할지 고르는 능력이 아니다.

### "과학적 추론" 분석 논문: 3회차 수치의 정확한 뜻 ([arXiv 2604.18805](https://doi.org/10.48550/arxiv.2604.18805))

- 시험한 모델은 GPT-4o, Claude Sonnet 4.5, GPT-OSS-120b의 3개, 스캐폴드는 ReAct와 구조화 도구 호출의 2개다. 분야는 분자 시뮬레이션, 분광 구조 해석 등 **화학 중심 8개**다.
- 설명된 분산: **모델의 추론 능력 41.4%, 과제 범위 30.1%, 스캐폴드 1.5%, 장황함 0.1%.** 3회차에 "기반 모델 41.4%"라고 쓴 것을 이렇게 바로잡는다.
- 성공한 실행 기록을 미리 넣어 주는 극단적 스캐폴드 개입은 **워크플로 실행은 살렸지만 가설 기반 추론은 살리지 못했다.**
- 유전체 분야에 대한 함의: 모델이 중요하다는 방향은 옮길 수 있다. 그러나 "구조는 1.5%"라는 숫자를 그대로 옮기면 과장이다. 모델 3개, 스캐폴드 2개, 화학 분야에서 나온 값이기 때문이다.

### LABBench2: 도구를 붙이면 무엇이 좋아지나 ([arXiv 2604.09554](https://doi.org/10.48550/arxiv.2604.09554))

모델별 숫자는 그림으로만 실려 있어 뽑지 못했다. 본문의 결론은 셋이다.
- 문헌 검색 과제는 웹 검색·코드 실행 도구를 붙이면 크게 좋아진다.
- **서열 조작 과제**(프라이머 설계, 특정 부분서열 찾기)는 모든 모델이 가장 낮다. 개념은 쉬워도 문자열이 정확해야 하기 때문이다. → 서열 작업은 모델에게 직접 시키지 말고 검증된 도구(Biopython 등)를 호출하게 한다. 결론 "AI가 A등급 도구를 조작한다"의 또 다른 근거다.
- 긴 논문 안에서 필요한 그림·표를 찾는 단계에서 점수가 가장 크게 떨어진다.

### Rosalind 평가 ([Bioinformatics 2026](https://doi.org/10.1093/bioinformatics/btag749), 초록만)
GPT-5.2가 104문항 중 80개(77%)로 1위였고, 그다음이 Claude Sonnet 4.6이었다. 최신 모델이 일부 범주에서는 초기 모델보다 낮았다.

### 4회차 결론

1. **모델 선택은 문헌으로 끝낼 수 없다.**
    - 상위 모델 4개가 0.46~0.48로 붙어 있다.
    - 과제마다 순위가 바뀐다.
    - 지금 쓸 수 있는 최신 모델은 아직 벤치마크에 없다.
    - → [직접 비교 과제](round4/model-comparison-task.md)를 설계했다. 실행은 축 2-7에서 한다.
2. **같은 모델이라도 형식 지시를 어기면 실사용에서는 실패다.** Claude Opus 5 사례가 그렇다. 지시문에 출력 형식 계약을 넣고, 그것부터 채점한다.
3. **비싼 모델 = 좋은 결과가 아니다.** 비용 차이는 367배였지만 최고 점수는 중간 비용에서 나왔다. 첫 비교에는 싼 모델(Haiku급)도 반드시 넣는다.
4. **실패 신호를 감시하면 싸게 걸러낼 수 있다.** 조기 종료와 같은 시도 반복은 저점수의 표지다. 긴 실행에서는 이 두 신호가 보이면 중단하고 다시 시작하는 규칙을 둔다.

## J. 5회차: 본문 판독과 MR 논문의 질 (축 2-2·2-11·4-1, 2026-11-30)

### E5 본문 판독 (오픈액세스 전문, 최근순 표본)

| 도구 | 판독 편수 | U 실제 사용 | B 비교 | R 언급만 | X 오탐 | 독립 사용률 | 판정 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| Claude Code (3회차) | 10 | 9 (+글쓰기 1) | 0 | 0 | 0 | 90% | B |
| Biomni (3회차) | 15 | 5 (+글쓰기 2) | 3 | 5 | 0 | 33% | B |
| GeneAgent | 10 | 4 | 2 | 3 | 1 | 40% | C → **B** |
| scGPT | 10 | 1 | 3 | 6 | 0 | **10%** | B → **C** |
| bioSkills | 10 (제목) | 0 | 0 | 0 | 대부분 | 0% | C → **D** |

- **GeneAgent:** 습식 실험 논문(Philos Trans B, FEBS Open Bio, J Biol Chem, Adv Sci)이 유전자 집합 해석에 NIH 웹 데모를 실제로 썼다. 쓰기 쉬운 웹 도구라서 실사용이 생겼다. 오탐 1편은 다른 연구의 서브에이전트 이름이 "GeneAgent"였다.
- **scGPT:** 2회차 가설이 확인됐다. 언급의 대부분이 리뷰 소개이거나 **넘어서야 할 비교 기준선**이다. 실제 분석에 쓴 논문은 10편 중 1편(SCANet 연동)뿐이었다. 원논문 피인용 2,169는 사용을 뜻하지 않는다.
- **bioSkills:** "BioSkills"는 생명과학 교육의 역량 틀 이름이기도 하다. 측정된 28건은 거의 다 그쪽이다. 이 스킬 모음의 출판 근거는 없다(D). 본문 판독 결과, 실제 언급은 ChromSkills 논문이 선행 사례로 인용한 1건뿐이었다(R). 나머지는 교육 용어 "BioSkills Guide"와 수술 실습 용어 "bioskills"였다(X). 대신 표본에서 새 도구 **ChromSkills**(Genome Biology 2026, 염색질 데이터 분석 스킬 기반 에이전트)를 찾았다. 6회차 이후 확인한다.

### E6: TwoSampleMR을 쓴 논문의 질 ([mr_quality.py](scripts/mr_quality.py) · [round5/mr_quality.tsv](round5/mr_quality.tsv))

2025~2026년 Europe PMC에서 TwoSampleMR 또는 MR-Base를 언급한 논문 **5,164편**을 대상으로 했다. 본문에 보완 근거 신호어가 있는지 셌다.

| 신호 | 편수 | 비율 |
| --- | --- | --- |
| colocalization | 1,224 | 24% |
| 독립 코호트 반복 (replication/validation cohort) | 527 | **10%** |
| 약물 표적·cis-MR | 901 | 17% |
| 다변수 MR | 992 | 19% |
| 습식 실험 단어 (in vitro, knockdown 등) | 1,604 | 31% |
| STROBE-MR 언급 | 1,310 | 25% |
| 신호어 하나도 없음 | 1,417 | **27%** |
| 대형·고속 게재 학술지 9곳 | 1,222 | 24% |
| 상위 학술지 7곳 합계 (Nat Genet, Nat Commun, Circulation, Eur Heart J, BMJ, PLoS Genet, AJHG) | 113 | **2%** |

해석:
- **이 숫자는 상한이다.** 신호어가 있다고 제대로 했다는 뜻이 아니다. 습식 실험 단어는 서론에서도 나온다.
- 그래도 27%는 보완 근거 단어조차 없다. 독립 반복은 10%뿐이다. 2회차에 인용한 사설들("표준 2SMR만으로는 거절")에 비추면, **TwoSampleMR 논문 넷 중 하나 이상은 학술지가 거절 대상으로 지목한 형태**다.
- 1차 집계에서는 FinnGen을 '반복' 신호에 넣어 55%로 부풀렸다. FinnGen은 결과 GWAS의 흔한 출처일 뿐 반복이 아니어서 따로 뺐다(참고: 50%). 해석 규칙 7이 세 번째로 작동했다.
- **시간 비교 (2018–2020 대 2025–2026):**

  | | 2018–2020 | 2025–2026 |
  | --- | --- | --- |
  | 논문 수 | 402 (연 134) | 5,164 (연 약 2,580, 약 19배) |
  | 신호어 없음 | 51% | 27% |
  | STROBE-MR 언급 | 2% | 25% |
  | 상위 학술지 7곳 | **14%** | **2%** |
  | 대형·고속 학술지 9곳 | 14% | 24% |

  **보고 형식은 좋아졌지만**(체크리스트·colocalization 언급 증가) **상위 학술지에 실리는 비율은 7분의 1로 줄었다.** 형식 신호어는 이미 흔해져서 가치를 가르지 못한다. 가르는 것은 독립 반복(9%→10%, 거의 그대로)처럼 실제로 비용이 드는 근거다.
- **함의:** TwoSampleMR의 근거 등급 A는 도구 자체의 신뢰도다. 그 도구로 나온 논문의 가치는 별개다. AI로 MR을 반복할 때 가치를 만드는 것은 위 표의 **아래쪽 신호**(colocalization, 독립 반복, 약물 표적)를 기본값으로 넣는 것이다. 이것이 4-1 축의 답이다.

## K. 6회차: 검증 설계 코드 판독 (축 3-14, 2026-11-30)

3회차에 "검증 설계 모범"으로 올린 두 시스템의 코드를 직접 읽었다. 얕은 복제만 하고 실행하지 않았다. 판독한 커밋은 OpenScientist `6e55ba6`, SpatialAgent `521ea03`이다.

### 발견: 논문의 검증 ≠ 소프트웨어의 검증

| | 논문이 보고한 검증 | 소프트웨어에 내장된 검증 |
| --- | --- | --- |
| [SpatialAgent](https://github.com/Genentech/SpatialAgent) | 전향적 Xenium 실험 (V4) — **사람이 설계하고 수행** | `verification_subagent` (`spatialagent/tool/subagent.py`): **LLM이 판정**한다. 근거는 세 가지다. ① 그림 **앞에서부터 5개**(파일 이름순)를 시각 LLM이 본다. ② CSV **앞에서부터 5개**의 첫 숫자 열 3개 최솟값·최댓값·평균만 본다. ③ 마지막 관찰 10개를 본다. 결정적 재계산은 없다 |
| [OpenScientist](https://github.com/openscientist-io/openscientist) | 숨겨진 평가 코호트, 외부 코호트, 사전 지정 블라인드 비교 (V4) — **사람이 설계** | **지시문과 스킬로 규율**한다. `skills/workflow/result-interpretation`: p<0.05와 효과 크기, 문헌 대조를 요구한다. 다중검정 보정은 "검정이 약 20개를 넘으면" 적용하라고 되어 있다. 각 발견은 `update_knowledge_state`에 근거 칸과 함께 기록된다. `orchestrator/provenance.py`는 버전 정보만 남긴다 |

**판정:** 두 시스템의 V4는 **연구 설계의 성과이지 도구의 기능이 아니다.** 도구가 내장한 검증은 E 칸(주장과 저장된 산출물 대조)이나 V1~V2 수준이다. 3회차 추천표에서 V4를 도구 칸에 적은 것은 과대평가였다. 추천표에서 "논문 V4 / 내장 V1~2"로 나눠 적는다.

### 구조적 약점: 반복 가설 루프는 숨은 다중검정이다

OpenScientist류의 루프는 같은 데이터에서 반복마다 가설을 세우고 p<0.05로 판정한다. 그런데 다중검정 보정은 "한 번에 20개 이상 검정했을 때"만 켜진다. 반복 사이에 누적된 검정 수는 보정에 들어가지 않는다.
- 이것이 1회차에 인용한 Luo et al.의 "사후 선택 편향"이 생기는 통로다. 2회차 NHANES 양산 논문의 구조와도 같다.
- OpenScientist 논문은 이 문제를 **루프가 보지 못한 숨겨진 코호트**로 막았다. 즉 막은 것은 코드가 아니라 연구자의 설계였다.

### 내 연구에 가져갈 설계 원칙 (4회차 비교 과제와 연결)

1. **결정적 검사기를 먼저 만든다.** 보고서의 숫자를 출력 파일에서 다시 계산해 맞춰 본다. LLM 판정은 그다음 보조로만 쓴다. ([과제 G7](round4/model-comparison-task.md))
2. **보류 데이터는 루프 시작 전에 봉인한다.** 독립 코호트나 다른 GWAS 출처를 미리 떼어 두고, 루프가 끝난 뒤 한 번만 연다.
3. **음성 대조를 몰래 섞는다.** 효과 0이 정답인 입력을 넣어, 결과를 끼워 맞추는지 본다. ([과제 G5](round4/model-comparison-task.md))
4. **루프 전체의 검정 수를 센다.** 반복마다 몇 번 검정했는지 기록하고, 보정은 그 누적 수로 한다.

## L. 8회차: 현직자 의견 (축 2-5, 2026-11-30)

### 먼저 밝힐 한계: 접근 경로가 막혀 있다
- **Reddit:** 검색 도구가 접근 자체를 거부한다(크롤러 차단). 1~2회차에 r/bioinformatics 원 스레드를 못 찾은 원인이다.
- **Biostars:** 페이지가 403으로 막혔다. 검색 결과 요약만 얻었다.
- **Hacker News:** 스레드 3개 중 1개만 원문이 열렸다.
- → 이 축은 자동 수집으로는 한계가 있다. **사용자가 브라우저로 직접 읽고 표본을 붙여 넣는 방식**이 필요하다 (아래 분류표 형식을 그대로 쓰면 된다).

### 원문 판독: Hacker News "Claude discovers a novel enzyme system with CRISPR-like repeats" ([스레드](https://news.ycombinator.com/item?id=49820134), 댓글 약 805개)
원문으로 읽은 구간(전체의 약 20%)의 실질 의견 17개를 분류했다.

| 입장 | 개수 | 대표 의견 |
| --- | --- | --- |
| 부정 (과장, 새롭지 않음, 위험) | 7 | "후보를 찾았을 뿐 기능은 입증 안 됨", "기존 생물정보 도구와 비교하지 않았다", 생물학은 빠른 피드백 고리가 없어 수학보다 어렵다 |
| 검증 (확인 부담) | 5 | "검증되기 전엔 남에게 가치가 거의 없다", "Claude는 실험을 안 했다. DB를 검색하고 분석했다", "커밋은 사람이 하라, 검토가 쉬워진다" |
| 긍정 | 3 | Claude Science 사용자: "결합 부위 주변 DNA 패턴 찾기를 매우 잘한다" |
| 혼합 | 2 | 같은 사용자: "추적 가능하게 하려면 추가 작업이 많다" |

**실사용자의 목소리가 가장 쓸모 있다.** 직접 써 본 사람(a_bonobo)이 세 가지를 동시에 말했다.
- 잘한다: DNA 패턴 찾기를 매우 잘한다.
- 부담이 크다: 추적 가능성을 확보하는 데 추가 작업이 많다.
- 따라가기 어렵다: "무엇을 하는지 따라가며 검증하기가 버겁다."

6회차 결론(검증기는 내가 만든다)과 같은 이야기다.

### 검색 요약으로만 확인한 의견 (원문 미확인, 참고용)
- HN Biomni 스레드: "Claude Code는 생의학 틈새 지식이 없어 그때그때 PubMed를 뒤져야 한다" 대 "코딩할 줄 아는 과학자는 Claude Code를 자기 도구에 연결해 쓸 것".
- Biostars: "코딩은 모델끼리 비슷하고, 문헌 검토는 Claude가 낫다. 늘 참고문헌을 요구하라." 다른 사용자는 단순한 염기서열 → 아미노산 번역부터 틀렸다고 보고했다. 4회차 LABBench2의 "서열 조작이 가장 약함"과 일치한다.

### 이 회차에서 새로 걸린 문헌 (6회차 이후 확인)
- GenoMAS 비교표: Sonnet 4 기반 Claude Code는 Biomni보다 낮았지만, Sonnet 5 기반에서는 크게 앞섰다 → **같은 도구도 모델 세대에 따라 순위가 뒤집힌다** (4회차 결론 1의 추가 근거).
- HeurekaBench: BixBench-Agent와 Biomni가 CellVoyager보다 높았다.
- 새 벤치마크: [OmicsBench](https://arxiv.org/pdf/2610.21074), [Are We Measuring Scientific Intelligence?](https://arxiv.org/pdf/2610.04915).

## M. 7회차: 데이터 소스 (축 3-6, 2026-11-30)

검증기를 만들려면 **보류 데이터와 독립 반복용 데이터**가 필요하다(6회차 원칙 2). 그래서 데이터 소스를 "어떤 검증을 가능하게 하나"로 분류했다. 근거 수치는 [evidence_2026-11-30_r7.tsv](evidence_2026-11-30_r7.tsv)이다.

| 소스 | 언급 (연평균) | 언급 논문 피인용 중앙값 | 접근 방식 | 내 연구에서 맡는 검증 |
| --- | --- | --- | --- | --- |
| [GTEx](https://gtexportal.org) | 38,572 (3,214) | 1,644 | 웹·다운로드 | 조직별 eQTL → colocalization |
| [GWAS Catalog](https://www.ebi.ac.uk/gwas/) | 10,454 (1,045) | 807 | 요약통계 다운로드·API | 노출·결과 GWAS 출처, 문헌 대조 |
| [FinnGen](https://www.finngen.fi) | 10,187 (1,455) | 238 | 요약통계 공개 다운로드 | **독립 반복용 결과 데이터** (영국 바이오뱅크와 표본이 겹치지 않음) |
| [OpenGWAS](https://api.opengwas.io/api/) | 3,786 (541) | 71 | API. **JWT 토큰 필수(14일 유효), 사용량 한도, 초과 시 429** | 2SMR 기본 입력 |
| deCODE pQTL | 2,835 (473) | 114 | 다운로드 (위치는 미확인) | 단백체 MR의 **두 번째 독립 출처** |
| [eQTLGen](https://www.eqtlgen.org) | 2,376 (297) | 200 | 다운로드 | 혈액 eQTL → cis-MR 도구 변수, coloc |
| [Open Targets](https://platform.opentargets.org) | 2,147 (215) | 541 | 웹·GraphQL API | 표적의 유전·약물 근거 교차 확인 |
| [CELLxGENE Census](https://registry.opendata.aws/biohub-cellxgene-census/) | 1,215 (203) | 112 | Python·R API (TileDB-SOMA, 계정 불필요) | 단일세포 재분석, 세포 유형 특이성 확인 |
| [UKB-PPP](https://registry.opendata.aws/ukbppp/) | 957 (239) | 23 | Synapse(syn51364943) 또는 AWS Open Data, CC BY | 단백질 2,923개 pQTL → 약물 표적 MR |
| ARCHS4 | 725 (81) | 87 | 다운로드 (접근 방식 미확인) | 대량 RNA-seq 발현 대조 |
| Pan-UKB | 401 (67) | 31 | 다운로드 | 다중 조상 반복 |
| [recount3](https://doi.org/10.1186/s13059-021-02533-6) | 176 (29) | 11 | R/Bioconductor (75만 표본, 균일 처리) | 공개 RNA-seq 재분석 |

### 판정
- 모두 근거 등급 A~B다. **데이터 소스는 도구보다 훨씬 검증된 층이다.** 연구의 차별점은 데이터 접근이 아니라 조합에서 나온다.
- **MR 삼각검증 조합 (5회차 E6의 답):** 노출 GWAS(OpenGWAS·GWAS Catalog) → 결과는 서로 다른 두 코호트(영국 바이오뱅크 계열 + **FinnGen**) → 같은 위치의 eQTL·pQTL 신호가 같은 변이인지 확인(**eQTLGen·GTEx·UKB-PPP·deCODE**와 coloc) → 약물 표적 근거 교차(**Open Targets**). 이 조합은 2025~2026년 논문에서 10%뿐이던 '독립 반복'과 24%뿐이던 'colocalization'을 기본값으로 넣는다.
- **AI 루프에 중요한 운영 사실:** OpenGWAS는 사용량 한도가 있다. 토큰을 다시 발급해도 한도는 초기화되지 않는다. 에이전트가 429 오류에서 같은 시도를 반복하면, BixBench3의 실패 표지(같은 시도 반복 루프)를 그대로 밟는다. → **요약통계는 한 번 내려받아 로컬에 두고, 루프는 로컬 파일만 읽게 한다.** 토큰은 `.Renviron`에 두고 커밋하지 않는다(커밋 규칙 5).
- 표본 겹침 주의: 노출과 결과가 같은 바이오뱅크에서 오면 2SMR 추정이 편향된다. FinnGen을 결과로 쓰는 이유 중 하나다.

## N. 9회차: 현직자 의견 대량 수집 (축 2-5 보강, 2026-11-30)

### 방법
브라우저 도구가 없어서 **공식 공개 API**로 모았다 ([opinions.py](scripts/opinions.py)).
- Hacker News: Algolia 검색 API로 검색어 18개 × 최대 300건
- Stack Exchange Bioinformatics: 공식 API
- 수집하지 않은 곳: Reddit(운영 측이 AI 수집 차단), Biostars(Cloudflare 확인 페이지), Bluesky(403). **우회하지 않았다.**

거른 순서는 다음과 같다.
1. 수집 491건
2. 2025~2026년 + 생물정보 단어와 AI 단어를 모두 포함 → 107건
3. **전부 직접 읽고** 구인 글·이력서·무관 댓글을 뺌 → 실질 의견 49건

분류 원자료는 [round9/opinions_classified.tsv](round9/opinions_classified.tsv)에 있다. 댓글 번호, 링크, 입장, 직접 경험 여부, 주제를 담았다.

### 결과: 써 본 사람과 안 써 본 사람이 갈린다

| | 의견 수 | 긍정 | 검증 부담 | 혼합 | 부정 |
| --- | --- | --- | --- | --- | --- |
| **직접 써 봤다고 밝힌 사람** | 24 | **11 (46%)** | 6 (25%) | 3 | 4 (17%) |
| 경험을 밝히지 않은 사람 | 25 | 3 (12%) | 1 | 8 | **13 (52%)** |
| 전체 | 49 | 14 | 7 | 11 | 17 |

- **실사용자는 긍정적이다. 다만 그 절반 가까이가 검증 부담을 함께 말한다.** 부정 의견은 대부분 써 보지 않은 사람이 큰 주장(과장, 생물학의 벽)을 겨냥한 것이다.
- 3회차 E5(Claude Code 본문 판독 10편 중 9편 실사용)와 같은 그림이다. **현장은 이미 쓰고 있고, 쟁점은 "쓸 것인가"가 아니라 "어떻게 검증할 것인가"다.**

### 주제별 대표 의견 (번호는 분류 파일의 n)

| 주제 | 건수 | 대표 의견 |
| --- | --- | --- |
| 검증 부담 | 8 | #48 생물정보 연구 엔지니어: "우리가 신경 쓰는 건 코드가 '올바른 것'을 계산하느냐다. LLM에는 그런 보장이 없다. 없을 때도 마찬가지였다." / #27: 확률적 출력·감사 가능성·공유 가능성이 약점 → LLM이 **결정적 워크플로 컴파일러**를 구동하게 설계 / #31 생물물리학자: "빨라졌지만 내 머릿속 모델이 따라가지 못한다" / #93: LLM 세포 유형 주석을 알려진 마커 유전자로 검증 |
| 과장 회의 | 8 | #9: "Claude가 알려진 역전사효소 주변의 새 유전체 배열을 찾았다 — 담백하게 말하면 이 정도" / #72: 단일세포 아틀라스 논문들은 예전엔 머신러닝, 지금은 AI라 부를 뿐 같은 일 |
| 생물학의 벽 | 8 | #102 유전학 박사과정: AI가 더 나은 가설을 만든다는 주장의 논리 비판 / #103: 병목은 언어가 아니라 아직 모르는 생물학 |
| 코딩 가속 | 6 | #6 소프트웨어 개발자 출신 생물정보학자: "최첨단 생물학 연구의 인프라는 전부 버그투성이다. LLM으로 기초 연구가 극적으로 빨라질 것" / #95: Claude에게 단위 테스트를 배우며 "모든 글자를 이해하는지 확인한다" |
| 가드레일 오작동 | 3 | #22, #24: 최신 모델이 생물 관련 요청을 과도하게 거부해 "생물 작업에 쓸모없다" / #34: 다른 모델은 단백체·생물정보에 문제없었다 |
| 논문 양산 우려 | 2 | #23 생물정보 경력자: "학계가 공허한 논문을 쏟아내고 약탈적 학술지를 떠받치게 될 것" — 5회차 E6 수치와 일치 |
| 틈새 지식 환각 | 2 | #63: Snakemake에 없는 벤치마크 기능을 지어냈다. 전사체 정량 질문은 여전히 Stack Exchange에 묻는다 |
| Biomni 대 Claude Code | 2 | #29: 몇 시간 걸리는 HPC 작업 후 세션이 깨어나 이어 가는 장기 실행 구조가 Biomni의 장점. #32는 Biomni HPC 개발자 본인 (**이해충돌**) |
| 도구 조작 | 2 | #35: 유전 진단에 사람이 쓰던 도구들을 LLM 하네스가 조작하게 만듦 / #91: 합성생물학 라이브러리를 LLM이 밀폐 환경에서 다루기 쉬운 언어로 재구현 |

### 새로 얻은 실무 지식 (이전 회차에 없던 것)
1. **안전 가드레일의 거부도 모델 비교 항목이다.** 같은 회사 모델이라도 세대마다 생물 관련 요청 거부율이 달랐다는 보고가 있다(#22, #24, #34). → [4회차 비교 과제](round4/model-comparison-task.md)에 채점 항목 G9(정당한 분석 요청의 거부·회피)를 추가했다.
2. **틈새 도구일수록 환각이 많다**(#63 Snakemake, #76). LABBench2의 서열 조작 약점, Biostars의 번역 실패 보고와 같은 결이다. → 버전별 공식 문서를 스킬이나 컨텍스트로 넣는 것이 정답에 가깝다.
3. **결정적 하네스 설계**(#27, #91): LLM은 계획만 세우고, 실행은 결정적 워크플로가 맡는 구조다. 6회차 결론(검증기는 내가 만든다)의 현장 버전이다.

### 한계
- HN은 소프트웨어 개발자가 많은 곳이라 생물학자 표본이 적다. Stack Exchange에서는 관련 글이 15건뿐이었다.
- 입장 분류는 한 사람(Claude)이 한 것이다. 경계 사례(혼합 대 검증)는 다르게 볼 수 있다. 분류 파일로 다시 확인할 수 있다.
- Reddit과 Biostars는 여전히 빠져 있다. 직접 붙여 넣어 주시면 같은 표에 추가한다.

## G. 일반 방법론 스킬 (분야 무관, 재현성 향상)

- [obra/superpowers](https://github.com/obra/superpowers) (별 329,554 · 2026-11-28 · MIT): TDD, 명세 우선 설계, 하위 에이전트 개발을 강제. 분석 코드에 테스트를 붙이는 습관 = 검증기 만들기.
- [anthropics/skills](https://github.com/anthropics/skills) (별 202,161 · 2026-11-16): 스킬 작성의 공식 참조.
- [agentskills](https://github.com/agentskills/agentskills): Agent Skills 표준 명세. Claude, Codex, Cursor가 같은 형식을 쓴다.

---

## 탐색 기록 (회차별)

넓게 찾는 방법: **축을 고정하고 회차마다 하나씩 판다.** 한 번에 넓게 검색하면 검색엔진 상위 결과만 반복된다.

| 회차 | 날짜 | 축 | 방법 | 새로 찾은 수 |
| --- | --- | --- | --- | --- |
| 1 | 2026-11-29 | 큐레이션 목록 씨앗 + 스킬·MCP 개관 | 웹 검색 6회, GoekeLab README 전체 판독, GitHub API 41개 조회 | 약 40 |
| 2 | 2026-11-29 | 5-1 메타 평가 + 2-1 출판 근거 집계 + 2-3 독립 비판 | 웹 검색 10회, Europe PMC 33개 도구 집계, 표본 5개 판독, 측정 버그 1건 발견·수정 | 9 (F절) |
| 3 | 2026-11-30 | 1-2 논문 인용 역추적 + 2-11 본문 판독(Biomni) | OpenAlex 인용 논문 2,570편, 허브 논문 초록 17편 판독, 신규 13개 측정, Biomni 본문 15편 분류, 측정 버그 1건 발견·수정 | 6 도구 + 4 벤치마크 (H절) |
| 4 | 2026-11-30 | 2-9 기반 모델 비교 (문헌) | 독립 평가 4편 전문·초록 판독, 3회차 수치 해석 오류 1건 정정, 직접 비교 과제 설계 | 0 도구 (모델 비교표, I절) |
| 5 | 2026-11-30 | 2-2·2-11 본문 판독 + 4-1 MR 논문의 질(E6) | GeneAgent·scGPT·bioSkills 본문 판독 30편, TwoSampleMR 논문 5,164편 신호어 집계, 측정 오류 1건 정정 | 1 (ChromSkills) |
| 6 | 2026-11-30 | 3-14 검증 설계 코드 판독 | OpenScientist·SpatialAgent 얕은 복제, 검증 모듈 코드·스킬 판독 | 0 (설계 원칙 4개) |
| 7 | 2026-11-30 | 3-6 데이터 소스 | 12개 소스 출판 근거 측정, 접근 조건 웹 확인 3회 | 12 (데이터 소스) |
| 8 | 2026-11-30 | 2-5 현직자 의견 | 도메인 제한 검색 3회, HN 스레드 1개 원문 판독(의견 17개 분류). Reddit·Biostars·HN 일부 접근 불가 확인 | 2 벤치마크 |
| 9 | 2026-11-30 | 2-5 보강: 의견 대량 수집 | HN·Stack Exchange 공식 API 491건 수집 → 107건 전부 판독 → 실질 의견 49건 분류 | 0 (실무 지식 3개) |

### 다음 회차
전체 축 목록과 추천 순서는 [search-axes.md](search-axes.md)에 있다. 2회차에서 생긴 구체적 숙제는 다음과 같다.
- ~~미판독 논문 3편~~ (3회차 초록 판독 완료) · ~~Biomni E5~~ (3회차 완료)
- E5 본문 판독 남은 것: GeneAgent, scGPT, TwoSampleMR(양산 비율), bioSkills(오탐 여부)
- 3회차에서 생긴 숙제: CellVoyager 본문 판독, OpenScientist·SpatialAgent 검증 모듈 코드 판독, MR-MAS 저장소 상태 확인, 인용 논문 2,570편 중 스킬 연구 무리 정리

## 출처
- [GoekeLab/awesome-genomic-skills README](https://github.com/GoekeLab/awesome-genomic-skills) (전체 판독)
- [anthropics/life-sciences README](https://github.com/anthropics/life-sciences) (전체 판독)
- [GPTomics/bioSkills README](https://github.com/GPTomics/bioSkills), [SciAgent-Skills README](https://github.com/jaechang-hits/SciAgent-Skills), [K-Dense README](https://github.com/K-Dense-AI/scientific-agent-skills), [Paper2Agent README](https://github.com/jmiao24/Paper2Agent) (부분 판독)
- GitHub REST API `repos/<owner>/<repo>` (2026-11-29 조회)
- [MRAgent PyPI](https://pypi.org/project/mragent/), [Tessl ToolUniverse MR 보안 분석](https://tessl.io/registry/skills/github/mims-harvard/ToolUniverse/tooluniverse-mendelian-randomization/security)
- [Claude for Life Sciences 발표](https://www.anthropic.com/news/claude-for-life-sciences)
- 2회차: Europe PMC REST API `search` (hitCount, citedByCount), OpenAlex `works/doi:` (cited_by_count) — 2026-11-29 조회
- 2회차 웹 검색 출처는 본문의 각 링크 (MR 사설·정책, PLOS Biology NHANES, Genome Biology zero-shot, GeneAgent, CRISPR-GPT, GenoMAS, Paper2Agent Nature, Nature 뉴스, Seqera MCP)
