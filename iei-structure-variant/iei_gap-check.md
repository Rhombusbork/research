# 0단계 · 공백 검증 기록

질문: **IUIS IEI 유전자 패널 전체에 구조 기반 변이 분석을 체계적으로 적용한 연구가 이미 있나?**

"못 찾았다"는 "없다"가 아니다. 아래는 2026-12-12에 한 1차 검색이다. 사용자의 Undermind 검색(todo 3)은 아직 하지 않았다.

## 검색 기록 (2026-12-12)

| 위치 | 검색어 | 건수 | 관련 결과 |
|---|---|---|---|
| PubMed | `inborn errors of immunity AlphaFold variants` | 1 | 증례 보고 1건(RAG2 VUS). 무관 |
| PubMed | `primary immunodeficiency missense variants protein structure mapping` (2018–) | 0 | — |
| PubMed | `immunodeficiency genes pathogenic variants structural analysis proteome-wide` (2018–) | 0 | — |
| PubMed | `(inborn errors of immunity OR primary immunodeficiency) AND missense AND structure-based` (2019–) | 1 | Porfireva 2025 |
| PubMed | `(inborn errors of immunity OR primary immunodeficiency) AND variant interpretation AND (in silico OR computational) AND genes` (2020–) | 8 | Şahin 2025 (SCID 71유전자 ML). 나머지는 증례·리뷰 |
| PubMed | `RAG1 RAG2 variants structural` (2019–), 12-12 앞선 검색 | 7 | Haque 2023 (기준 논문), Porfireva 2025 |
| Consensus | `systematic structural analysis of pathogenic missense variants across inborn errors of immunity genes using AlphaFold` | 3 | AlphaMissense, AlphScore, **VarLand** |
| Consensus | `proteome-wide mapping of disease missense variants onto AlphaFold structures enrichment buried interface` | 3 | **Jänes 2024**, AlphaMissense, VarLand |
| Consensus | `primary immunodeficiency genes protein structure variant landscape database` | 3 | IUIS 2024, **Salnikova 2021**, RAPID 2008 |

Consensus 무료 요금제는 검색당 3건만 보여 준다. 이 검색들의 재현율은 낮다.

## 찾은 근접 선행연구

| 연구 | 범위 | 우리 계획과 겹치는 부분 | 겹치지 않는 부분 |
|---|---|---|---|
| Haque et al. 2023, *iScience*, doi:10.1016/j.isci.2023.108040 | RAG1/RAG2 2개 | 구조 기반 기전 해석 | 유전자 2개, 수작업 판정 |
| Porfireva et al. 2025, *Front Immunol*, doi:10.3389/fimmu.2025.1492751 | PID 단백질 25개, ClinVar·gnomAD 4,825 AAS | IEI 다유전자 + 병원성 예측 | 서열-구조 기술자(MNA) 기반 예측 모델. 3D 구조 특징 매핑이 아님 [초록 근거] |
| Şahin et al. 2025, *Immunol Res*, doi:10.1007/s12026-025-09685-8 | IUIS 2024 SCID 71유전자, 537변이 | IUIS 2024 기반 패널 | in silico 점수(REVEL 등)로 만든 ML 모델. 구조 분석 아님 [초록 근거] |
| Salnikova et al. 2021, *Hum Genet* | PID 유전자 전체, ClinVar/HGMD 111,940변이 | **IEI 전체 패널의 변이 지형** | 단백질 도메인 매핑까지. 3D 구조 분석은 초록에 없음 [초록 근거] |
| Guzmán-Vega et al. 2025 (VarLand), *J Biol Chem* | **프로테옴 전체**, ClinVar 병원성 vs gnomAD | AlphaFold 구조 특징 29개, **질병 범주별 차이** 분석 | IEI 범주를 따로 봤는지는 [모름]. 원문 확인 필요 |
| Jänes et al. 2024, *bioRxiv* | 프로테옴 전체 | 안정성·결합면(복합체 50만 개)·포켓 기전 예측 | 질병 패널 특이 분석 아님 [초록 근거] |
| Cheng et al. 2023 (AlphaMissense), *Science* | 모든 미스센스 | 구조 정보를 쓴 병원성 점수 | 기전 해석 아님 |

