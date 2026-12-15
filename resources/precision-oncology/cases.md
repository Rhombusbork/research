# 7~12단계(분석·검증·DB)만으로 학술지에 실린 사례

2026-12-16 수집. 질문: "새 실험 없이, 남이 만든 자료만 분석해서 학술지에 실린 연구가 있나?" 자료가 공개(무료)인지 유료인지 나눠 모은다.
**이 표는 전수가 아니다** — 웹 검색 약 10건으로 찾은 것만이다. 얼마나 자주 성공하는지 세려면 §3의 체계 검색이 필요하다.

확인 칸: ✅ 확인 · ❓ 미확인(검색 결과에 안 나옴) · ✗ 해당 안 됨

## 1. 공개(무료) 자료

| 연도 | 논문 | 학술지 | 자료 | 공개 자료만? | 동료 심사 학술지? | 결정적인 수 |
|---|---|---|---|---|---|---|
| 2015 | Gentles 외, PRECOG | *Nature Medicine* 21:938 | 공개 발현 자료 166개(약 3만 명), TCGA 검증 | ✅ | ✅ | 같은 연구실의 면역세포 추정 도구(CIBERSORT)로 새 축을 뽑음 |
| 2018 | Jiang 외, TIDE | *Nature Medicine* 24:1550 | 189개 연구, 33,197개 시료(TCGA·PRECOG·METABRIC) | ✅ | ✅ | 질문을 "유전자 × T세포 양" 상호작용으로 바꿈 |
| 2018 | Lee 외, ISLE | *Nature Communications* 9:2546 | TCGA 28개 암종, 8,749명 | ✅(세포·동물 검증 자료 출처는 ❓) | ✅ | 실험실 스크리닝 × 환자 자료 × 계통 유사성 세 겹 거르기 |
| 2021 | 9p21 결손과 면역항암제 무반응 | *Nature Communications* | TCGA 33개 연구, 10,435명 + 공개 면역항암제 집단 | ❓ | ✅ | — |
| 2024 | LORIS (Chang 외) | *Nature Cancer* | 면역항암제 환자 2,881명 + 비투여 841명, 18개 고형암. MSK 집단 포함 | ❓(MSK 집단 공개 여부 확인 필요) | ✅ | 임상·병리·유전 특징 6개짜리 단순 모형이 TMB보다 강건 — 웹 도구 공개 |
| 2024 | 면역-콜라겐 아형 | *Cancer Communications* | 공개 면역항암제 집단 649명 + TCGA 9,363명 + **자체 환자** | ✗(자체 자료 포함) | ✅ | — |
| 2025 | 저산소 시그니처 | PMC12816908 (학술지명 ❓) | TCGA + 면역항암제 집단 9개(904명), `cBioPortalData` | ✅ | ❓ | 포화된 "시그니처" 장르 |
| 2025 | IGeS-BS | *Cell Reports Medicine* | 면역항암제 관련 시그니처 33개 | ❓ | ✅ | 반응 예측 + 화합물 순위 |
| 2025 | COMPASS | medRxiv → PMC13472881 | TCGA 10,184명 사전학습 + 면역항암제 집단 | ✅ | ❓ | 사전학습 모형 |
| ? | TCGADEPMAP | PMC11358024 (학술지명 ❓) | TCGA + DepMap + PDX 백과 | ✅ 추정 | ❓ | 세포주 의존성을 환자 종양으로 번역 |

**관찰**(추론, 위 10건 기준): 상위 학술지 사례는 ① 자료 수십~수백 개 통합 ② 목록이 아닌 틀(모형·도구) ③ 독립 검증 ④ 웹·코드 공개를 함께 갖췄다. 2024년 이후 상위 학술지 사례(LORIS)도 같은 모양이다.

## 2. 유료·신청 자료

