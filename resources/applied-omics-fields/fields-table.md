# 좁은 계열 후보 12개 + 정밀종양학 — 칸별 표

2026-12-16. 후보와 출처는 `README.md`. **합산 점수는 만들지 않는다** — 칸마다 따로 읽는다.
근거 표시: 📄 PubMed 초록의 숫자(PMID) · 🌐 웹 검색 요약(아래 출처) · 🧠 기억상, 미확인 · [추론] 근거 있는 사실에서 미룬 판단.
웹 검색은 분야 공통으로 7건 썼다(분야당 상한 4건 미만). 서지는 전부 `pm_hits.tsv`에서 PubMed로 확인했다.

## ① 공개 가공 자료 — 누구나 받을 수 있는 것

| # | 분야 | 대표 공개 자료와 규모 | 신청이 필요한 큰 자료 |
|---|---|---|---|
| A00 | 정밀종양학 | TCGA 33개 암종 11,160명 임상 정리본 📄 29625055, cBioPortal·DepMap | GENIE BPC(신청), Flatiron-FMI(유료) — `precision-oncology/cases.md` §4 |
| A01 | 희귀질환 | gnomAD: 엑솜 125,748 + 유전체 15,708 = 141,456명의 **변이 빈도 요약** 📄 32461654 (개인 유전형은 없음) | Genomics England 100K(4,660명 시범) 📄 34758253, UK Biobank 엑솜 📄 34375979 |
| A02 | 단일세포 | CZ CELLxGENE: 세포 9,300만 개 이상 📄 39607691 | 일부 원시자료 dbGaP·EGA 🧠 |
| A03 | 공간·병리 영상 | TCGA 병리 슬라이드 — Kather 2020이 5,000명 이상에 적용 📄 33763651 | 기관 자체 슬라이드가 대부분(CONCH·UNI 학습 자료) 📄 38504017, 38504018 |
| A04 | 단백체 | PRIDE: 2021년 월 약 500개 자료 등록 📄 34723319, 공개 pQTL 요약통계 📄 32895551 | UKB-PPP: 54,219명 × 단백질 2,923종 📄 37794186 |
| A05 | 대사체 | MetaboLights 공개 연구 2,774개(2026-03 통계 페이지) 🌐 | UK Biobank NMR 118,461명 📄 36737450 |
| A06 | 미생물군 | curatedMetagenomicData: 93개 연구 22,588 표본(v3.6.0) 🌐, 메타유전체 9,428개에서 유전체 154,723개 재구성 📄 30661755 | 큰 개별 코호트 원시자료 일부 신청 🧠 |
| A07 | 병원체·내성 | NCBI Pathogen Detection: 분리주 100만 개 이상(옛 논문 기준), 내성 유전형(AMRFinderPlus) 이미 계산돼 공개 🌐 | GISAID(가입 필요): SARS-CoV-2 유전체 640만 개 분석 📄 35608456 |
| A08 | 메틸화 | GEO 메틸화 어레이 — Horvath 2013이 82개 자료 8,000 표본으로 시계 제작 📄 24138928 | FHS·WHI 등 코호트(dbGaP 신청) — GrimAge·PhenoAge 🧠 |
| A09 | 면역유전체 | IEDB: 논문 25,000편 이상, 측정 680만 건, 에피토프 160만 개 🌐 (2024 갱신판) | HLA·수용체 + 진료 기록은 기관 자체(BioVU) 📄 28490672 |
| A10 | 바이오뱅크 유전 | GWAS Catalog: GWAS 45,000건 이상 × 형질 5,000개 이상 📄 36350656, FinnGen 요약통계(224,737명 분석) 📄 36653562 | UK Biobank 개인 수준(유료 신청) |
| A11 | 벌크 전사체 | ARCHS4 187,946 표본 📄 29636450, recount3 75만 표본 이상 📄 34844637 | AMP-AD 등 Synapse 신청 자료 🧠 |
| A12 | 약물 섭동 | CMap L1000 130만 발현 프로필 📄 29195078, PRISM 약물 4,518종 × 세포주 578개 📄 32613204 | 거의 없음 — 주요 자료가 처음부터 공개 [추론] |