## 판정 (1차)

- **"IEI 패널 전체 × 3D 구조 매핑"을 정면으로 한 연구는 이번 검색에서 찾지 못했다** [근거: 위 검색 기록]. 다만 "없다"는 판정은 아니다.
- **공백은 원래 생각보다 좁다** [근거: VarLand, Jänes 2024 초록]. "병원성 변이는 묻힌 잔기·질서 영역에 몰린다"는 일반 결론은 프로테옴 수준에서 이미 나와 있다. 그래서 IEI에 같은 분석을 하는 것만으로는 새 결과가 되기 어렵다 [추론].
- **남은 차별점 후보** [추론: 1단계 결과와 위 선행연구 초록에서]:
  1. 같은 구조 영역 안 배경 대비 농축. 1단계에서 위치 효과가 비율 대부분을 설명했는데, 선행연구 초록에는 이 대조가 없다.
  2. IEI의 유전 양식·기능 방향(GOF/LOF, AD/AR)별 구조 패턴. IUIS 표가 이 정보를 준다.
  3. IEI 복합체(RAG, IL2R–JAK, NADPH oxidase 등)의 결합면 중심 분석.
- 공백을 유지할지 판정하는 데 가장 중요한 미확인 항목은 **VarLand 원문의 질병 범주에 면역/IEI가 따로 있는지**다.

## 남은 확인

- [x] VarLand 원문: 질병 범주 구성과 IEI 포함 여부 → 아래 "차별점 후보 검토" 참조
- [ ] Undermind 또는 Google Scholar 전문 검색 (todo 3의 검색어)
- [x] bioRxiv/medRxiv 2024–2026 프리프린트 검색 → Europe PMC E5(상위 300건) + 2차 선별
- [x] **Badonyi 2025** (PMC12462468, 원문 확인 2026-12-13) — 표현형 분류가 **질환 영역이 아니라 유전 양식**이다
  (OMIM + HPO의 `phenotype_to_genes.txt`·`phenotype.hpoa`로 AR / [AR]-AD/AR mixed / [AD]-AD/AR mixed 등).
  본문에 `immun` 0회, `MONDO` 0회. 병원성 미스센스 63,920개 중 45,888개(71.8%)에 OMIM 표현형이 붙는다.
  → IEI 표현형은 MIM 번호로는 들어 있겠지만 **집단으로 분석되지 않았다.** 우리 IEI 층화와 겹치지 않는다.
  방법은 Colab 공개(github.com/badonyi/mechanism-prediction)
- [ ] Salnikova 2021 원문: 3D 분석 여부

---

## 차별점 후보 검토 (2026-12-12 2차)

### 추가 검색 기록

