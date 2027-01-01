# 방향 아이디어 — AskFDALabel을 읽고 나온 질문과 답 (2027-01-01)

AskFDALabel 재현(`README.md`, `차이.md`) 직후의 논의 기록이다. 결론이 아니라 **나중에 더 자세히 논의할 재료**다.
검색은 2027-01-01, 웹검색 4건(아래 출처)에 근거한다. "못 찾았다"는 "없다"가 아니다.

## 질문 1 — 나도 데이터셋을 모아 RAG를 만들어볼까

이미 만들었다. 수집→섹션분할→검색→증강→생성→검증 6단계를 돌렸고 인용 검증까지 코드로 붙였다(`README.md`).
남은 선택은 "또 만드느냐"가 아니라 **무엇 위에 만드느냐**다.

영어 FDA 라벨 위의 RAG는 이미 붐빈다 [근거].
- AskFDALabel (Drug Safety 2025, 동료평가)
- PGxRAG — PharmGKB·CPIC 지식베이스, ~95% 정확도 주장 (medRxiv 프리프린트, 미검증)
- FDARxBench (arXiv 2603.19539) — 구절 단위 인용을 요구하는 벤치마크
- GitHub 공개 구현 2건(벡터+지식그래프 하이브리드, 라벨 대조 팩트체커)

여기에 하나 더 얹으면 N+1번째 FDA 라벨 RAG가 된다 [추론].

반면 **식약처 허가사항 위의 같은 파이프라인은 찾지 못했다**. 그리고 어려운 지점이 무엇인지 이미 안다(`README.md` 마지막 절):
LOINC 섹션 코드가 없어 2단계를 고정 항목명으로 다시 짜야 하고, 「경고」와 Boxed Warning의 범위 대응이 미확인이고,
점수 기준표가 영어 용어라 대응표가 먼저 필요하다. 이 셋이 곧 기여할 거리다.
또 "같은 코드, 같은 프롬프트, 다른 답"(제조사·개정일 의존성)을 직접 겪어 문서화해 뒀는데, 한·미 라벨 비교에서 그대로 통제 변수가 된다.

**권고**: 새 RAG를 만들지 말고 가진 파이프라인을 한국 허가사항으로 포팅해 **한·미 PGx 문구 대조**로 간다. 교수님 제안(kr-label)과 겹친다.

## 질문 2 — 요즘 뭐가 나오나, 권위지는 어디인가

세 층으로 갈린다.

| 층 | 최근 것 | 게재지 | 1인 진입 |
|---|---|---|---|
| 라벨×LLM (지금 선 자리) | AskFDALabel, FDARxBench, 2021–2025 신약 PGx 라벨 리뷰(PMID 42910585) | Drug Safety, *Pharmacogenomics*, arXiv | 가능 |
| PGx×에이전트 (가장 활발) | agentic PGx 추천 생성(npj Digit Med 2026), CoVaPh(ACL 2026), AgenticGenomics 합성 테스트셋 | npj Digital Medicine, ACL, Zenodo | 가능 |
| 유전체 기반모델 | AlphaGenome(Nature 2026-01), Evo 2(Nature 2026-03) — 2차 인용, 원문 미확인 | Nature | 불가 [추론: 학습 규모] |

2층의 핵심 결론 하나: 오류가 **입력 해석 단계에 몰린다**(AgenticGenomics 1.3.0 제목) [근거, 프리프린트급].

권위지: Nature / Nature Medicine, Nature Biotechnology, **Clinical Pharmacology & Therapeutics**(CPIC 가이드라인 게재지, PGx 임상의 본진),
Genome Medicine, npj Digital Medicine, Drug Safety, The Pharmacogenomics Journal.
확인한 IF만: *Pharmacogenomics* 1.6 (JCR Q4), *Pharmacogenomics and Personalized Medicine* 2.4 [근거].
CPT·Nature 계열 IF는 **[모름]** — Clarivate JCR 직접 조회 필요.
현실적 목표지는 CPT 또는 npj Digital Medicine [추론: 위 유사 연구들의 게재지 분포].

## 질문 3 — 유전체 데이터 기반 RAG 예측 모델을 만들 수 있나

용어가 한 겹 섞여 있다. RAG는 **글을 찾아 붙이는** 기법이고, 유전형→표현형은 **표를 찾는** 일이다.
CPIC이 diplotype→phenotype를 확정 표로 배포하므로, 거기에 LLM을 끼우면 정확도가 오르지 않고 떨어진다
[추론: 결정적 테이블 조회에 확률적 생성을 얹는 구조].
유전형 호출은 이미 비-LLM 도구의 영역이다 — CPT 2026 star-allele caller 벤치마크에서 PyPGx가 diplotype 79.8%, phenotype 94.6%
[근거, 2차 인용, 원문 미확인].