## ② 분석만으로 학술지에 실린 사례 (PubMed 서지 확인)

"분석만"은 새 측정 없이 남의 자료를 분석했다는 뜻. 자료를 직접 만든 연구는 **자체**로 따로 표시했다(조건에 맞지 않음).

| # | 공개 자료만 | 신청·유료 자료 | 자체 생성(참고, 조건 밖) |
|---|---|---|---|
| A00 | TIDE 30127393 *Nat Med* 2018 · ISLE 29959327 *Nat Commun* 2018 (외 16건 `precision-oncology/cases.md`) | Trial Pathfinder 33828294 *Nature* 2021 (Flatiron 유료) | — |
| A01 | Minikel 32461653 *Nature* 2020 (gnomAD로 약물 표적 기능소실 평가) · Cummings 32461655 *Nature* 2020 | Wang Q 34375979 *Nature* 2021 (UKB 엑솜 281,104명) | Smedley 34758253 *NEJM* 2021 |
| A02 | Sungnak 32327758 *Nat Med* 2020 · Sikkema 37291214 *Nat Med* 2023 (공개·컨소시엄 자료 통합) | **찾지 못함** (검색 1회, 기억 후보 둘 다 자체 생성) | Yazar 35389779 *Science* 2022 · Perez 35389781 *Science* 2022 |
| A03 | Kather 31160815 *Nat Med* 2019 (TCGA 슬라이드) · Li B 35577954 *Nat Methods* 2022 (공개 공간 자료 벤치마크) | — | Lu MY 38504017 · Chen RJ 38504018 *Nat Med* 2024 (기관 슬라이드 + 공개) |
| A04 | Zheng J 32895551 *Nat Genet* 2020 (공개 pQTL로 MR) · Shao 28985418 *NAR* 2018 (PRIDE 면역펩타이드 재분석) | Argentieri 39117878 *Nat Med* 2024 · Carrasco-Zanini 39039249 *Nat Med* 2024 (UKB-PPP) | Sun BB 37794186 *Nature* 2023 (컨소시엄) |
| A05 | Jarmusch 32807955 *Nat Methods* 2020 (공개 질량분석 재분석 틀 ReDU) · Gentry 38052229 *Nature* 2024 (공개 자료 탐색 + 합성 검증, 혼합) | Buergel 36138150 *Nat Med* 2022 · Julkunen 36737450 *Nat Commun* 2023 (UKB NMR) | — |
| A06 | Duvallet 29209090 *Nat Commun* 2017 (28개 연구) · Forslund 26633628 *Nature* 2015 (메트포르민 신호 분리) · Pasolli 30661755 *Cell* 2019 | **찾지 못함** | Wirbel 30936547 *Nat Med* 2019 (새 자료 + 공개, 혼합) |
| A07 | Nguyen 30333126 *J Clin Microbiol* 2019 (살모넬라 MIC 예측) · Nguyen 29323230 *Sci Rep* 2018 (폐렴막대균) | Obermeyer 35608456 *Science* 2022 (GISAID) | CRyPTIC 35944070 *PLoS Biol* 2022 |
| A08 | Horvath 24138928 *Genome Biol* 2013 | Lu AT 30669119 *Aging* 2019 · Levine 29676998 *Aging* 2018 (코호트 자료, 접근 경로 🧠) | — |
| A09 | Reynisson 32406916 *NAR* 2020 (IEDB + 공개 질량분석으로 결합 예측) · Shao 28985418 (A04와 공유) | — | Emerson 28369038 *Nat Genet* 2017 (666명 직접 측정) · Karnes 28490672 *Sci Transl Med* 2017 (기관 BioVU) |
| A10 | Minikel 38632401 *Nature* 2024 · King 31830040 *PLoS Genet* 2019 (유전 근거 있는 표적의 승인율) | Khera 30104762 *Nat Genet* 2018 · McInnes 33237584 *Clin Pharmacol Ther* 2021 (UKB 약물유전) | — |
| A11 | Sweeney 26907218 *Lancet Respir Med* 2016 (14개 자료 2,572 표본) · Sweeney 25972003 *Sci Transl Med* 2015 | Wan YW 32668255 *Cell Rep* 2020 (AMP-AD, 접근 🧠) | — |
| A12 | Haibe-Kains 24284626 *Nature* 2013 · Geeleher 24580837 *Genome Biol* 2014 · Sirota 21849665 *Sci Transl Med* 2011 (검증 실험 포함, 혼합) | — (자료가 공개라 신청 사례가 드묾) | Iorio 27397505 *Cell* 2016 (GDSC) |