| 위치 | 검색어 | 관련 결과 |
|---|---|---|
| PubMed 원문 | VarLand (PMC12816909) | 질병 범주는 신경·대사·근골격 상위 3개만 분석. **면역·IEI 범주 없음**. 단량체 구조만 사용. 대조군은 gnomAD AF > 0.05 |
| PubMed 원문 | Badonyi 2025 (PMC12462468) | 본문에 "immun" 0회. ClinVar 병원성 미스센스 63,920개로 mLOF 점수(EDC + ΔΔG) 개발. Colab 공개 |
| PubMed | `loss-of-function gain-of-function dominant-negative mutations protein structure` (2020–) | 12건. Gerasimavicius 2022 *Nat Commun* (doi:10.1038/s41467-022-31686-6), Badonyi 2025 *Nat Commun* (doi:10.1038/s41467-025-63234-3) |
| PubMed | `(inborn errors of immunity OR primary immunodeficiency) AND (gain-of-function OR loss-of-function) AND structural AND missense AND genes` (2018–) | 4건. 모두 유전자 하나(TLR3, PIK3CD/PIK3R1, IL6ST, NFKB1) |
| PubMed | `(inborn errors of immunity OR primary immunodeficiency) AND (protein-protein interaction OR interface) AND mutations AND structure` (2018–) | 18건. IEI 관련은 모두 유전자 하나(CD40L 2건, WASP–WIP, IL2RG, CARD9, DNMT3B, TLR8 등) |
| Consensus | `3D mutational constraint missense variants protein structure expected versus observed contact set` | COSMIS (Li 2022 *Nat Commun*) |
| Consensus | `pathogenic missense variants enrichment confounded by protein region ordered domain background comparison` | ZoomVar (Laddach 2021 *PLoS Biol*), PER (Pérez-Palma 2020 *Genome Res*, doi:10.1101/gr.252601.119) |
| Consensus | `gain-of-function versus loss-of-function inborn errors of immunity missense variants structural location` | IUIS 2024, TLR8 GOF 증례, Ma 2023 리뷰. 패널 단위 구조 연구는 못 찾음(무료 요금제라 3건만 표시) |

실행 가능성 수치의 출처: `results/2026-12-12_differentiation-feasibility/README.md` (v2: reviewer 검토 뒤 UniProt 매핑 수정, 실제 결합면 기준으로 재계산). 매핑 점검: `results/2026-12-12_gene-mapping-audit/README.md`

### 후보 1 · 같은 구조 영역 안 배경 대비 농축

- **방법으로서는 새롭지 않다** [근거]
  - Laddach 2021(ZoomVar)은 표면·코어·결합면 영역별 변이 농축을 정량하는 통계 틀을 이미 만들었다.
  - COSMIS(Li 2022)는 3D 이웃 안에서 기대 대비 관측 제약을 계산한다.
- **설계 원칙으로 필요하다** [추론]
  - 출발점은 RAG1 하나에서 나온 사후 분석이다. 구조 영역 안으로 배경을 바꾸자 농축이 보정 후 유의하지 않게 됐다.
  - 다른 유전자에서도 위치 효과가 이만큼 큰지는 확인하지 않았다.
- **규모** [근거: 실행 가능성 README v2]
  - P/LP 미스센스 레코드가 10개 이상인 유전자는 116/465, 20개 이상은 62개다.
  - 이 문턱들은 검정력 계산에서 나온 값이 아니다. RAG1은 47잔기로도 보정 후 유의하지 않았다.
  - 그래서 유전자 단위 검정은 소수 유전자에서만 가능할 것이고, 주된 분석은 패널 수준이 되어야 한다 [추론].
- **판정:** 단독 기여점은 아니다. 다른 후보의 분석 틀로 쓴다 [추론].

### 후보 2 · 기능 방향(GOF/LOF)별 구조 패턴

- **일반론은 이미 나와 있다** [근거]
  - Gerasimavicius 2022는 LOF, GOF, 우성음성 변이가 구조에 미치는 영향이 다르다는 것을 보였다.
  - Badonyi 2025는 이를 mLOF 점수로 도구화해 표현형 수준에 적용했다.
- **IEI에 특화한 분석은 본문에서 찾지 못했다** [근거: 위 검색. "못 찾았다"이지 "없다"가 아니다]
  - Badonyi 2025 본문에는 면역이라는 단어가 없다.
  - 다만 이 연구는 OMIM 표현형 전체를 분석했으므로, 보충자료의 표현형별 결과에 IEI 표현형(예: STAT1 GOF/LOF)이 들어 있을 수 있다. 확인하지 않았다 [모름]. 후보 2가 새로운지는 이 확인에 달려 있다.
  - IEI 쪽 GOF/LOF 구조 연구는 모두 유전자 하나씩이다.
