# 7~12단계(분석·검증·DB)만으로 학술지에 실린 사례

2026-12-16 수집. 질문: "새 실험 없이, 남이 만든 자료를 분석해서 학술지에 실린 연구가 있나?"
**이 표는 전수가 아니다** — 웹 검색 약 10건 + PubMed 조회(서지 확인, PMC 전문의 자료 공개 문구 추출)로 찾은 것만이다. 빈도는 §6의 체계 검색이 필요하다.

**자료 근거 칸**: 📄 = PMC 전문의 *Data availability* 문구로 확인 · 🧾 = 초록 또는 검색 요약으로 확인 · 🧠 = 기억상, 미확인
**분류**: §1 공개 자료만 · §2 공개 + 자체·비공개 자료 혼합 · §3 기관이 자기 자료로 낸 연구(그 자료가 지금은 공개) · §4 유료·신청 자료

## 1. 공개 자료만 — 사용자 조건과 같은 출발선

| 연도 | 논문 (PMID) | 학술지 | 자료 | 근거 | 결정적인 수 |
|---|---|---|---|---|---|
| 2015 | Gentles 외, PRECOG (26193342) | *Nat Med* | 공개 발현 자료 166개, 약 3만 명 + TCGA 검증 | 🧾 | 같은 연구실의 면역세포 추정 도구로 새 축을 뽑음 |
| 2015 | Rooney 외, 세포독성 활성 (25594174) | *Cell* | TCGA 18개 암종 | 🧠 | "면역 세포독성" 점수를 두 유전자로 정의해 변이·바이러스와 연결 |
| 2017 | Charoentong 외, 면역표현형 점수 (28052254) | *Cell Rep* | TCGA 20개 고형암 | 🧾 | 면역 상태 점수(IPS) + 웹 자원(TCIA) 공개 |
| 2017 | Davoli 외, 이수성과 면역 회피 (28104840) | *Science* | TCGA + 공개된 면역항암제 임상 자료 재분석 | 🧠 | 염색체 개수 이상(이수성)이라는 다른 층을 면역과 연결 |
| 2017 | Aran 외, xCell (29141660) | *Genome Biol* | 공개 발현 자료 | 🧠 | 세포 64종 비율 추정 도구 공개 |
| 2018 | Jiang 외, TIDE (30127393) | *Nat Med* | 189개 연구, 33,197개 시료 | 🧾 | "유전자 × T세포 양" 상호작용 질문 |
| 2018 | Lee 외, ISLE (29959327) | *Nat Commun* | TCGA 28개 암종, 8,749명 | 🧾 | 실험실 스크리닝 × 환자 자료 × 계통 유사성 세 겹 거르기 |
| 2018 | Liu J 외, TCGA 임상자료 정리(TCGA-CDR) (29625055) | *Cell* | TCGA 임상 파일 225개 중 130개, 33개 암종 11,160명 | 📄 | **자료를 정리해 준 것 자체가 기여** — 생존 지표 4종의 신뢰도를 암종별로 판정 |
| 2020 | Martínez-Jiménez 외, 암 유발 유전자 목록(IntOGen) (32778778) | *Nat Rev Cancer* | 공개 시퀀싱 자료 수만 건 | 🧠 | 여러 검출법을 합쳐 목록을 만들고 갱신 |
| 2020 | Fu 외, 조직 사진 범암종 분석 (35122049) | *Nat Cancer* | TCGA 병리 슬라이드 | 🧠 | 사진에서 변이·예후 예측(딥러닝, GPU 필요) |
| 2021 | 9p21 결손과 면역항암제 무반응 (PMC8460828) | *Nat Commun* | TCGA 33개 연구 10,435명 + 공개 면역항암제 집단 | 🧾 | — |
| 2022 | Chen 외, 사진+유전체 다중모달 (35944502) | *Cancer Cell* | TCGA만 | 📄 | 사진과 유전체를 함께 학습(GPU 필요) |
| 2023 | Dinstag 외, ENLIGHT (36513065) | *Med* | 공개 임상시험 발현·반응 자료 | 📄 | 반응 자료로 학습하지 않고 유전자 상호작용망으로 예측(ISLE 계열) |
| 2024 | Chang 외, LORIS (38831056) | *Nat Cancer* | Chowell 집단(보충표), Shim 집단(보충표), Vanguri 집단(Synapse) | 📄 | 임상·병리·유전 특징 6개짜리 단순 모형이 TMB보다 강건, 웹 도구 |
| 2024 | Sinha 외, PERCEPTION (38637658) | *Nat Cancer* | 공개 세포주·단일세포 자료 수집(Zenodo) | 📄 | 세포주에서 배운 약물 반응을 환자 단일세포 자료로 옮김 |
| 2025 | 저산소 시그니처 (PMC12816908) | 학술지명 ❓ | TCGA + 면역항암제 집단 9개(904명) | 🧾 | 포화된 "시그니처" 장르 |
| 2025 | COMPASS (PMC13472881) | 동료 심사 여부 ❓ | TCGA 10,184명 사전학습 + 면역항암제 집단 | 🧾 | 사전학습 모형 |
| ? | TCGADEPMAP (PMC11358024) | 학술지명 ❓ | TCGA + DepMap + PDX | 🧾 | 세포주 의존성을 환자로 번역 |