관찰(사실): 신청 자료 사례는 **UK Biobank 하나에 몰린다**(신청·유료 사례 12건 중 7건이 UKB — A01·A04·A05·A10). A02·A06은 신청 자료 사례를 찾지 못했다 — "없다"가 아니라 이번 검색에서 "못 찾았다".

## ③ 계산 자원 — 이 노트북(CPU, 메모리 12GB)

| # | 가공 자료로 시작하면 | 원시 자료부터면 | 근거 |
|---|---|---|---|
| A00 | 된다 | 정렬·변이 호출은 메모리 부족 → 클라우드 | `precision-oncology/compute-options.md` |
| A01 | 된다 (빈도 요약표) | 엑솜 재호출은 표본당 수십 GB 파일, UKB는 자체 클라우드 안에서만 분석(유료) | [추론] 🧠 |
| A02 | 수십만 세포까지 된다 | 100만 세포 이상은 디스크 기반 읽기(backed)나 Dask로 쪼개야 함 — 문서가 이 방식을 안내 🌐 | [추론] |
| A03 | **GPU 사실상 필수** — UNI 특징 추출에 V100 GPU 1대로 110.55시간(코호트 전체) 🌐 | 같음 | 🌐 arXiv 2502.06750 |
| A04 | 된다 (요약통계 MR, UKB-PPP 표) | DIA-NN 한 라이브러리 RAM 약 2.3GB 로그 🌐 → 될 수도 있음. alphaDIA는 64GB 권장 🌐 | [추론] |
| A05 | 된다 (NMR 값 표) | LC-MS 재처리는 자료 크기에 따라 | [모름] |
| A06 | 된다 (종 비율표) | 메타유전체 조립은 큰 메모리 | 🧠 |
| A07 | 된다 (공개 내성 유전형 표, 세균 유전체 수천 개) | 세균 유전체는 작아 조립도 가능할 것 | [추론] |
| A08 | 된다 (어레이 행렬, 시계 계산은 선형식) | 바이설파이트 시퀀싱 정렬은 무거움 | [추론] |
| A09 | 된다 (IEDB 표, NetMHCpan) | 수용체 대량 서열은 중간 | [추론] |
| A10 | 된다 (요약통계 MR·LDSC) | 개인 수준 UKB 분석은 유료 클라우드 | 🧠 |
| A11 | 된다 (count 행렬) | — | [추론] |
| A12 | 된다 (GDSC·PRISM 표). L1000 전체 행렬은 부분 읽기 | — | 🧠 |

## ④ 포화 신호 — "같은 틀" 논문의 PubMed 연도별 건수

검색식은 분야마다 **가장 흔히 복제되는 틀** 하나를 골라 고정했다(`scripts/sat.tsv`). 분야 전체 논문 수가 아니다. 2026-12-16 조회.

| # | 같은 틀 | 2015 | 2020 | 2025 | 2025÷2020 |
|---|---|---|---|---|---|
| A00 | TCGA + 면역항암 + 시그니처·예후 | 8 | 366 | 1,561 | 4.3 |
| A01 | 희귀질환 엑솜·유전체 재분석·진단율 | 1 | 11 | 43 | 3.9 |
| A02 | 단일세포 + 예후 시그니처 + GEO/TCGA | 0 | 14 | 583 | 41.6 |
| A03 | 병리 영상·공간 전사체 + 딥러닝 | 0 | 106 | 592 | 5.6 |
| A04 | 단백체·pQTL + MR, 또는 UKB + Olink | 1 | 14 | 599 | 42.8 |
| A05 | 대사체 + MR 또는 UKB | 4 | 14 | 330 | 23.6 |
| A06 | 장내 미생물 + MR | 0 | 10 | 544 | 54.4 |
| A07 | 내성 + 전장 유전체·감시 | 76 | 571 | 1,638 | 2.9 |
| A08 | 후성유전 시계 | 31 | 151 | 599 | 4.0 |
| A09 | TCR·HLA·면역펩타이드 + 측정 | 145 | 418 | 631 | 1.5 |
| A10 | 제목에 "Mendelian randomization" | 87 | 455 | 4,366 | 9.6 |
| A11 | GEO "허브 유전자·생물정보 분석" (암 제외) | 46 | 493 | 1,344 | 2.7 |
| A12 | CMap·L1000·GDSC·재창출 + 발현 | 51 | 172 | 526 | 3.1 |