- **IEI의 고유 자원.** IUIS 전문가위원회가 GOF/LOF를 큐레이션한 표가 있다. 이 표를 mLOF의 외부 검증에 쓸 수 있다 [추론].
- **실행상 제약** [근거: 실행 가능성 README v2]
  1. **표기 누락.** 파싱된 표의 GOF 표기 유전자는 33개인데, 누락이 확인됐다. PIK3CD GOF, IKZF1 GOF, PLCG2 APLAID, STING1 SAVI가 빠져 있어 수작업 정리가 필요하다.
  2. **표본 크기.** GOF와 LOF/AR이 공존하는 유전자는 15개다. 레코드 수는 STAT3 103, STAT1 75, IFIH1 36이고 나머지는 19개 이하다. 이 수는 방향을 나누지 않은 총수다.
  3. **ClinVar에서 방향 나누기.** 질환명으로 부분적으로는 가를 수 있다. STAT3은 "hyper-IgE syndrome due to STAT3 deficiency" 66건, "STAT3 gain of function" 50건이다. 그러나 한 레코드에 두 방향의 이름이 함께 붙은 경우가 많아서, 방향별 표본은 총수보다 작다.
     - v1에서 "같은 OMIM이라 가를 수 없다"고 한 것은 틀렸다. 600555는 STAT1의 유전자 MIM이다.
- **판정:** 틈새는 있지만 표본이 작고 표기 작업이 크다. 단독 주제로는 약하다. 후보 3의 층화 변수로는 쓸 수 있다 [추론].

### 후보 3 · IEI 복합체 결합면

- **일반론은 이미 나와 있다** [근거]
  - Laddach 2021은 결합면 농축을 보였다.
  - Jänes 2024는 AF2로 복합체 약 50만 개를 예측해 결합면 영향을 프로테옴 전체에 매겼다(프리프린트).
- **IEI 패널 수준의 분석은 찾지 못했다** [근거: 위 검색]. IEI 결합면 연구는 CD40L–CD40, WASP–WIP, IL2RG, CARD9 등 모두 유전자 하나씩이다.
- **실험 구조 규모** [근거: 실행 가능성 README v2]
  - 기준: RCSB 생물학적 조립체 1의 결합면, 엔티티 ≥ 30 aa, 결합면 ≥ 200 Å²
  - IEI–IEI 이종 결합면: 쌍 167, 관여 유전자 192, 그중 P/LP ≥ 10인 유전자 41개(레코드 1,437)
  - 어떤 결합면이든(동종, 비IEI 상대 포함) 있는 유전자: 351개, 그중 P/LP ≥ 10인 유전자 89개(레코드 4,293)
  - v1의 "288쌍"은 같은 PDB 항목에 함께 있는지만 셌으므로 폐기한다. 예: 1AO7의 B2M–TRAC는 실제로는 맞닿지 않는다.
- **분석 경로.** 1단계 RAG 파이프라인(복합체 접촉 → 인간 번호)을 그대로 확장할 수 있다 [추론].
- **주의**
  - 항체·TCR 사슬처럼 UniProt이 2개 이상 붙은 엔티티가 낀 결합면이 1,358개다. 따로 걸러야 한다.
  - 조립체 1에 결정 접촉이 남아 있을 수 있다.
- **판정:** 세 후보 중 실행 가능성이 가장 높다 [추론: 위 수치와 선행연구 공백을 비교한 판단]. 다만 새로움은 "IEI 적용"이다. Jänes 2024 자원과 비교해 무엇을 더하는지 밝혀야 한다. 예를 들어 실험 구조를 쓴다는 점, 구조 영역 안 배경과 비교한다는 점이다 [추론].

### 종합

- 세 후보 중 방법으로서 단독으로 새로운 것은 없다 [근거: 위 선행연구].
- 방어 가능한 조합은 다음과 같다 [추론: 실행 가능성 수치와 검색 결과에서].
  - 중심: 후보 3(IEI 복합체 결합면)
  - 배경 모델: 후보 1(같은 구조 영역 안 배경)
  - 층화 변수: 후보 2(GOF/LOF)
- 이 방향을 택할지는 사용자가 결정한다.