"유전체 RAG"가 성립하는 자리는 둘뿐이다.
1. **diplotype가 정해진 다음**, 그 환자·그 약의 근거 문장을 라벨·가이드라인·문헌에서 찾아 인용과 함께 제시 → PGxRAG·CoVaPh가 선점.
2. **입력 해석** — VCF나 검사지처럼 형식이 제각각인 입력을 표준 diplotype로 정규화하는 단계. 오류가 몰리는 미해결 지점 [근거, 프리프린트급].

그리고 둘이 한국에서 만나는 지점이 비어 있다: diplotype가 나와도 **그 약의 한국 허가사항에 PGx 문구가 있는지,
미국 라벨과 강도가 같은지**를 조회할 기계 판독 가능한 자료가 없다 [추론: 위 검색과 `README.md`의 섹션 코드 부재 기록].
그 자료를 만드는 일이 현재 파이프라인으로 닿는 거리에 있다.

## 아이디어 목록 (미평가, 나중에 고른다)

| # | 아이디어 | 바로 쓸 수 있는 것 | 막히는 곳 |
|---|---|---|---|
| A | 한·미 PGx 라벨 문구 대조표 (기계 판독 가능) | 6단계 파이프라인 전체, DailyMed 수집 코드 | 식약처 허가사항 수집 경로·섹션 분할 [모름] |
| B | 「경고」 ↔ Boxed Warning 범위 대응 검증 | Tier 규칙 역산 결과(`README.md`) | 대조 표본 선정 |
| C | DILI/DICT 영어 용어 → 한국어 라벨 용어 대응표 | `code/prompt_dili.txt`, `prompt_dict.txt` 용어 목록 | 번역 변이(제조사마다 다른 표기) |
| D | 라벨 버전 의존성 자체를 결과로 — 같은 약, 제조사·개정일별 등급 분산 | 이미 4약에서 관찰(atropine 점안액, alendronate 2024↔2026) | 규모 확대(약 수십 종) |
| E | 입력 해석 정규화(질문 3의 2번 자리) | 없음 | PGx 유전형 데이터 접근 [모름] |

D는 부산물로 보이지만 단독으로 성립할 수 있다 — 논문이 자기 위양성으로 적은 두 건을 "라벨이 바뀌어서"로 설명했고,
이쪽에서 독립적으로 같은 현상을 재현했다 [근거: `차이.md`].

## 다음에 결정할 것
- (가) kr-label을 한·미 PGx 라벨 대조(A)로 확장할지, DILI/DICT 재현을 계속 팔지
- (나) 포팅 범위 — 전체 허가사항인지, PGx 바이오마커 표재 약물로 한정인지
- (다) CPT·Nature 계열 IF와 AlphaGenome·Evo 2 원문을 확인해 둘지

## 출처
- AskFDALabel: https://www.ncbi.nlm.nih.gov/pmc/articles/PMC12098182/ (doi:10.1007/s40264-025-01520-1)
- FDARxBench: https://arxiv.org/pdf/2603.19539
- 신약 PGx 라벨 리뷰: https://pubmed.ncbi.nlm.nih.gov/42910585/
- agentic PGx (npj Digit Med 2026): https://www.nature.com/articles/s41746-026-02590-w
- 변이 해석 LLM 리뷰(AlphaGenome·Evo 2 2차 인용): https://link.springer.com/article/10.1186/s40246-026-01107-6
- PGxRAG: https://www.medrxiv.org/content/10.1101/2025.09.24.25336524v3.full.pdf
- CoVaPh: https://aclanthology.org/2026.iwsds-1.42.pdf
- AgenticGenomics: https://zenodo.org/records/21710055
- deCYPher: https://www.biorxiv.org/content/10.1101/2025.10.13.681303v1.full.pdf
- star-allele caller 벤치마크: https://www.researchgate.net/publication/397354860_Benchmark_of_star-allele_caller_algorithms_to_accurately_assess_haplotypes_and_phenotypes_in_pharmacogenetic_studies
- *Pharmacogenomics* IF: https://www.journalmetrics.org/journal/pharmacogenomics
- PGPM IF: https://www.tandfonline.com/journals/dpgp20/about-this-journal
