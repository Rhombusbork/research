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

- [ ] VarLand 원문: 질병 범주 구성과 IEI 포함 여부
- [ ] Undermind 또는 Google Scholar 전문 검색 (todo 3의 검색어)
- [ ] bioRxiv/medRxiv 2024–2026 프리프린트 검색
- [ ] Salnikova 2021 원문: 3D 분석 여부