## 우회 검색 (2026-12-12 3차): Europe PMC 본문·프리프린트 + Semantic Scholar 인용 추적

- 상세: `results/2026-12-12_gap-search-apis/README.md`
- 고유 문헌 1,585건 → 2차 선별 108건 → 초록 확인 9건

**새로 찾은 문헌과 판정에 주는 영향**

- **SAVI (de Nigro 2026, 프리프린트)** — "IEI × 구조"를 다룬 가장 가까운 선행연구 [근거: 초록]
  - IEI 전용 구조 활용 VUS 재분류 도구, 자가염증성 유전자 5개
  - 개별 VUS 해석이 목적이고, 패널 수준의 결합면 농축 검정은 하지 않았다
  - → 2단계 질문(H1)과 겹치지 않는다. 논문에서 관련 연구로 인용해야 한다
- **PFES (Kwon … Iqbal 2026, 프리프린트)** — 2단계 H2의 일반론에 해당 [근거: 초록]
  - 단백질 특징 103개의 농축을 20개 기능 범주별로 분석했다
  - "GOF는 PPI 특징에 더 농축된다"고 보고했다
  - → H2는 IEI에서의 재현 성격이 된다. 단, PFES의 대조군은 gnomAD 등 비병원성 변이이고, 같은 영역·같은 노출도의 배경 비교인지는 초록만으로 알 수 없다 [모름]
- **GLOF (2026, 프리프린트)** — 2단계 S0에 쓸 수 있는 자원
  - 전문가가 GOF/LOF를 표기한 미스센스 112,399개를 공개했다
  - → S0의 GOF/LOF 수작업 표기를 대체할 후보. 표기 기준과 IEI 유전자 포함 범위는 확인해야 한다

**갱신된 판정**
- H1(구조 영역 안, 노출도를 맞춘 결합면 농축을 IEI 패널에서 검정)과 같은 연구는 이번 우회 검색에서도 찾지 못했다 [근거: 위 검색. "못 찾음"이지 "없음"이 아니다].
- 가장 가까운 연구는 SAVI(IEI, 개별 해석)와 PFES(프로테옴, 특징 농축)이다.

### 남은 확인 (2026-12-13 원문 확인으로 갱신)

**초록만 보고 미뤄 둔 네 건의 원문을 확인했다 → `results/2026-12-13_prior-art-fulltext/README.md`.**
판정: **네 편 모두 H1의 비교(같은 구조 영역·같은 노출도 배경 대비 결합면 농축)를 하지 않았다** [근거: 원문 인용].

- [x] **Jänes 2024** — 결합면 주석을 ProtVar(ebi.ac.uk/ProtVar, FTP 일괄 다운로드)로 **이미 공개**했다.
  그러나 결합면 농축 검정은 "상호작용 교란 변이 대 비교란 변이"(IntAct)이고, ClinVar는 기전 비율 배분(결합면 9.2%)일 뿐
  배경 대비 OR이 아니다. 포켓 농축의 배경은 "all other residues in human single-fragment AF2 structures"로 **맞추지 않은 배경**이다