## 2. 공개 + 자체·비공개 자료 혼합 — 출발선이 다름

| 연도 | 논문 (PMID) | 학술지 | 비공개 부분 | 근거 |
|---|---|---|---|---|
| 2015 | Newman 외, CIBERSORT (25822800) | *Nat Methods* | 검증용 자체 혈액 측정 | 🧠 |
| 2018 | Auslander 외, IMPRES (30333558 정정 공지) | *Nat Med* | 공개 흑색종 집단 위주 — 비공개 여부 ❓ | 🧠 |
| 2019 | Kather 외, 사진으로 MSI 예측 (31160815) | *Nat Med* | TCGA + 독일 DACHS 집단(요청 시) | 📄 |
| 2020 | Kather 외, 사진으로 표적 변이 검출 (33763651) | *Nat Cancer* | TCGA + DACHS | 📄 |
| 2021 | Lee 외, SELECT (33857424) | *Cell* | 공개 임상시험 23개 + **공유 불가 임상시험 다수** | 📄 |
| 2021 | Litchfield 외, CPI1000+ 메타분석 (33508232) | *Cell* | 기존 발표 집단 모음, 일부는 승인 필요(🧠) | 📄(코드만 명시) |
| 2021 | Elmarakeby 외, P-NET (34552244) | *Nature* | 공개 전립선암 집단 + 실험실 기능 검증(🧠) | 📄 일부 |
| 2021 | Bagaev 외, 종양 미세환경 아형 (34019806) | *Cancer Cell* | 공개 + 기업(BostonGene) 자료 여부 ❓ | 🧠 |
| 2024 | 면역-콜라겐 아형 (PMC11110954) | *Cancer Commun* | 자체 환자 | 🧾 |

## 3. 기관이 자기 자료로 낸 연구 — 그 자료가 지금은 공개돼 우리가 쓸 수 있다

| 연도 | 논문 (PMID) | 학술지 | 지금 받을 수 있는 것 | 근거 |
|---|---|---|---|---|
| 2018 | Thorsson 외, 암의 면역 지형 (29628290) | *Immunity* | TCGA 컨소시엄 논문 — GDC·PanCanAtlas 공개 | 📄 |
| 2019 | Samstein 외, 변이 부담과 면역항암제 생존 (30643254) | *Nat Genet* | MSK 면역항암제 집단, 공개 | 📄 |
| 2022 | Chowell 외, 면역항암제 반응 예측 (34725502) | *Nat Biotechnol* | 보충표 3 + ioexplorer.org | 📄 |
| 2022 | Nguyen 외, MSK-MET 전이 양상 25,000명 (35120664) | *Cell* | 가공 자료 Zenodo 공개, 원시 서열은 승인 | 📄 |
| 2024 | Jee 외, MSK-CHORD (39506116) | *Nature* | CC BY-NC-ND 4.0, 24,950명 | 📄 |

이 줄의 자료는 다음 연구의 **입력**이 된다 — LORIS(§1)가 Chowell·Vanguri 집단을 그대로 받아 쓴 것이 그 예다.

## 4. 유료·신청 자료

| 연도 | 논문 (PMID) | 학술지 | 자료 | 접근 | 근거 | 결정적인 수 |
|---|---|---|---|---|---|---|
| 2019 | Singal 외 | *JAMA* | Flatiron-FMI DB 첫 검증(폐암 28,998명) | 유료 | 🧾 | 진료 기록 + 유전체 검사 결합이 가능함을 보임 |
| 2021 | Liu R 외, Trial Pathfinder (33828294) | *Nature* | Flatiron + FH-FMI DB | 유료 라이선스 | 📄 | 실제 진료 자료로 임상시험 **참여 기준**을 하나씩 풀어 보며 생존 효과를 모의 → 기준을 넓혀도 위험비가 비슷함을 보임 |
| 2022 | Liu 외, 변이 × 치료 상호작용 (35773542) | *Nat Med* | Flatiron-FMI, GENIE BPC 검증 | 유료 + 신청 | 🧾 | 생존 예측 변이 458개 |
| 2023 | Garassino 외, 임상유전체 자료와 결과 (37744307) | *JTO Clin Res Rep* | 실제 진료 임상유전체 | 유료 추정 ❓ | 🧾 | — |
| 2024 | HMF-CPI 면역항암제 집단 (PMC11310399) | *Nat Genet* | Hartwig 전장 유전체 | 신청(🧠 무료) | 🧾 | — |
| 2024~25 | 범암종 생존 연관 변이 776개 (41647353) | 학술지명 ❓ | 78,287명, 20개 암종 | 유료 추정 ❓ | 🧾 | Liu 2022 확장 |
| 2025 | ALK 융합 고형암 | *Oncologist* 30(5) | Flatiron-FMI 2023-09판, 4:1 짝짓기 | 유료 | 🧾 | 희귀 변이를 짝짓기로 비교 |
| ? | ERBB2 증폭 위식도암 | ❓ | 조직 12,900건, 트라스투주맙 101명 | 유료 | 🧾 | 증폭 정도를 연속값으로 |
| — | Flatiron 대조군 재현 (PMC10472103) | ❓ | Flatiron 진료 기록 | 유료 | 🧾 | 관찰 자료로 임상시험 대조군 흉내 |