읽는 법: 5년 사이 **수십 배**로 뛴 틀(A02·A04·A05·A06, 그리고 절대 수 4,366의 A10)은 MR·시그니처처럼 **공개 요약통계에 같은 절차를 돌리는 복제 장르**다 [추론: 검색식이 그 장르를 겨냥했으므로]. A01·A09는 같은 틀의 반복이 적다. A07·A11은 오래전부터 크다.
한계: 검색식 하나에 따라 수가 크게 달라진다. 분야끼리 절대 수 비교보다 **같은 행 안의 증가율**로 읽는다.

## ⑤ 약학과의 연결 — 약물·처방·약물 반응과 닿는 곳

| # | 닿는 곳 | 사례 근거 |
|---|---|---|
| A00 | 표적치료·면역항암제 선택, 반응 예측 | TIDE 30127393 |
| A01 | 약물 표적 유전자의 기능소실 사람으로 표적 안전성 판단 | Minikel 32461653 |
| A02 | 약물 표적·수용체가 어느 세포에 있나 | Sungnak 32327758 (바이러스 진입 단백질 = 약물 표적 후보) |
| A03 | 사진으로 MSI 판정 → 면역항암제 대상 선별 | Kather 31160815 |
| A04 | 혈장 단백질 = 약물 표적, MR로 표적 검증 | Zheng 32895551 |
| A05 | 약물·약물 대사체가 혈중 측정값에 직접 보임 | Gentry 38052229(사람 대사체) — 약물 대사체 전용 사례는 미확인 [모름] |
| A06 | 약물이 장내 미생물을 바꾸고, 미생물이 약효를 가린다 | Forslund 26633628 (메트포르민) |
| A07 | 항생제 내성 예측 = 처방 선택 | Nguyen 30333126 (MIC 예측) |
| A08 | 약물이 노화 시계를 바꾸는가 정도 — 약하다 [추론: 사례 표에 약물 연구가 없음] | — |
| A09 | HLA 대립유전자와 약물 과민반응(약물유전) | 기억상 HLA-B*57:01–아바카비르, 미확인 이번 검색 / Karnes 28490672 |
| A10 | 유전 근거로 약물 표적 승인율 예측, 바이오뱅크 약물유전 | King 31830040 · McInnes 33237584 |
| A11 | 진단 유전자 묶음(결핵·패혈증) — 약물과는 간접 | Sweeney 26907218 |
| A12 | 약물 반응 그 자체가 측정값 | Geeleher 24580837 |

## 출처 (웹 검색, 2026-12-16)

- NCBI Pathogen Detection: https://www.ncbi.nlm.nih.gov/pathogens/ · https://ncbi.nlm.nih.gov/pathogens/antimicrobial-resistance/AMRFinder
- curatedMetagenomicData NEWS: https://bioconductor.org/packages/devel/data/experiment/news/curatedMetagenomicData/NEWS
- IEDB 2024 update (Vita 외, *NAR* 2025, doi:10.1093/nar/gkae1092): https://www.ncbi.nlm.nih.gov/pmc/articles/PMC11701597/
- MetaboLights 통계: https://www.ebi.ac.uk/metabolights/statistics
- DIA-NN 메모리 로그: https://github.com/vdemichev/DiaNN/issues/1807 · alphaDIA: https://alphadia.readthedocs.io/en/latest/guides/libfree-gui.html
- Scanpy backed/Dask: https://scverse-tutorials.readthedocs.io/en/latest/notebooks/scverse_data_backed.html · https://scanpy.readthedocs.io/en/stable/tutorials/experimental/dask.html
- 병리 특징 추출 시간: https://arxiv.org/abs/2502.06750