- [x] **VarLand 2025** — **단량체 전용이라 결합면 특징이 아예 없다**("feature extraction is based solely on monomeric
  structure predictions"). 질병 범주는 MONDO 상위 3개(신경·대사·근골격)뿐이고 **면역/IEI 범주가 없다**
- [x] **PFES 2026** — 대조군은 "25,871 common population + 104,848 benign = 130,719"로 영역·노출도를 맞추지 않는다.
  RSA는 103개 특징 중 하나다. 범주는 질병이 아니라 PANTHER **단백질** 분류 20종. GOF/LOF는 Gene2Phenotype 176유전자로 IEI가 아니다.
  H2의 일반론(GOF가 PPI 특징에 더 농축)은 초록대로 확인됐다
- [x] **Salnikova 2021** — 초록 기준 도메인 수준 매핑이고 3D·결합면 분석이 아니다("mappings to protein domains").
  구독 장벽이라 **초록만** 읽었으므로 본문의 3D 분석 여부는 [모름]
- [x] **Undermind 의미 기반 검색 (2026-12-13 실행 완료)** → `results/2026-12-13_undermind-search/README.md`
  - ③ 영역·노출도를 맞춘 결합면 농축: 문헌 44건. **그런 비교는 없다** (보고서 인용: *"I could not identify a study …
    that jointly compares interface and non-interface residues within the same resolved protein region while
    matching or stratifying on relative solvent accessibility"*)
  - ① IEI 패널 전체 구조 분석: 문헌 29건. **없다.** 가장 가까운 것은 Var3PPred(자가염증 35유전자 예측기),
    VIPPID(PID 146유전자 예측기), RAPID(161유전자 뷰어), Ramadoss 2011(도메인 구간 겹침)
  - ② 면역 GOF/LOF 구조 위치: 문헌 102건, 2026-12-13 기준 진행 중
- [x] Badonyi 2025: 표현형 분류가 유전 양식 기준이고 면역 언급 0회 → 우리 IEI 층화와 겹치지 않는다 (2026-12-13 원문 확인, 아래 "남은 확인" 참조)

**새로 들어온, 방향을 흔드는 선행연구: Gress 2017** (doi:10.1038/oncsis.2017.79). 단백질당 **구조 템플릿 수**를
맞추면 PPI 결합면 농축이 유의하지 않았다고 보고한다(원문 확인). 보정 축이 우리와 다르지만(우리는 유전자 × 노출),
**그 축을 우리는 S6에서 다루지 않았다.** 보고서에서 반드시 다룬다.

**기존 보고 OR (전부 맞추지 않은 배경):** Livesey & Marsh 2022 결합면 1.61(표면 0.31, 내부 1.50),
Gao 2015 1.23, Wong 2020 interface core 2.3–3.0. 우리 1.391은 그 사이이고 유일하게 노출도를 맞춘 값이다.

**남은 [모름]의 범위가 좁아졌다.** "맞추지 않은 배경을 쓴 프로테옴 연구"는 세 편 확인됐고 모두 같은 설계다.
H1이 더하는 것은 (a) 실험 구조, (b) 영역·노출도를 맞춘 배경, (c) IEI 층화다. 단, Jänes의 공개 자원이 있으므로
**"재료가 없어서 아무도 못 했다"가 아니라 "그 비교를 하지 않았다"** 가 정확한 서술이다 [근거: ProtVar 공개 범위].

---

### 이전 기록 (2026-12-12)

- [~] Jänes 2024: PubMed 기준 아직 프리프린트(PMID 38854010, doi:10.1101/2024.05.29.596373). 본문에 "모든 가능한 미스센스에 대한 기능 주석을 웹 자원으로 제공한다"고 적혀 있다. 즉 IEI 단백질의 AF2 결합면 주석이 이미 공개돼 있을 가능성이 높다 [추론: PMC11160786 서론 끝 문장에서]. 다만 실제 공개 범위와 형식은 확인하지 않았다. 후보 3을 하려면 이 자원과 비교해 무엇을 더하는지(실험 구조, 구조 영역 안 배경, IEI 층화)를 분명히 해야 한다
- [ ] Undermind 또는 Google Scholar 전문 검색 (todo 3)
- [x] bioRxiv/medRxiv 2024–2026 프리프린트 검색 → Europe PMC E5(상위 300건) + 2차 선별
- [x] Badonyi 2025: 표현형 분류가 유전 양식 기준이고 면역 언급 0회 → 우리 IEI 층화와 겹치지 않는다 (2026-12-13 원문 확인, 아래 "남은 확인" 참조)
- [ ] PFES 원문: 대조군 정의와 결합면 특징의 정의, 면역 관련 기능 범주가 따로 있는지
- [ ] GLOF: IUIS 유전자 포함 범위와 표기 기준 (Hugging Face 공개 데이터)