## 5. 관찰 (추론 — 위 41건, 무작위 표본 아님)

1. **상위 학술지의 공개 자료 사례는 "결과" 하나보다 "남이 다시 쓸 것"을 함께 냈다** — 점수(IPS, TIDE), 도구(xCell, LORIS), 정리된 자료(TCGA-CDR, IntOGen). 18건 중 적어도 9건.
2. **결정적인 수 유형**: ① 질문의 모양 바꾸기(TIDE 상호작용, Davoli 이수성) ② 출처 교차(ISLE, ENLIGHT, PERCEPTION) ③ 자기 도구로 새 축(PRECOG) ④ 자료 정리 자체(TCGA-CDR) ⑤ 사진 같은 다른 매체(Kather, Fu, Chen — GPU 필요).
3. **⑤는 이 노트북으로 어렵고(GPU), ①~④는 CPU로 된다**(추론: 각 방법이 통계·회귀 중심이라는 사실에서, 개별 확인 안 함).
4. **§3 → §1 흐름**: 큰 기관이 자료를 내면 몇 년 뒤 외부 연구자가 그것으로 상위 학술지 논문을 낸다(Chowell 2022 → LORIS 2024). 새로 공개된 자료를 빨리 알아채는 것이 하나의 길이다.
5. TCGA-CDR(*Cell* 2018)은 "남들이 쓰는 자료의 결함을 정리"한 연구다 — 사용자의 cpic-drift·pgx-reporting과 같은 계열이다(추론).

## 6. 아직 안 한 것 — 빈도를 세는 체계 검색

1. PubMed 검색식 고정: (TCGA OR cBioPortal OR "GENIE" OR "MSK-CHORD" OR DepMap) AND (survival OR response) AND 2024~2026[dp]
2. 학술지 등급 층별 무작위 표본
3. 각 논문의 자료 공개 문구로 §1~§4 분류 (이번 조회 스크립트 재사용 가능 — PMC 전문의 Data availability 추출)
4. 층별 비율과 결정적인 수 유형 분포

`field-scoring-plan.md` §10의 7단계.

## 출처

PMID는 PubMed에서 2026-12-16 서지를 확인했다(제목·학술지·연도). 📄 표시는 같은 날 PMC 전문에서 자료 공개 문구를 읽었다.
- PMC 링크: TCGA-CDR PMC6066282 · Thorsson PMC5982584 · Litchfield PMC7933824 · Chowell PMC9363980 · SELECT PMC9310669 · xCell PMC5688663 · ENLIGHT PMC10029756 · LORIS PMC11962634 · PERCEPTION PMC13447014 · P-NET PMC8514339 · Kather 2019 PMC7423299 · Kather 2020 PMC7610412 · Chen 2022 PMC10397370 · Trial Pathfinder PMC9007176 · MSK-MET PMC9147702 · Samstein PMC6365097 · MSK-CHORD PMC11655358
- 그 밖: Gentles https://pmc.ncbi.nlm.nih.gov/articles/PMC4852857 · Jiang https://pubmed.ncbi.nlm.nih.gov/30127393/ · Lee 2018 https://pmc.ncbi.nlm.nih.gov/articles/PMC6026173 · 9p21 https://pmc.ncbi.nlm.nih.gov/articles/PMC8460828 · 면역-콜라겐 https://pmc.ncbi.nlm.nih.gov/articles/PMC11110954 · HMF-CPI https://pmc.ncbi.nlm.nih.gov/articles/PMC11310399 · 저산소 https://pmc.ncbi.nlm.nih.gov/articles/PMC12816908/ · COMPASS https://pmc.ncbi.nlm.nih.gov/articles/PMC13472881/ · TCGADEPMAP https://pmc.ncbi.nlm.nih.gov/articles/PMC11358024 · Singal https://jamanetwork.com/journals/jama/article-abstract/2730114 · ALK https://academic.oup.com/oncolo/article/30/5/oyaf005/8126963 · 대조군 재현 https://pmc.ncbi.nlm.nih.gov/articles/PMC10472103 · 776개 https://pubmed.ncbi.nlm.nih.gov/41647353/
- 조회 스크립트: [scripts/pm.py](scripts/pm.py)(제목 → PubMed 서지), [scripts/da.py](scripts/da.py)(PMC 전문의 자료 공개 문구 추출). 체계 검색 때 재사용.