| 연도 | 논문 | 학술지 | 자료 | 접근 | 결정적인 수 |
|---|---|---|---|---|---|
| 2019 | Singal 외 | *JAMA* | Flatiron-Foundation Medicine 임상유전체 DB 첫 검증(폐암 28,998명) | 유료 라이선스 | 진료 기록 + 유전체 검사 결합이 가능함을 보임 |
| 2022 | Liu 외 | *Nature Medicine* | Flatiron-FMI DB, GENIE BPC로 독립 검증 | 유료 + 신청 | 약 × 변이 상호작용을 8개 암종에서 체계 탐색 → 생존 예측 변이 458개 |
| 2024 | HMF-CPI 면역항암제 집단 | *Nature Genetics* | Hartwig Medical Foundation 전장 유전체 | 신청(무료, 승인 필요 — 기억상) | — |
| 2024~25 | 범암종 생존 연관 변이 776개 | PMID 41647353 (학술지명 ❓) | 78,287명, 20개 암종 | 유료 추정(Flatiron-FMI — ❓) | Liu 2022의 확장 |
| 2025 | ALK 융합 고형암 | *The Oncologist* 30(5) | Flatiron-FMI DB 2023-09판, 4:1 짝짓기 | 유료 라이선스 | 희귀 변이를 짝짓기로 비교 |
| ? | ERBB2 증폭 위식도암 | (학술지명 ❓) | 조직 12,900건, 트라스투주맙 1차 101명 | 유료 라이선스 | 증폭 정도를 연속값으로 써서 무진행생존 예측 |
| — | Flatiron 대조군 재현 | PMC10472103 | Flatiron 진료 기록 | 유료 | 관찰 자료로 임상시험 대조군을 흉내 냄 — 변동은 있음 |

## 3. 아직 안 한 것 — 빈도를 세는 체계 검색

"얼마나 자주 성공하나"는 위 표로 답할 수 없다(유명한 성공만 보이는 생존 편향). 하려면:
1. PubMed 검색식 고정: (TCGA OR cBioPortal OR "GENIE" OR "MSK-CHORD" OR DepMap) AND (survival OR response) AND 2024~2026[dp]
2. 학술지 등급으로 층을 나눠(예: 상위·중위·하위) 층마다 무작위 표본 추출
3. 각 논문의 **자료 공개 문구**를 읽어 "공개 자료만 / 자체 자료 포함 / 유료" 분류
4. 층별 비율과 "결정적인 수" 유형 분포를 낸다

이 절차는 분야 심층 평가 계획(`field-scoring-plan.md` §10)의 3단계로 넣었다.

## 출처

- Gentles 2015 https://pmc.ncbi.nlm.nih.gov/articles/PMC4852857 · Jiang 2018 https://pubmed.ncbi.nlm.nih.gov/30127393/ · Lee 2018 https://pmc.ncbi.nlm.nih.gov/articles/PMC6026173
- 9p21 2021 https://pmc.ncbi.nlm.nih.gov/articles/PMC8460828 · 면역-콜라겐 2024 https://pmc.ncbi.nlm.nih.gov/articles/PMC11110954 · LORIS 2024 https://pmc.ncbi.nlm.nih.gov/articles/PMC11525176 · HMF-CPI 2024 https://pmc.ncbi.nlm.nih.gov/articles/PMC11310399
- 저산소 2025 https://pmc.ncbi.nlm.nih.gov/articles/PMC12816908/ · IGeS-BS https://www.cell.com/cell-reports-medicine/fulltext/S2666-3791(25)00349-0 · COMPASS https://pmc.ncbi.nlm.nih.gov/articles/PMC13472881/ · TCGADEPMAP https://pmc.ncbi.nlm.nih.gov/articles/PMC11358024
- Singal 2019 https://jamanetwork.com/journals/jama/article-abstract/2730114 · Liu 2022 https://link.springer.com/10.1038/s41591-022-01873-5 · PMID 41647353 https://pubmed.ncbi.nlm.nih.gov/41647353/ · ALK 2025 https://academic.oup.com/oncolo/article/30/5/oyaf005/8126963 · 대조군 재현 https://pmc.ncbi.nlm.nih.gov/articles/PMC10472103
- 검색 결과의 PMC 번호와 논문 대응 일부는 검색 요약에 의존했다(9p21·면역-콜라겐·LORIS·HMF-CPI). 인용 전에 각 링크를 열어 확인한다.
