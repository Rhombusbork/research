# 7~12단계(분석·검증·DB)만으로 학술지에 실린 사례

2026-12-16 수집(1차 41건 → 2차 +40건 → 3차 +101건 → 4차 +100건 → 5차 +101건 → 6차 +102건 = 485건). 질문: "새 실험 없이, 남이 만든 자료를 분석해서 학술지에 실린 연구가 있나?"
**§1~§4 표는 전수가 아니다** — 1차는 웹 검색 약 10건 + PubMed 조회, 2차는 방향별 PubMed 검색식 7개(Q1~Q7)의 관련도 상위 10건, 3차는 검색식 30개(Q8~Q37)의 관련도 상위 15건(중복·기존 사례 제외 352편 → 방법 절에 실험·자체 환자 낱말이 없는 것 위주로 101건)에서 골랐다(`survey/queries.tsv`, `survey/expand3*`·`expand4*`). 4차는 검색식 27개(Q38~Q64)의 관련도 상위 15건(중복·기존 사례 제외 312편)에서 100건을 골랐다 — §1 87 · §2 3 · §3 4 · §4 6, 고른 이유는 `survey/expand5_picked.tsv`. 5차는 검색식 27개(Q65~Q91)의 관련도 상위 15건(중복·기존 사례 제외 292편)에서 101건을 골랐다 — §1 91 · §2 1 · §3 2 · §4 7, 고른 이유는 `survey/expand6_picked.tsv`. 5차는 실험·자체 환자 낱말이 없는 후보에서만 골랐고 프리프린트 4편은 뺐으며, 자료 공개 문구가 없는 논문은 초록으로 판정해 🧾로 적었다. VigiBase 3건은 문구가 VigiAccess 공개라 적었으나 사례 수준 자료의 접근 조건은 확인하지 않아 ❓로 적었다. 6차는 검색식 27개(Q92~Q118)의 관련도 상위 15건(중복·기존 사례 제외 323편)에서 102건을 골랐다 — §1 91 · §3 1 · §4 10, 고른 이유는 `survey/expand7_picked.tsv`. 6차는 종양 유전체 밖 공개 자료(NHANES·KNHANES·CDC WONDER·Open Payments·규제 문서·공개 영상)와 정량 약리(발표 요약값 모형)를 겨냥했다. 가입만 하면 받는 자료(Project Data Sphere·KNHANES)는 §1, 기관 약정이 필요한 자료(All of Us·건강보험 청구)는 §4에 넣었다. 🧾 행은 자료 공개 문구가 없거나 자료를 가리키지 않아 초록으로 판정한 것이다. 실험 낱말이 하나라도 있으면 PMC 본문에서 그 문장을 읽어 Human Protein Atlas(HPA) 공개 염색 사진 인용일 때만 §1에 남겼다. 2·3차 행의 저자·학술지·연도는 PubMed XML에서 스크립트로 옮겼다. 3차 행의 주제 설명은 제목·초록을 보고 내가 줄인 것이다. 빈도는 §6 체계 표본만 근거다.
**§1 판정 기준**: 자료 공개 문구가 공개 자료만 가리키고, 방법 절에 세포·동물 실험이나 자체 환자 모집 문구가 없다.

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
| 2024 | Cai 외, DepMap 다중오믹스 합성 증강 (39614072) | *Nat Commun* | DepMap | 📄 | 세포주 자료를 생성모형으로 늘려 예측력 향상, 합성 자료 공개 |
| 2025 | Carli 외, CellHit 약물 감수성 원리 학습 (39952993) | *Nat Commun* | 공개 세포주 발현·약물 반응 | 📄 | 세포주에서 배운 약물 반응 규칙을 환자로 — 화학·표적 약물 |
| 2026 | Tran 외, DrugMiR 화학요법 반응 다중오믹스 모형 (42867970) | *Brief Bioinform* | 공개 자료(코드 GitHub) | 📄 | 화학요법 반응 예측 — 면역항암제 밖 |
| 2024 | Lakbir 외, CIBRA 유전 변이의 계통적 영향 (39230704) | *Bioinformatics* | 공개 자료만 | 📄 | 변이가 전사체 전체에 미치는 영향의 크기를 재는 도구 |
| 2026 | Parsa 외, PIMO 경로 기반 다중오믹스 상호작용 (42412808) | *Bioinformatics* | TCGA(cBioPortal) | 📄 | 해석 가능한 다중오믹스 생존 모형 |
| 2024 | Wang 외, TG468 텍스트 그래프 신경망 반응 예측 (38390990) | *Brief Bioinform* | 논문 안 자료 | 📄 | 면역항암제 반응 예측 |
| 2026 | Azimzade 외, 설명가능 기계학습 다중오믹스 (42185288) | *Nat Commun* | 공개 자료 — "새 실험 자료 없음" 명시 | 📄 | — |
| 2025 | Langtry 외, 췌장암 보체 유전자 (41315260) | *Nat Commun* | ICGC(캐나다·호주) | 📄 | — |
| 2026 | García-Heredia 외, NUMB 스플라이싱 전환 (42343463) | *Genome Biol* | 공개 자료만(GEO 등) | 📄 | — |
| 2026 | Vaeyens 외, BRAF·EGFR·KRAS 변이형별 상호배타성 (42253180) | *Int J Cancer* | 공개 자료(코드 GitHub) | 📄 | 유전자 단위가 아니라 **변이형 단위**로 다시 잼 — 질문의 해상도 바꾸기 |
| 2024 | Mirza 외, 위암 ERBB2 증폭의 인종 차이 (38991830) | *J Natl Cancer Inst* | AACR GENIE | 📄 | 표적치료 표지자의 인구집단 차이 — 한국 소속 공저자 |
| 2024 | Kazandjian 외, BRAF 변이 암의 임상·유전체 지형 (38275886) | *Cancers (Basel)* | cBioPortal | 📄 | 표적치료 변이 하나를 범암종으로 |
| 2024 | Tsilimigras 외, 간내 담관암 유전체의 인종·성별 차이 (39251514) | *Ann Surg Oncol* | GENIE(공개) | 📄 | 하위군 비교 |
| 2025 | Braun 외, 방광암 유전체 특성 (41373802) | *Int J Mol Sci* | AACR GENIE | 📄 | — |
| 2025 | El Moheb 외, 췌장 선암 유전 변이 종합 (41187942) | *Cancer Med* | 공개 GENIE·cBioPortal | 📄 | — |
| 2026 | Grabski 외, 나이에 따른 종양 유전 변화 (42120871) | *NPJ Aging* | cBioPortal | 📄 | 나이라는 축으로 범암종 재분석 |
| 2026 | Pilco-Janeta 외, KRAS G12C 유병률 — 히스패닉 대 비히스패닉 (42641173) | *Cancer Res Commun* | MSK-CHORD + GENIE | 📄 | 표적치료 대상 비율의 인구집단 차이 |
| 2026 | Yaacov 외, APOBEC 변이 서명과 면역항암제 이득 (42378718) | *ESMO Open* | MSK-CHORD | 📄 | — |
| 2026 | Sun 외, 절제 불가 비소세포폐암 표지자 일치 치료(표적·면역) 생존 (42723680) | *Transl Lung Cancer Res* | MSK-CHORD | 🧾 | 표적치료 효과를 실제 진료 자료로 |
| 2026 | Yang 외, SMARCA4 변이와 전이·생존 (42084806) | *Discov Oncol* | cBioPortal | 📄 | — |
| 2026 | Gusakova 외, CREBBP/EP300 + POLE/POLD1 동시 변이 = TMB 고위 하위군 (42589679) | *Int J Mol Sci* | 공개 자료 | 📄 | — |
| 2026 | Szilvási 외, CA15-3·CEA 상승의 전이 부위별 차이 (42883751) | *Int J Mol Sci* | MSK-CHORD | 📄 | 종양표지자 시계열 — 진료 기록 축 |
| 2024 | Kang 외, 정상-종양 단일세포 생태계 1천여 명 (38744958) | *Nat Commun* | 공개 단일세포·공간 자료 모음 | 📄 | 한국 연구진. 공개 단일세포 자료를 모아 범암종 지도 |
| 2024 | Jang 외, 교모세포종 성별 차이 다중오믹스 (38491408) | *Biol Sex Differ* | TCGA·CPTAC·GLASS | 📄 | 한국 연구진 |
| 2025 | Song 외, 네트워크 전파로 대사 예후 서명 (41340131) | *J Transl Med* | 공개 자료만 | 📄 | 한국 연구진 |
| 2024 | Kim 외, 대장암 RNA 예후 표지 다기관 집단 (38542291) | *Int J Mol Sci* | GEO | 📄 | 한국 연구진 |
| 2024 | Chung 외, 간세포암 HS2ST1 발현 예후 (39153155) | *Genes Genomics* | TCGA·GTEx | 📄 | 한국 연구진. 포화된 "단일 유전자 예후" 장르 |
| 2025 | Biswas 외, CYP2C9*2·*3, VKORC1 위험 표현형 유병률 (41050406) | *Front Pharmacol* | 공개 저장소 | 📄 | **약물유전**, 종양 밖 |
| 2024 | Shi 외, TCGADEPMAP (39009815) | *Nat Cancer* | TCGA + DepMap + PDX(figshare 공개) | 📄 | 세포주 의존성을 환자로 번역 |
| 2020 | Haddad 외, 세포용해 점수와 면역억제 미세환경 (33067480) | *Sci Rep* | TCGA | 🧾 | ⑧ |
| 2022 | Barbosa-Silva 외, 공격적 암의 분자 서명 — 자료과학 접근 (35565454) | *Cancers (Basel)* | GDC | 📄 | ⑨ |
| 2022 | Che 외, 폐선암 유비퀴틴화 모형과 면역 (35281055) | *Front Immunol* | TCGA·GEO | 📄 | ⑧ |
| 2024 | Ahn 외, 약물유전자 별표 대립유전자 명명의 모순 (38674455) | *Genes (Basel)* | 1000 Genomes | 📄 | ④ **약물유전 자료 결함** — 한국 소속 |
| 2024 | Cai 외, DeePathNet 경로 기반 트랜스포머 (39530738) | *Cancer Res Commun* | 공개 자료 | 📄 | ⑨ |
| 2024 | De Landtsheer 외, 모형 앙상블로 해석 가능한 약물 감수성 예측 (39494610) | *Brief Bioinform* | 공개 자료(코드 공개) | 📄 | ⑨ |
| 2024 | Dey 외, MAGICAL 합성 치사·생존 상호작용 분류기 (39186799) | *PLoS Comput Biol* | 공개 자료, 예측 DB 공개 | 📄 | ⑨ + 재사용물 |
| 2024 | Gao 외, 투명세포 신세포암 ERBB2 (39353993) | *Sci Rep* | 공개 자료(HPA 면역염색 포함) | 📄 | ⑧ |
| 2024 | Hakobyan 외, 변이 서명과 세포 신호의 범암종 상호작용 (38783997) | *iScience* | PCAWG 서명 등 공개 자료 | 📄 | ② 출처 교차 |
| 2024 | Jain 외, 폐 편평세포암 MYC·인핸서 증폭과 유전 조상 (39447097) | *JCO Precis Oncol* | TCGA | 📄 | ⑥ 조상 하위군 |
| 2024 | Jiang 외, 조직 사진 트랜스포머 마스크 사전학습 (39006998) | *J Pathol Inform* | TCGA + DHMC-RCC(공개) | 📄 | ⑤ |
| 2024 | Jin 외, DD-PRiSM 약물 조합 시너지 예측 (39800875) | *Brief Bioinform* | NCI60·NCI-ALMANAC·CCLE | 📄 | ⑨ — 한국 소속 |
| 2024 | Lee 외, 전립선암 인종별 유전체·전사체 (36810713) | *J Racial Ethn Health Disparities* | GENIE v11(cBioPortal) | 📄 | ⑥ |
| 2024 | Liu 외, 비소세포폐암 치료별 예후 변이 (38956553) | *BMC Pulm Med* | GENIE BPC NSCLC v2.0-public(cBioPortal) | 📄 | ⑥ 치료별 하위군 |
| 2024 | Lu 외, 폐선암 cathepsin L 예후·면역치료 (39687501) | *Cancer Inform* | 공개 자료(HPA 면역염색 포함) | 📄 | ⑧ |
| 2024 | Makawi 외, 교모세포종 EGFR 진단 표지자 (39139341) | *Cureus* | TIMER·GEPIA 등 웹 도구 | 🧾 | ⑧ |
| 2024 | Ning 외, 삼중음성 유방암 SIRT3와 선행 항암 감수성 (38476973) | *Cancer Manag Res* | 공개 자료 | 📄 | ⑧ 화학요법 반응 |
| 2024 | Nunes 외, MSS 대장암 동시 변이 예후 하위군 (39587554) | *Mol Cancer* | 공개 자료, 새 자료 없음 | 📄 | ⑥ |
| 2024 | Shaikh 외, 위식도암 온도 민감 TP53 변이의 성별·생존 (39597086) | *Medicina (Kaunas)* | cBioPortal | 📄 | ⑦ 변이형 단위 |
| 2024 | Sherman 외, 1000 Genomes 약물유전자 구조 변이 (39354004) | *Sci Rep* | 1000 Genomes 장독 서열 | 📄 | ⑦ 구조 변이 단위 **약물유전** — 한국 소속 |
| 2024 | Wen 외, 저등급 교종 HDAC 예후 인자 기계학습 (39714729) | *Discov Oncol* | TCGA-LGG | 📄 | ⑧ |
| 2024 | Yang 외, 두경부암 Hedgehog 6유전자 서명 (38409358) | *Sci Rep* | GEO·TCGA | 📄 | ⑧ |
| 2024 | Zhang 외, 전립선암 아노이키스 예후 모형 (38572916) | *Mol Genet Genomic Med* | TCGA·GEO | 📄 | ⑧ |
| 2025 | Arter 외, NTRK·RET 융합 암의 TMB (39950716) | *Cancer Med* | AACR GENIE | 📄 | ⑥ |
| 2025 | Arter 외, 폐암 세 부류 변이별 TMB 조사 (39995769) | *Lung Cancer (Auckl)* | AACR GENIE | 📄 | ⑥ |
| 2025 | Chen 외, 간세포암 OATP 약물 수송체 (40734706) | *Front Genet* | 공개 자료 | 📄 | ⑧ 약물 수송체 |
| 2025 | Chen 외, 면역항암제 간담도 이상반응 (41243429) | *Thorac Cancer* | FAERS | 📄 | ⑪ |
| 2025 | Cheng 외, HER2 증폭 대장암의 RAS/RAF·PIK3CA 동반 변이 (40742050) | *Oncologist* | cBioPortal | 📄 | ⑥ 표적치료 내성 하위군 |
| 2025 | Cheng 외, 약물 표적 유전체 전반 멘델 무작위화 (40820226) | *Sci Rep* | eQTLGen 등 GWAS 요약 | 📄 | ② 멘델 무작위화 |
| 2025 | Damuzzo 외, ALK 양성 폐암 ALK 억제제 간접 비교 (40416880) | *Front Oncol* | 발표된 임상시험 결과 | 📄 | ⑫ 발표 결과 재합성 |
| 2025 | El-Masry 외, p53 억제제 IC50 그래프 신경망 (41441912) | *J Comput Aided Mol Des* | GDSC | 📄 | ⑨ |
| 2025 | Geereddy 외, 정상피종 분자 특성 (41154418) | *Cancers (Basel)* | AACR GENIE | 📄 | ⑩ 희귀 암종 지형 |
| 2025 | Gobel 외, 혐색소 신세포암 유전 동인 (41465847) | *Life (Basel)* | AACR GENIE | 📄 | ⑩ |
| 2025 | Goglia 외, 범암종 FOXA1 증폭과 불량 예후 (39254651) | *J Natl Cancer Inst* | AACR GENIE 87,000+ 시료 | 🧾 | ⑥ |
| 2025 | Gusakova 외, CREBBP·EP300 도메인 변이와 과변이·생존 (41301688) | *Biomedicines* | cBioPortal | 📄 | ⑦ 도메인 단위 |
| 2025 | Ha 외, GDSC 약물 반응 회귀 알고리즘 비교 (39806500) | *BMC Res Notes* | GDSC | 📄 | ⑨ 방법 비교 — 한국 소속 |
| 2025 | Hsia 외, 비인두암 분자 특성 (40361470) | *Cancers (Basel)* | AACR GENIE | 📄 | ⑩ |
| 2025 | Hsia 외, 여포성 갑상선암 체세포 변이 (41590496) | *J Pers Med* | AACR GENIE | 📄 | ⑩ |
| 2025 | Hsia 외, 척삭종 유전체 특성 (39941902) | *Cancers (Basel)* | AACR GENIE | 📄 | ⑩ |
| 2025 | Jiao 외, 폐선암 DLGAP5 표지자 (41326883) | *Discov Oncol* | TCGA-LUAD 등 | 📄 | ⑧ — 한국 소속 |
| 2025 | Khatun 외, 전립선암 TMBIM6 ceRNA 망 (41516091) | *Int J Mol Sci* | 공개 자료, 새 자료 없음 | 📄 | ⑧ — 한국 소속 |
| 2025 | Kim 외, 좌·우측 대장암 유전체 비교 (41113969) | *Am J Cancer Res* | GENIE BPC 750명 | 🧾 | ⑥ — 한국 소속 |
| 2025 | Leach 외, 혈관육종 유전체·인구 특성 (41301029) | *Cancers (Basel)* | AACR GENIE | 📄 | ⑩ |
| 2025 | Li 외, 면역항암제 병용 독성 양상 (40959085) | *Front Immunol* | FAERS | 📄 | ⑪ |
| 2025 | Lin 외, 폐암 진행 관련 표지자 통합 분석 (41031217) | *Int J Genomics* | TCGA-LUAD 등 | 📄 | ⑧ |
| 2025 | Liu 외, 난소암 약물 표적 멘델 무작위화 (39972314) | *J Ovarian Res* | GWAS 요약 | 📄 | ② 멘델 무작위화 |
| 2025 | Liu 외, 방광암 항체-약물 접합체 위험 신호 (41341429) | *Clin Epidemiol* | FAERS | 📄 | ⑪ |
| 2025 | Liu 외, 위암 지방산 아형과 면역대사 (40492126) | *Front Oncol* | 공개 자료 | 📄 | ⑧ |
| 2025 | Lu 외, 독소루비신 이상반응 + 네트워크 약리 (41006479) | *Sci Rep* | FAERS | 📄 | ⑪ |
| 2025 | Manolakos 외, 비소세포폐암 KRAS·SMARCA4 동시 변이와 생존 (41007704) | *Biomedicines* | GENIE BPC | 📄 | ⑥ |
| 2025 | Mohammadi 외, NTRK 계열 예후 표지자 평가 (40061872) | *Bioinform Adv* | 공개 자료 | 📄 | ⑧ |
| 2025 | Nguyen 외, 위암 예후·면역치료 딥러닝 (41444960) | *J Transl Med* | TCGA-STAD | 📄 | ⑤ |
| 2025 | Pan 외, 혈장 단백과 대장암 위험 단백체 전반 MR (40462010) | *Clin Proteomics* | UK Biobank 등 요약 통계(공개) | 📄 | ② 멘델 무작위화 |
| 2025 | Perfetto 외, BRAF 변이 부류별 내성 회피 단서 (40201310) | *Cancer Drug Resist* | cBioPortal | 📄 | ⑦ 부류 단위 |
| 2025 | Sharie 외, 폐선암 골전이 임상유전체 (40128173) | *Cancer Control* | MSK-MET 4,064명 | 🧾 | ⑥ 전이 부위 하위군 |
| 2025 | Shi 외, 항체-약물 접합체 위장 독성 (40033454) | *BMC Pharmacol Toxicol* | FAERS | 📄 | ⑪ |
| 2025 | Song 외, 면역항암제 감염 이상반응 (41208964) | *Front Immunol* | FAERS | 📄 | ⑪ |
| 2025 | Song 외, 약물감시 + 유전 근거로 유방암 약물·적응증 (41272700) | *J Transl Med* | FAERS + GWAS 요약 | 📄 | ② 출처 교차 |
| 2025 | Tasci 외, 교모세포종 약물 재창출 하이브리드 특징 선택 (41465295) | *Int J Mol Sci* | GDSC | 📄 | ⑨ |
| 2025 | Xiao 외, 비소세포폐암 C4BPA 유전 근거 약물 표적 (41053817) | *Hum Genomics* | GWAS 요약 + 단일세포 | 📄 | ② 멘델 무작위화 |
| 2025 | Xu 외, 약물 유발 면역 매개 포도막염 (41327638) | *BMJ Open Ophthalmol* | FAERS | 📄 | ⑪ |
| 2025 | Xu 외, 위암 고빈도 표지자·표적 우선순위 (41454296) | *BMC Cancer* | 공개 자료 | 📄 | ⑧ |
| 2025 | Yang 외, AI-HOPE-TP53 대화형 분석 에이전트 (40940961) | *Cancers (Basel)* | cBioPortal | 📄 | ⑨ 도구 |
| 2025 | Ye 외, 면역항암제 신증후군 (41087308) | *Ren Fail* | FAERS | 📄 | ⑪ |
| 2025 | Zeng 외, 췌장암 ADA 메틸화·과발현 (41258527) | *Discov Oncol* | 공개 자료(보충표 S1) | 📄 | ⑧ |
| 2025 | Zhang 외, 범암종 ENOPH1 (39955431) | *Discov Oncol* | 공개 자료 | 📄 | ⑧ |
| 2025 | Zhang 외, 범암종 MS4A2 — 폐선암 (40607924) | *Int J Surg* | 공개 자료 | 📄 | ⑧ |
| 2025 | Zhang 외, 해석 가능한 전이학습으로 항암제 내성 표적 (41020875) | *Curr Issues Mol Biol* | 공개 자료 | 📄 | ⑨ |
| 2025 | Zhu 외, 신규 항암제 간질성 폐질환 (40166653) | *EClinicalMedicine* | FAERS + JADER | 📄 | ⑪ 두 DB 교차 |
| 2025 | Zuo 외, 혈장 단백체 멘델 무작위화·공국재 (40740240) | *J Cancer* | 단백체 GWAS 요약(공개) | 📄 | ② 멘델 무작위화 |
| 2026 | Aksu 외, ERBB2/HER2 변이 대장암 지형 (42536421) | *Oncologist* | cBioPortal | 📄 | ⑩ |
| 2026 | AlMulla 외, 범암종 약물유전 변이 다중오믹스 (42558488) | *Front Bioinform* | TCGA 등 공개 자료 | 📄 | ② **약물유전 × 종양** |
| 2026 | Boman 외, 전사체 완충 검출로 필수 유전자 의존성 (42846490) | *Bioinform Adv* | DepMap 등(코드 공개) | 📄 | ⑨ |
| 2026 | Elloumi 외, CellMinerCDB 2.2 (41312628) | *Nucleic Acids Res* | 공개 세포주·환자 유래 모형 자료 | 🧾 | ④ 자료 통합 자원 |
| 2026 | Ferreira 외, 방광암 CTSV 후성-면역 지형 (42649617) | *Int J Urol* | SORC 등 공개 자료 | 📄 | ⑧ |
| 2026 | Gobel 외, 역형성 상의세포종 변이 지형 (42011997) | *Biomol Biomed* | AACR GENIE | 📄 | ⑩ |
| 2026 | Hsia 외, 구인두 편평세포암 유전체 지형 (41752918) | *Life (Basel)* | AACR GENIE | 📄 | ⑩ |
| 2026 | Ji 외, 위암 해석 가능한 딥러닝 표지자 — 보조 항암 이득 (42098261) | *NPJ Precis Oncol* | TCGA-STAD | 📄 | ⑤ 사진(GPU) |
| 2026 | Jiang 외, 젊은·고령 자궁내막암 유전체·면역 차이 (41743739) | *Front Immunol* | MSK-MET | 📄 | ⑥ |
| 2026 | Lodenquai 외, 저분화 위암 유전체 지형 (41752847) | *Life (Basel)* | AACR GENIE | 📄 | ⑩ |
| 2026 | Nalela 외, 전이암 사망 위험 설명가능 AI (41529257) | *JMIR Cancer* | MSK-MET | 📄 | ⑨ |
| 2026 | Ostafe 외, 부검·진료 집단의 잔여 전이 친화성 (43091381) | *Med Sci (Basel)* | 일본 부검 자료(보충표) + 공개 집단 | 📄 | ② 출처 교차 |
| 2026 | Shi 외, 세포주 의존성 지도를 환자로 — 비지도 영역 적응 (42339999) | *Genet Epidemiol* | DepMap | 📄 | ② 세포주→환자 |
| 2026 | Singh 외, 인과 통합 사다리 — 치료 표적 근거 등급 (42827450) | *Front Syst Biol* | 공개 자원(표 1) | 📄 | ① 표적 평가를 인과 근거 단계로 |
| 2026 | Tornesello 외, 방광암 TP53·TERT 프로모터 동시 변이와 생존 (41878440) | *Front Immunol* | cBioPortal | 📄 | ⑥ |
| 2026 | Zheng 외, 항체-약물 접합체 심장 이상반응 (40891914) | *Int J Surg* | FAERS | 📄 | ⑪ 약물감시 불균형 분석 |
| 2024 | Ahmed 외, 교모세포종 저산소 예후 시그니처 — 벌크·단일세포 (38339384) | *Cancers (Basel)* | GEO·cBioPortal | 📄 | ⑧ |
| 2024 | Almouhanna 외, 두경부암 ESR1 시그니처와 추정 약물 감수성 (38279245) | *Int J Mol Sci* | 공개 자료(보충) | 📄 | ② 약물 감수성 추정 |
| 2024 | Cai 외, 대장암 항암 내성 자가포식 유전자 AGT (39557714) | *Discov Oncol* | TISCH·TCGA·HPA | 📄 | ⑧ |
| 2024 | Cho 외, 미만성 거대 B세포 림프종 변이 예후 시그니처 (38485750) | *Sci Rep* | cBioPortal(DFCI 등) | 📄 | ⑧ |
| 2024 | Deng 외, Multiomics2Targets — 전사·단백·인산화 자료에서 표적 (39127042) | *Cell Rep Methods* | CPTAC 등 공개 자료 | 📄 | ⑨ 도구 |
| 2024 | Greco 외, 투명세포 신장암 영상유전체 지질 대사 (39125543) | *Diagnostics (Basel)* | TCIA·TCGA-KIRC | 📄 | ⑤ 영상 |
| 2024 | Hakariya 외, 미국 철회 뒤 일본·유럽의 항암제 승인 지속 (38987923) | *Clin Transl Sci* | 공개 규제 자료 | 🧾 | ⑫ |
| 2024 | Hernandez-Gamarra 외, CARTAR CAR-T 표적 탐색 웹 도구 (38975894) | *Brief Bioinform* | TCGA·GTEx(Xena)·CCLE | 📄 | ⑨ 도구 |
| 2024 | Hibbs 외, 더피 음성 호중구 수치와 임상시험 적격성 (39259539) | *JAMA Netw Open* | ClinicalTrials.gov 등록 시험 | 🧾 | ① 참여 기준이 특정 집단을 빼는가 |
| 2024 | Huang 외, 교모세포종 면역 침윤 아형 (38363895) | *Medicine (Baltimore)* | GEO | 📄 | ⑧ |
| 2024 | Hwang 외, 투명세포 신장암 성별 특이 생존 변이 (38982123) | *Sci Rep* | TCGA(보충 자료) | 📄 | ⑥ — 한국 소속 |
| 2024 | Ji 외, IDH 야생형 교모세포종 다중오믹스 군집·MRI 대리 지표 (38890658) | *J Transl Med* | 공개 자료(보충 문서 URL) | 📄 | ⑤ 영상 |
| 2024 | Jiang 외, 고등급 신경교종 BTK 발현 영상 예측 (38381384) | *J Imaging Inform Med* | TCIA·TCGA | 🧾 | ⑤ 영상 |
| 2024 | Lan 외, 난소암 MECOM 전사체 동형 (39427186) | *J Ovarian Res* | TCGA 전사체 동형 | 📄 | ⑦ 동형 단위 |
| 2024 | Liu 외, 신속 승인 항암제의 임상 이득·규제 결과 (38583175) | *JAMA* | FDA 공개 문서 | 🧾 | ⑫ |
| 2024 | Luo 외, 간암 구리 대사 lncRNA 예후 (39697711) | *Transl Cancer Res* | TCGA-LIHC | 🧾 | ⑧ |
| 2024 | Muquith 외, 임상 시퀀싱에서 인종 관련 변이의 포화 분석 (38297963) | *Oncologist* | cBioPortal | 📄 | ⑥ |
| 2024 | Piroozkhah 외, 위장관암 NPC2·ITGAV 다중오믹스 (39690926) | *Cancer Rep (Hoboken)* | 공개 자료·HPA | 📄 | ⑧ |
| 2024 | Qin 외, 두경부암 TGF-β1 발현 영상 예측 (39309414) | *Am J Nucl Med Mol Imaging* | TCIA·TCGA | 🧾 | ⑤ 영상 |
| 2024 | Sepich-Poore 외, 암 미생물 신호의 분석법 변동에 대한 강건성 (38396294) | *Oncogene* | TCGA 미생물 판독 재처리 | 📄 | ④ **자료 결함 논쟁 재검증** |
| 2024 | Sánchez-Marqués 외, TCGA 불균형을 줄인 자료 중심 기계학습 신경교종 등급 (39060383) | *Sci Rep* | TCGA | 🧾 | ④·⑨ |
| 2024 | Wang 외, 범암종 XRCC1 — 저등급 신경교종 (38217545) | *Aging (Albany NY)* | 공개 저장소 | 📄 | ⑧ |
| 2024 | Yin 외, 간세포암 미토파지 유전자 예후 (38482447) | *Transl Cancer Res* | TCGA·GEO·HPA | 📄 | ⑧ |
| 2024 | You 외, 구리 사멸 유전자 예후·면역 침윤 (38187219) | *Heliyon* | 공개 저장소 | 📄 | ⑧ |
| 2024 | Yu 외, 위암 TCHH 예후 (38434179) | *Clin Exp Gastroenterol* | TCGA-STAD·HPA | 📄 | ⑧ |
| 2024 | Zhang 외, 난소암 약물 내성 AI 아형 분류 (39239109) | *EPMA J* | 공개 자료 | 🧾 | ⑨ |
| 2024 | Zheng 외, 자궁내막암 인종·POLE·POLD1 변이와 생존 (38231514) | *JAMA Netw Open* | 공개 유전체 자료 | 🧾 | ⑥ |
| 2024 | Zhou 외, 중국 항암제 가격 협상 (38166148) | *PLoS Med* | 공개 가격·승인 자료 | 📄 | ⑫ |
| 2025 | Abubakari 외, 흑색종 케라틴 유전자 메타분석 (40722520) | *Diagnostics (Basel)* | 공개 자료·HPA | 📄 | ⑧ |
| 2025 | Alpsoy 외, 전이학습·다중오믹스로 약물 내성 기전 (41309738) | *Sci Rep* | 공개 세포주·환자 자료(코드 GitHub) | 📄 | ⑨ |
| 2025 | Bahari 외, 전이학습으로 전장 유전체 요소별 배경 변이율 (40155429) | *NPJ Precis Oncol* | 공개 자료(보충 URL) | 📄 | ⑨ |
| 2025 | Cai 외, 다중 기울기 순열 생존 분석 (41404730) | *Elife* | 공개 자료 — "계산 연구, 새 자료 없음" | 📄 | ⑨ |
| 2025 | Chaharlashkar 외, 전이 흑색종 핵심 조절 인자 (39820173) | *PLoS One* | 공개 자료(논문 안) | 📄 | ⑧ |
| 2025 | Chen 외, 대장암 방사선 내성 유전자 CDCA4 (40565588) | *Genes (Basel)* | 공개 자료 | 📄 | ⑧ |
| 2025 | Chida 외, DEPTH2 점수 — 증식·면역과 연관, 전신 치료 반응과 무관 (41298765) | *Sci Rep* | cBioPortal·GEO | 📄 | ⑧ |
| 2025 | Dinh 외, CINner 염색체 불안정 단일세포 모의 (40179124) | *PLoS Comput Biol* | 공개 자료(R 패키지) | 📄 | ⑨ |
| 2025 | Dong 외, 위장관 선암 범암종 페롭토시스 유전자 (39944588) | *Transl Gastroenterol Hepatol* | TCGA | 🧾 | ⑧ |
| 2025 | Fang 외, 비스페놀 A 면역 회피 — 네트워크 독성학 (41381070) | *J Int Med Res* | 공개 저장소 | 📄 | ⑧ |
| 2025 | Garibaldi-Ríos 외, 인종·민족별 유방암 유전체 지형 (40136626) | *Diseases* | 공개 자료(논문 안) | 🧾 | ⑥ |
| 2025 | Jamal 외, FDA 승인 위장관암 약물의 임상 이득·평가변수 (41358945) | *Oncologist* | 공개 승인 자료(보충) | 📄 | ⑫ |
| 2025 | Jo 외, 거대언어모형·지식그래프로 전립선암 병리 보고서 병기 판정 (41095693) | *Diagnostics (Basel)* | TCGA 병리 보고서(Zenodo·Mendeley) | 📄 | ⑨ — 한국 소속 |
| 2025 | Kato 외, 범암종 전장 유전체 특징 예후 표지자 (40221813) | *Hum Genomics* | PCAWG | 📄 | ⑦ |
| 2025 | Lakbir 외, 종양 절단 부하 — 구조 변이 불안정성 정량 (40369102) | *NPJ Precis Oncol* | 공개 자료(보충) | 📄 | ⑦ 구조 변이 단위 |
| 2025 | Lee 외, 교모세포종 치료 내성 허브 유전자 CXCL8·IL1A·IL1B (40883024) | *Cancer Genomics Proteomics* | 공개 자료 | 🧾 | ⑧ — 한국 소속 |
| 2025 | Lei 외, 범암종 DDX17 예후·면역 (40526173) | *Discov Oncol* | 공개 자료(보충) | 📄 | ⑧ |
| 2025 | Li 외, 피부 흑색종 노화 분비(SASP) 유전자 예후 점수 (40864319) | *Discov Oncol* | 공개 자료(보충 파일) | 📄 | ⑧ |
| 2025 | Li 외, 급성 골수성 백혈병 SLC22A4 (41235031) | *Mediterr J Hematol Infect Dis* | TCGA-LAML 151명 | 📄 | ⑧ |
| 2025 | Long 외, 고등급 신경교종 포도플라닌 영상 예측 (40554484) | *PLoS One* | TCIA·TCGA | 📄 | ⑤ 영상 |
| 2025 | Niu 외, FLT3 억제제 감수성 면역 표지자 (40115132) | *Blood Sci* | 공개 AML 다중오믹스 | 🧾 | ② |
| 2025 | Oshi 외, HER2 양성 유방암 Hippo 경로와 트라스투주맙 반응 (40544210) | *Ann Surg Oncol* | 공개 집단 | 🧾 | ⑧ |
| 2025 | Patterson 외, 항암제 후속 적응증 경로·기간과 IRA (39369117) | *Ther Innov Regul Sci* | 공개 규제 자료 — "새 자료 없음" | 📄 | ⑫ |
| 2025 | Santos de Macedo 외, 베네토클락스 체외 내성 원천 — 계산 분석 (40222279) | *Hematol Transfus Cell Ther* | Beat AML | 🧾 | ② |
| 2025 | Shukla 외, 유방암 AI 변이 해석 (41127930) | *Clin Transl Sci* | 공개 변이·종양 자료 | 🧾 | ⑨ |
| 2025 | Tian 외, 교모세포종 침윤 유전자 예후 모형 (40155506) | *Sci Rep* | TCGA 등 | 📄 | ⑧ |
| 2025 | Toffaha 외, 베이즈 네트워크 유방암 생존 분석 (41023978) | *BMC Med Inform Decis Mak* | METABRIC(cBioPortal) | 📄 | ⑨ |
| 2025 | Wan 외, IDH 변이 성상세포종 HMGA2 예후 (40379848) | *Acta Neurochir (Wien)* | TCGA 등 | 📄 | ⑧ |
| 2025 | Wang 외, 2022년 소아암 아형별 세계 발생률 (41146926) | *EClinicalMedicine* | CI5 등 공개 암 등록 자료 | 📄 | ⑩ 등록 자료 기술 통계 |
| 2025 | Wang 외, 자궁내막암 CXCL13 발현·예후 (41071252) | *Discov Oncol* | TCGA-UCEC | 📄 | ⑧ |
| 2025 | Wang 외, 섬유모세포 CFD·ANGPTL4와 B세포 계통 (40340806) | *Mol Med* | 공개 자료 — "새 자료 없음" | 📄 | ⑧ |
| 2025 | Yang 외, 방사선 내성 비소세포폐암 젖산화 유전자 (41026305) | *Discov Oncol* | TCGA·GEO | 📄 | ⑧ |
| 2025 | Yu 외, 그래프 주의망으로 맥락별 유전자 의존성 (41291726) | *J Transl Med* | DepMap | 📄 | ⑨ |
| 2025 | Zhang 외, 방사선 유래 유전자 청사진 유방암 분류 (40983794) | *Discov Oncol* | 공개 자료(Mendeley) | 📄 | ⑧ |
| 2025 | Zhang 외, 골육종 염증 예후 모형 (41201557) | *Discov Oncol* | 공개 자료 | 📄 | ⑧ |
| 2025 | Zhang 외, 간세포암 세포사멸 유전자 예후 (40861804) | *J Cancer* | TCGA-LIHC | 📄 | ⑧ |
| 2025 | Zheng 외, 범암종 CTSC 예후·면역 표지자 (41266623) | *Discov Oncol* | 공개 자료 | 📄 | ⑧ |
| 2025 | Zhu 외, 젊은·비젊은 유방암 면역 지형 (41063765) | *Breast Care (Basel)* | METABRIC 등 | 🧾 | ⑥ |
| 2026 | Alorfi 외, p53 표적 치료 완료 임상시험 단면 분석 (42888573) | *Medicine (Baltimore)* | ClinicalTrials.gov | 🧾 | ⑫ |
| 2026 | Arogyasami 외, RareCure 희귀 육종 치료 후보 발굴 AI 파이프라인 (42211289) | *Cureus* | TCGA-SARC | 📄 | ⑨ |
| 2026 | Chen 외, 중국 다적응증 항암 신약의 적응증 확장 양상 (41836526) | *Drug Des Devel Ther* | 공개 규제·임상시험 자료 | 📄 | ⑫ |
| 2026 | Chudziak 외, 흉선암 유전체 지형·인구집단 차이 (41614920) | *Curr Issues Mol Biol* | AACR GENIE | 📄 | ⑩ |
| 2026 | Herbert 외, 단일 약물 반응 예측은 약물 계열 안에서만 일반화된다 (42018603) | *PLoS Comput Biol* | 공개 세포주 약물 반응 — "1차 자료 없음" | 📄 | ④ **예측 벤치마크의 한계** |
| 2026 | Jacob 외, 신경초종 유전체 지형·인구집단 차이 (43036502) | *Rare Tumors* | AACR GENIE | 📄 | ⑩ |
| 2026 | Jang 외, 점액성 난소암 분자 변화와 치료 개발 (41567617) | *Gynecol Oncol Rep* | 공개 유전체 자료 | 🧾 | ⑩ |
| 2026 | Khamis 외, AML 형질세포양 수지상세포 유사 상태와 베네토클락스 감수성 (43144385) | *J Hematol* | Beat AML·TCGA(cBioPortal) | 📄 | ② 환자 체외 약물 반응 × 전사체 |
| 2026 | Klein 외, 위암 변이 부담의 성차와 MLH1 후성 조절 (42289660) | *BMC Cancer* | TCGA-STAD | 📄 | ⑥ |
| 2026 | Li 외, 범암종 CAD — CRISPR·대사체 (42351646) | *Biomedicines* | DepMap·CCLE·HPA | 📄 | ② |
| 2026 | Lim 외, 변이 정보 유전자 쌍으로 흑색종 전이 예측 (41612439) | *Cell Commun Signal* | ClinVar·gnomAD·TCGA | 📄 | ② — 한국 소속 |
| 2026 | Liu 외, SomatiX 긴 판독 서열 체세포 변이 검출 (42928626) | *Bioinformatics* | 공개 벤치마크 자료 | 📄 | ⑨ |
| 2026 | Liu 외, 아형별 합의 유전자 시그니처 (41977348) | *Int J Mol Sci* | 공개 집단 3개(코드 공개) | 📄 | ⑧ |
| 2026 | Long 외, 기계학습 117종 조합 + 단일세포 대식세포 분극 (42062606) | *Discov Oncol* | 공개 자료 | 📄 | ⑧ |
| 2026 | Notini 외, 범암종 Trop2 다중오믹스 — 항체-약물 접합체 함의 (42297906) | *NPJ Precis Oncol* | TCGA(GDC) 등 | 📄 | ② 항체-약물 접합체 표적 |
| 2026 | Ryu 외, 폐선암·폐편평세포암 ADGRD1 아형별 예후 (42793283) | *Curr Issues Mol Biol* | TCGA-LUAD·LUSC | 📄 | ⑥ — 한국 소속 |
| 2026 | Sertesen Çamöz 외, 조기 발병 대장암 변이 지형 — 두 집단 (42821536) | *PLoS One* | TCGA PanCancer Atlas 등 | 📄 | ⑥ |
| 2026 | Sheikh 외, 대장암 DHODH 다중오믹스·구조 분석 (43036540) | *Bioinform Biol Insights* | TCGA·HPA | 📄 | ② |
| 2026 | Wang 외, DNA 복구 유전자 다중오믹스 멘델 무작위화 (42257465) | *Cancer Biomark* | GWAS·eQTL 요약 통계(공개) | 📄 | ② 멘델 무작위화 |
| 2026 | Wang 외, 유방암 다중오믹스·기계학습 진단 시그니처·약물 표적 (42074514) | *Genes (Basel)* | GEO·TCGA·PDB | 📄 | ⑧ |
| 2026 | Zhao 외, 저등급 신경교종 VEGFA 영상 예측 (42682185) | *Med Phys* | 공개 저장소 | 📄 | ⑤ 영상 |
| 2024 | Bouvette 외, 메디케어 항암·보조 약물 잠재 절감액 (38739017) | *Oncologist* | Medicare Part D 지출·처방 자료 | 📄 | ⑫ |
| 2024 | Cousin 외, 2025 메디케어 가격 협상 대상 예상 약물 (39298335) | *J Manag Care Spec Pharm* | 메디케어 Part D 지출 자료 | 🧾 | ⑫ |
| 2024 | Dong 외, PhosCancer — 암 단백 인산화 DB (39493875) | *iScience* | CPTAC·CNHPP | 📄 | ④ DB |
| 2024 | Gougis 외, 면역항암제 독성 10년 전 세계 양상 (38560659) | *EClinicalMedicine* | VigiBase(문구: VigiAccess 공개) ❓ | 📄 | ⑪ |
| 2024 | Jee 외, 음주와 암 위험 — 2표본 멘델 무작위화 (39311360) | *Epidemiologia (Basel)* | MR-Base(공개) | 📄 | ② — 한국 소속 |
| 2024 | Michaeli 외, 미국 주사 항암제 출시·출시 후 가격과 임상 이득 (37855850) | *Pharmacoeconomics* | 공개 가격·임상 자료 | 📄 | ⑫ |
| 2024 | Peng 외, KRAS G12C 폐암 아다그라십 대 소토라십 — 주요 시험 재구성 비교 (39518114) | *Cancers (Basel)* | 발표된 시험 생존 곡선 | 📄 | ⑫ |
| 2024 | Qin 외, 장액성 난소암 종양 내 미생물 — 생존·면역항암 반응 예측 (38970121) | *J Ovarian Res* | TCGA 판독(초록 기준) | 📄 | ② 미생물 판독 |
| 2024 | Rawson 외, 캐나다 항암제 의료기술평가·가격 협상 소요 기간 (38812711) | *Clinicoecon Outcomes Res* | 공개 HTA·협상 기록 | 📄 | ⑫ |
| 2024 | Savage 외, IDPpub — PubMed 문헌 채굴로 인산화 부위 확장 (37993103) | *Mol Cell Proteomics* | PubMed 초록 | 📄 | ④ 문헌 채굴 자원 |
| 2024 | Sun 외, 신체 활동과 흉선 종양 — 사이토카인 매개 멘델 무작위화 (39769247) | *Int J Mol Sci* | GWAS 요약 통계(공개) | 📄 | ② — 한국 소속 |
| 2024 | Zou 외, GnRH 작용제 이상반응 — 미국·일본 두 DB (39027335) | *Front Pharmacol* | FAERS·JADER | 📄 | ⑪ 두 DB 교차 |
| 2025 | Celsa 외, 진행 간암 1차 전신 치료 삶의 질·생존 통합 네트워크 메타분석 (40810932) | *JAMA Oncol* | 발표된 무작위 시험 | 🧾 | ⑫ 삶의 질 축 추가 |
| 2025 | Chen 외, EGFR 억제제 내성 비소세포폐암 항체-약물 접합체 대 항암화학 베이즈 네트워크 메타분석 (41415897) | *Ther Adv Med Oncol* | 발표된 시험 결과 | 📄 | ⑫ |
| 2025 | Chen 외, 폐선암 성별 단백 신호망과 치료 후보 (41024254) | *Biol Sex Differ* | CPTAC·TCGA | 📄 | ⑥ 성별 |
| 2025 | Diao 외, 2024 공개 역학 자료로 본 중국 암 현황 (39659114) | *Cancer Commun (Lond)* | GLOBOCAN 등 공개 | 📄 | ⑩ |
| 2025 | Ding 외, 신경교종 다중오믹스·기계학습 아형 (40640380) | *Sci Rep* | TCGA(UCSC Xena)·GEO | 📄 | ⑧ |
| 2025 | Elmadani 외, 유럽 암 부담 체계 분석 (40075331) | *BMC Cancer* | GLOBOCAN 2022 | 📄 | ⑩ |
| 2025 | Francés 외, 교모세포종 HLA I 분석 + AlphaFold2-Multimer 신생항원 발굴 (41301809) | *Biomedicines* | 공개 자료(GitHub) | 📄 | ② 구조 예측 결합 |
| 2025 | He 외, 일본 항암제 약가·약가 개정과 임상 가치 (41341034) | *Front Pharmacol* | PMDA 공개 심사 자료 | 📄 | ⑫ |
| 2025 | Hua 외, 전립선암 조직 교차 전사체 전반 연관 분석 (41188790) | *BMC Cancer* | GWAS·GTEx | 📄 | ② |
| 2025 | Huang 외, 유방암 감수성 유전자 — 다인종 멘델 무작위화·공동 위치 (41367007) | *Medicine (Baltimore)* | eQTL·GWAS 요약 통계(공개) | 📄 | ② 멘델 무작위화 |
| 2025 | Jiang 외, 두경부암 흡연 이력별 유전·분자 차이 (40048195) | *JAMA Otolaryngol Head Neck Surg* | TCGA | 🧾 | ⑥ 흡연 |
| 2025 | KalaiSelvi 외, 유전자 발현 기계학습 암 표지 예측 + 사물인터넷 틀 (41345436) | *Sci Rep* | GEO GSE68086 | 📄 | ⑨ — 한국 소속 |
| 2025 | Kim 외, dMMR/MSI-H 종양의 진짜 반응군 층화 (41514531) | *Cancers (Basel)* | TCGA·GEO | 📄 | ⑥ — 한국 소속 |
| 2025 | Kim 외, 다중불포화지방산과 피부암 — 2표본 멘델 무작위화 (41331717) | *Ann Dermatol* | UK Biobank 등 GWAS 요약 통계 | 📄 | ② — 한국 소속 |
| 2025 | Laurent 외, 면역항암제 면역 관련 이상반응과 병용 약물 (40521636) | *Clin Pharmacol Ther* | VigiBase(문구: VigiAccess 공개) ❓ | 📄 | ⑪ |
| 2025 | Li 외, 중피종 eQTL·멘델 무작위화 유전 표지 (40223054) | *Respir Res* | GWAS·전사체 공개 | 📄 | ② 멘델 무작위화 |
| 2025 | Liao 외, 유방암 불평등 — 2022~2050 세계 통계 (39580931) | *Breast* | GLOBOCAN(GCO) | 📄 | ⑩ |
| 2025 | Liu 외, HR+/HER2+ 유방암 수술 전 치료 네트워크 메타분석 (39753653) | *Sci Rep* | 발표된 시험 결과 | 📄 | ⑫ |
| 2025 | Luo 외, 조상별 항암 치료 효과 차이와 그 유전체·분자 배경 (39601595) | *Cancer Discov* | ClinicalTrials.gov 488,343건·TCGA | 📄 | ② 시험 등록 + 오믹스 |
| 2025 | Meng 외, 절제 조기 췌장암 종양 미생물과 생존 (40013793) | *mSystems* | TCGA(GDC) | 📄 | ② 미생물 판독 |
| 2025 | Michaeli 외, 적응증별 가치 기반 가격 대 가중 평균 가격 — 암 약물 절감 추정 (39739243) | *Pharmacoeconomics* | 공개 가격·임상 자료 | 📄 | ⑫ |
| 2025 | Oresti 외, 1차 PD-1 억제제 후 획득 내성 — 백금·CTLA-4 병용 효과 (40969680) | *EClinicalMedicine* | 발표 논문 재구성 자료 | 📄 | ⑫ |
| 2025 | Park 외, 185개국 위암 평생 예상·예방 가능 건수 (40624406) | *Nat Med* | GLOBOCAN·UN 인구 | 📄 | ① 평생 추정으로 |
| 2025 | Rahmani 외, OncoProExp — 암 단백체·인산화체 분석 웹 앱 (41017822) | *Comput Struct Biotechnol J* | CPTAC | 📄 | ⑨ 도구 |
| 2025 | Speranza 외, 올라파립 대 니라파립 안전성 (40283963) | *Pharmaceuticals (Basel)* | EudraVigilance(adrreports.eu) | 📄 | ⑪ |
| 2025 | Stefanovski 외, 표적 항암제 승인 후 새 중대 안전 경고 (40002178) | *Cancers (Basel)* | Drugs@FDA | 📄 | ⑫ 규제 문서 |
| 2025 | Sung 외, 젊은 층 대 노년층 대장암 발생 추세 — 50개국 (39674189) | *Lancet Oncol* | CI5plus(IARC) | 📄 | ⑥ 나이 |
| 2025 | Tan 외, 팔미토일화·뇌 영상 유전체와 교모세포종 위험 (40779097) | *Discov Oncol* | FinnGen R12·뇌 영상 GWAS | 📄 | ② 영상 GWAS 교차 |
| 2025 | Vo 외, 조기 폐선암 병리 사진으로 개인 생존 시간 예측 (41093883) | *Sci Rep* | NLST·TCGA-LUAD(TCIA) | 📄 | ⑤ 사진 — 한국 소속 |
| 2025 | Wei 외, 전립선암 리보솜 유전자 — 메틸화·스플라이싱·발현 인과 (40354008) | *Discov Oncol* | QTL·GWAS 요약 통계 | 📄 | ② 멘델 무작위화 |
| 2025 | Xia 외, 대장암 다중오믹스 공동 위치 신호 (40855282) | *BMC Cancer* | IEU OpenGWAS·eQTL | 📄 | ② |
| 2025 | Xiang 외, 항정신병약 표적 유전자와 폐암 위험 — 약물 표적 멘델 무작위화 (41118084) | *Discov Oncol* | DrugBank·eQTLGen·GWAS | 📄 | ② 약물 표적 |
| 2025 | Xu 외, 범암종 리실 산화효소 시그니처 — 예후·치료 반응 (40186284) | *Cell Commun Signal* | CCLE·TCGA·CGGA·GEO·GTEx | 📄 | ⑧ |
| 2025 | Yao 외, 중국 간암 부담 추세·위험 요인·예측 (39885817) | *J Glob Health* | GBD 2019·CI5·GLOBOCAN | 📄 | ⑩ |
| 2025 | Zang 외, 구강암 종양 내 미생물과 면역 회피 (41326360) | *BDJ Open* | TCGA | 📄 | ② 미생물 판독 |
| 2025 | Zhang 외, MHC-I 신생항원 제시 경로로 PD-1/PD-L1 반응률 예측 (39601759) | *Biomol Biomed* | TCGA·ICGC·발표 반응률 | 🧾 | ② 반응률과 교차 |
| 2025 | Zhang 외, 범암종 TMEM9 분석 (40053281) | *Discov Oncol* | 공개 저장소 | 📄 | ⑧ |
| 2025 | Zhang 외, 투명세포 신장암 팔미토일화 유전자 유전체·기능 특성 (41357761) | *Hum Mutat* | TCGA·ICGC | 📄 | ⑧ |
| 2025 | Zhao 외, 불응성 대장암 전신 치료 안전성·효과·비용효과 (40214895) | *Health Econ Rev* | 발표된 시험 결과 | 📄 | ⑫ 비용효과 결합 |
| 2025 | Zheng 외, 단일세포 전사체 전반 멘델 무작위화 + 발현 차이 (41216857) | *Adv Sci (Weinh)* | GWAS 요약 통계·단일세포 eQTL(공개) | 📄 | ② 멘델 무작위화 |
| 2026 | Abdelmaguid 외, 교모세포종 면역 관련 hallmark 경로 이질성 예후 시그니처 — 외부 검증 (42742779) | *Discov Oncol* | TCGA-GBM(GDC) 등 | 📄 | ⑧ |
| 2026 | Cakir 외, 자궁경부 선암 생존 연관 분자·후성 변화 (42793237) | *Curr Issues Mol Biol* | TCGA(cBioPortal) | 📄 | ⑩ |
| 2026 | Chen 외, 다락소라십 대 항암화학 비용효과·가격 임계값 (43100898) | *Front Pharmacol* | 발표된 시험 결과 | 📄 | ⑫ |
| 2026 | Gasperoni 외, 난소암 PARP 억제제 PFS — 임상 위험도별 재구성 분석 (42358828) | *Oncol Res* | 발표된 시험 생존 곡선 | 📄 | ⑥ 위험도 하위군 |
| 2026 | Gumbis 외, 암 CRISPR 녹아웃 스크린 저장소 간 재현성 평가 (43176022) | *Int J Mol Sci* | DepMap 등 여러 저장소 | 📄 | ④ 자료 재현성 |
| 2026 | Hagiwara 외, 종양 시료 체세포 변이 대립유전자 발현 농축 평가의 교란 요인 (41781335) | *Genome Res* | 공개 종양 자료(초록 기준) | 🧾 | ④ 측정 결함 |
| 2026 | He 외, 거세 저항 전립선암 단일세포 기반 유전자 쌍 시그니처 (42553741) | *Cancer Manag Res* | GEO·cBioPortal | 📄 | ⑧ |
| 2026 | Jeffers 외, 세포 치료 시험 계획서와 규제 지침의 전임상 근거 정합 (42664603) | *EBioMedicine* | 등록 시험 계획서 | 📄 | ⑫ |
| 2026 | Jung 외, NCES — 세포별 망 보강 필수성 틀 (42491358) | *Comput Struct Biotechnol J* | DepMap 등 | 📄 | ⑨ — 한국 소속 |
| 2026 | Kabirian 외, 유방암 전신 치료와 산모·신생아 합병증 불균형 분석 (42522681) | *Clin Pharmacol Ther* | VigiBase(문구: VigiAccess 공개) ❓ | 📄 | ⑪ |
| 2026 | Kim 외, 아클론 구조 통합 네트워크 딥러닝 치료 반응 예측 (41999762) | *Cell Rep Methods* | TCGA·cBioPortal 면역항암 집단·PPI | 📄 | ⑨ — 한국 소속 |
| 2026 | Kim 외, 유전체 규모 대사 모형 + 기계학습으로 삼중음성 유방암 필수성 예측 (42278581) | *Int J Mol Sci* | 공개 자료(Zenodo) | 📄 | ⑨ — 한국 소속 |
| 2026 | Kwon 외, 메디케어 Part D 항암제 거절 청구 2차 이의 결정 — LLM 분석 (42490111) | *JAMA Netw Open* | 메디케어 이의 결정문 | 🧾 | ⑫ LLM 문서 분석 |
| 2026 | Kwon 외, 절제 간암 줄기세포성 고발현 아형 면역 미세환경 (43082467) | *Curr Oncol* | GEO(한국 집단 GSE43619 등) | 📄 | ⑥ — 한국 소속 |
| 2026 | Lee 외, 원발 신경교종 SDK1 예후 — 다집단 검증 (42196180) | *Int J Mol Sci* | CGGA·TCGA(UCSC Xena) | 📄 | ⑧ — 한국 소속 |
| 2026 | Li 외, CNet-Cox — 해석 가능한 망 표지·유방암 생존 위험 (42185445) | *NPJ Digit Med* | TCGA·GEO | 📄 | ⑨ |
| 2026 | Li 외, HPV 음성 두경부암 대체 스플라이싱과 면역 지형 (41401745) | *Int Dent J* | TCGA | 📄 | ⑦ 스플라이싱 |
| 2026 | Li 외, 두경부암 종양 면역 미세환경 층화 (41888846) | *J Transl Med* | TCGA-HNSC 등 | 📄 | ⑧ |
| 2026 | Li 외, 암 세포 사멸 경로 유전자 필수성 지형 (42074609) | *Genes (Basel)* | DepMap | 📄 | ⑩ 지형 |
| 2026 | Liu 외, PKIDB 기반 분자 특징으로 키나아제 억제제 반응 예측 재현성 (42824304) | *Front Pharmacol* | PKIDB·GDSC 등 공개 | 📄 | ⑨ |
| 2026 | Liu 외, 폐선암 예후 시그니처의 재현성·외부 적용성 체계 감사 (43141303) | *Transl Lung Cancer Res* | 발표 시그니처 + 공개 집단 | 🧾 | ④ **시그니처 재현성 감사** |
| 2026 | Maiorano 외, 근침윤 방광암 수술 전후 전신 치료 네트워크 메타분석 (42485700) | *ESMO Open* | 발표된 무작위 시험·학회 초록 | 🧾 | ⑫ |
| 2026 | Meo 외, MultiOmicsXplorer — 다중오믹스 탐색·분석 웹 도구 (42034977) | *BMC Bioinformatics* | 공개 다중오믹스 | 📄 | ⑨ 도구 |
| 2026 | Oh 외, 단일세포 전사체로 흑색종 면역항암제 반응 예측(주석 없이) (41758825) | *PLoS One* | GEO·cBioPortal·ENA | 📄 | ⑨ — 한국 소속 |
| 2026 | Russolillo 외, 말단 흑색종 포괄 유전체 분석 (41650285) | *Am J Dermatopathol* | AACR GENIE 203명 | 🧾 | ⑩ 희귀 아형 |
| 2026 | Ryabykh 외, SNHG1 RNA-염색질 접촉과 초강화자 지형 (42074278) | *Int J Mol Sci* | RNA-Chrom·HiMoRNA 등 | 📄 | ② DB 교차 |
| 2026 | Saglimbeni 외, 피부 편평세포암 유전체 (41749812) | *Cancers (Basel)* | AACR GENIE | 📄 | ⑩ |
| 2026 | Saleh 외, 확산성 신경교종 혈관-세포외기질 프로그램 고위험군 (42193012) | *Cancers (Basel)* | TCGA 등 다집단 | 📄 | ⑧ |
| 2026 | Salihoglu 외, 폐선암 페롭토시스 예후 시그니처 — 다집단 기계학습 (42824896) | *Front Bioinform* | TCGA·GEO | 📄 | ⑧ 코드·시드 공개 |
| 2026 | Samuels 외, 복막 중피종 BAP1·Hippo 경로 유전체 변화 (41900904) | *Life (Basel)* | AACR GENIE | 📄 | ⑩ 희귀 암종 |
| 2026 | Saravi 외, 두경부암 신생항원 클론성과 T세포 활성의 역관계 (42237160) | *J Transl Med* | TCGA | 📄 | ⑦ 클론성 |
| 2026 | Shen 외, 대장암 일주기 리듬 유전자 — 생물정보·다중오믹스 멘델 무작위화 (41801343) | *Naunyn Schmiedebergs Arch Pharmacol* | 공개 자료(초록 기준) | 🧾 | ② 멘델 무작위화 |
| 2026 | Uemae 외, TP53 변이와 LAG3 선택적 상승 — 면역 침윤과 무관 (42824783) | *Neurooncol Adv* | TCGA/GDC·CPTAC | 📄 | ⑥ |
| 2026 | Ukpe 외, 나이지리아 인구 항암제 약물유전 변이 — 임상 실행 가능 변이 (41664142) | *BMC Med Genomics* | 1000 Genomes·Ensembl | 📄 | ⑥ **약물유전** 인구 비교 |
| 2026 | Upadhyayula 외, T세포 거대과립림프구백혈병 변이 스펙트럼 (41482347) | *Cancer Genomics Proteomics* | AACR GENIE | 🧾 | ⑩ 희귀 암종 |
| 2026 | Ye 외, 두경부암 수술 전 면역항암 요법 네트워크 메타분석 (41504501) | *Int J Surg* | 발표된 시험 결과 | 📄 | ⑫ |
| 2026 | Zhou 외, 폐암 공간 제약 섬유모세포-골수세포 프로그램과 면역 배제 (42206269) | *Hum Mutat* | GEO 단일세포 5개 | 📄 | ⑧ |
| 2026 | Zok 외, lncRNA 암호화 미세펩타이드의 면역원성 에피토프 (42635236) | *Bioinformatics* | 공개 자료(Zenodo) | 📄 | ⑦ 미세펩타이드 |
| 2026 | Çiçek 외, 두경부암 DSG2 — 기질·면역 조직 상태 (42649925) | *Cancers (Basel)* | TCGA·GEO·GTEx | 📄 | ⑧ |
| 2024 | Bosart 외, SLX4 빈발 암 변이 구조 분석 (38828439) | *MicroPubl Biol* | COSMIC(초록 기준) | 🧾 | ⑦ 단백 구조 위치 |
| 2024 | Brinkhuis 외, 유럽 의약청 승인 항암제 1995~2020 추가 이득과 매출 (38418086) | *BMJ* | 공개 HTA·매출 자료 | 📄 | ⑫ |
| 2024 | Butler 외, 신경종양 무작위 시험의 중단·미발표 분석 (39211519) | *Neurooncol Adv* | ClinicalTrials.gov(초록 기준) | 🧾 | ⑫ 시험 등록 자료 |
| 2024 | Chakraborty 외, 미국 암센터 업계 지급금 추세 2014~2021 (38825338) | *JNCI Cancer Spectr* | Open Payments | 📄 | ⑩ 추세 |
| 2024 | Cho 외, 한국 위암·대장암 발생 중 식이 요인 기여분 (38989404) | *J Gastrointest Oncol* | KNHANES 등(초록 기준) | 🧾 | ② 기여 위험 분율 — 한국 소속 |
| 2024 | Deb 외, FDA 승인 약물의 ADME 유전자 약물유전 표시와 CPIC 비교 (38535119) | *Medicines (Basel)* | FDA 표시·CPIC 지침 | 📄 | ⑫ **약물유전** 규제 문서 대조 |
| 2024 | Gendy 외, FDA 용량 최적화 시판 후 요구·약속과 그 영향 (38182940) | *Ther Innov Regul Sci* | FDA 공개 문서(초록 기준) | 🧾 | ⑫ 규제 문서 |
| 2024 | Huang 외, 미국 위장관암 발생·사망 격차·추세와 2040 예측 (39530519) | *Am J Gastroenterol* | CDC WONDER 등(초록 기준) | 🧾 | ⑩ 추세 |
| 2024 | Hyeon 외, 대장암 조직 사진 딥러닝으로 염색체 불안정성 예측 (39417190) | *Am J Cancer Res* | TCGA(초록 기준) | 🧾 | ⑤ 사진 — 한국 소속 |
| 2024 | Ilyas 외, 미국 대장암 사망률 추세 1999~2022 (38441311) | *Cancer Rep (Hoboken)* | CDC WONDER(초록 기준) | 🧾 | ⑩ 추세 |
| 2024 | Kudryashova 외, 비소세포폐암 질병 부담 — 생존 모형 기반 메타분석 (39417203) | *Comput Struct Biotechnol J* | 발표 자료 | 📄 | ⑫ **정량 약리** 모형 기반 |
| 2024 | Lee 외, 구강 건강과 위암 (40502324) | *Korean J Helicobacter Up Gastrointest Res* | KNHANES | 📄 | ⑧ 공개 조사 연관 틀 — 한국 소속 |
| 2024 | Lin 외, 범암종 순환 염증 사이토카인 QTL 통합 분석 (39138392) | *BMC Cancer* | IEU OpenGWAS | 📄 | ② 멘델 무작위화 |
| 2024 | Lu 외, 골육종 고갈 CD8 T세포 유전자 시그니처 예후·면역 (38684858) | *Sci Rep* | TARGET-OS·GEO(초록 기준) | 🧾 | ⑧ |
| 2024 | Lv 외, 전장 유전체 배가 기반 시그니처 — 예후·약물 반응 (38576569) | *Heliyon* | TCGA·METABRIC·GEO | 📄 | ⑦ 배수성 |
| 2024 | Mirza 외, 급성골수성백혈병 FLT3 변이의 구조·기능 영향 지형 (38542393) | *Int J Mol Sci* | 공개 DB | 📄 | ⑦ 단백 구조 위치 |
| 2024 | Murayama 외, 제약 지급금과 PARP 억제제 처방 연관 (38147713) | *Gynecol Oncol* | Open Payments·Medicare Part D(공개) | 📄 | ② 지급 × 처방 |
| 2024 | Pourzanjani 외, 발표 연구 요약값으로 종양 동역학 추정하는 베이즈 생성 모형 (38778515) | *CPT Pharmacometrics Syst Pharmacol* | 발표 요약 자료 | 📄 | ⑫ **정량 약리** 모형 기반 |
| 2024 | Sanou 외, IMGT/mAb-KG — 치료용 단일클론항체 지식 그래프 (38975336) | *Front Immunol* | 공개 저장소 | 📄 | ④ 자원 구축 |
| 2024 | Saririan 외, NCCN 이해상충 정책 집행 추세 (39589914) | *JNCI Cancer Spectr* | NCCN 지침 문서·Open Payments | 📄 | ② 지침 × 지급 |
| 2024 | Seo 외, 위암 환자 생활 습관 — 금주·근력 필요 (38960890) | *J Gastric Cancer* | KNHANES(초록 기준) | 🧾 | ⑥ — 한국 소속 |
| 2024 | Stan 외, 자궁내막암 동인 변이·유전체 시그니처 AI 검출 (38408048) | *PLoS One* | COSMIC·cBioPortal | 📄 | ⑨ |
| 2024 | Suppree 외, 소아 신경종양 계획서·초록·시험의 보고 지침 준수 (39279769) | *Neurooncol Pract* | 발표 계획서·논문 | 🧾 | ④ 보고 품질 |
| 2024 | Wigfield 외, 상태 전이 모형의 OS·PFS 추정 개선 (38099516) | *J Comp Eff Res* | Project Data Sphere 환자 수준 자료(가입 후 공개) | 📄 | ⑫ 경제성 모형 방법 |
| 2024 | Yao 외, 범암종 IGFBP1 발현 — 예후·유전 변화·세포 기능 (39309809) | *Heliyon* | TCGA·GTEx 등 | 📄 | ⑧ |
| 2025 | Al-Marrawi 외, PRMT5·RUVBL1 암 변이 단백 구조 분석 (39874873) | *Cancer Genet* | COSMIC | 📄 | ⑦ 단백 구조 위치 |
| 2025 | Bin Abdul Ghaffar 외, 미국 대장암 1999~2021 발생·사망 추세와 격차 (41439933) | *Diseases* | CDC WONDER | 📄 | ⑩ 추세 |
| 2025 | Boonyarit 외, SynProtX — 단백체 기반 딥러닝 항암 약물 조합 예측 (40796376) | *Gigascience* | 공개 약물 조합·단백체 자료 | 📄 | ⑨ |
| 2025 | Bouras 외, 혈장 마이크로RNA와 대장암 위험 — 유전 근거 (41039543) | *BMC Med* | 발표 GWAS·miR-eQTL 요약 통계 | 📄 | ② 멘델 무작위화 |
| 2025 | Cao 외, 미국 암 생존자 신장 결석 유병 추세 2007~2020 (41002567) | *Curr Oncol* | NHANES(NCHS) | 📄 | ⑥ 암종별 |
| 2025 | Chen 외, 암 생존자 행성 건강 식단 지수와 사망 — 염증 매개 (39987440) | *Nutr J* | NHANES(초록 기준) | 🧾 | ⑧ 공개 조사 연관 틀 |
| 2025 | Collins 외, FDA 승인 경구 표적 항암제의 이상반응·용량 강도 지형 (39754626) | *Cancer Chemother Pharmacol* | FDA 표시·심사 문서(초록 기준) | 🧾 | ⑫ 규제 문서 |
| 2025 | Dort 외, 암 환자 폐색전증 사망 추세 1999~2022 (40671000) | *Respir Res* | CDC WONDER | 📄 | ⑩ 추세 |
| 2025 | Eledkawy 외, 액체 생검 + 기계학습 다단계 암 분류 (40217526) | *BioData Min* | 공개 자료(원 출판사) | 📄 | ⑨ |
| 2025 | Ferber 외, 종양 임상 의사결정 자율 AI 에이전트 개발·검증 (40481323) | *Nat Cancer* | 공개 영상·병리 자료 | 📄 | ⑨ LLM 에이전트 |
| 2025 | Hall 외, Portable-CELLxGENE — 설치 없이 쓰는 단일세포 탐색기 (40070474) | *GigaByte* | CELLxGENE 공개 자료 | 📄 | ⑨ 도구 |
| 2025 | Hao 외, 암 의사결정 LLM 통합 체계적 문헌고찰·메타분석 (40676129) | *NPJ Digit Med* | 발표 논문 | 📄 | ⑫ |
| 2025 | Hofmarcher 외, 유럽 국가 간 신규 항암제 접근 불평등과 원인 (40967068) | *ESMO Open* | 발표 근거 검토(초록 기준) | 🧾 | ⑫ |
| 2025 | Hou 외, 암 생존자 LDL 콜레스테롤과 사망 — L자 관계 (41030478) | *Front Cardiovasc Med* | NHANES | 📄 | ⑧ 공개 조사 연관 틀 |
| 2025 | Islami 외, 흡연 감소로 피한 미국 폐암 사망 1970~2022 (40131130) | *CA Cancer J Clin* | NCHS 사망 자료(초록 기준) | 🧾 | ① 피한 사망으로 환산 |
| 2025 | Jiang 외, 미국 다발골수종 연관 사망률 추세 1999~2023 (41458597) | *Front Oncol* | CDC WONDER(초록 기준) | 🧾 | ⑩ 추세 |
| 2025 | Jin 외, 다출처 정보 융합으로 약물 조합 상승 효과 예측 (40611149) | *BMC Biol* | 공개 약물 조합 자료 | 📄 | ⑨ — 한국 소속 |
| 2025 | Johnson 외, 저심도 전장 유전체 서열의 종양 배수성 판정·대립유전자 복제수 시각화 (40394578) | *Genome Biol* | TCGA | 📄 | ⑨ 도구 |
| 2025 | Kim 외, 관절 통증과 암 — 한국 성인 국가 단면 조사 (40094940) | *J Clin Med* | KNHANES | 📄 | ⑧ 공개 조사 연관 틀 — 한국 소속 |
| 2025 | Kim 외, 위암과 영양 위험 요인 (40432962) | *Front Nutr* | KNHANES(초록 기준) | 🧾 | ⑧ 공개 조사 연관 틀 — 한국 소속 |
| 2025 | Kitagaki 외, 항암제 개발 용량 최적화 — 시판 후 요구의 위험 요인 (40394996) | *Clin Pharmacol Ther* | FDA 공개 문서(초록 기준) | 🧾 | ⑫ 규제 문서 |
| 2025 | Le 외, 신경계 종양 임상 주석 전사체 아틀라스 (40423244) | *Neuro Oncol* | 공개 마이크로어레이 원자료 모음 | 📄 | ④ 자원 구축 |
| 2025 | Li 외, CASynergy — 인과 주의 모형 항암 약물 상승 예측 (41091734) | *PLoS Comput Biol* | 공개 약물 조합 자료 | 📄 | ⑨ |
| 2025 | Li 외, CatBoost 항암 약물 상승 예측 (40567661) | *PeerJ Comput Sci* | 공개 자료(GitHub·Zenodo) | 📄 | ⑨ |
| 2025 | Li 외, 암 생존자 복합 영양 지표의 예측력 (40851902) | *Front Nutr* | NHANES | 📄 | ⑧ 공개 조사 연관 틀 |
| 2025 | Liang 외, 틱톡·빌리빌리 전립선암 영상의 품질·신뢰성 (40918078) | *Digit Health* | 공개 영상 | 🧾 | ⑩ 영상 콘텐츠 품질 |
| 2025 | Ma 외, 암 생존자 마그네슘 고갈 점수와 사망 (41245407) | *Front Nutr* | NHANES(초록 기준) | 🧾 | ⑧ 공개 조사 연관 틀 |
| 2025 | Mahmudah 외, 한국 암 환자 건강 행태 추세 (40596925) | *BMC Cancer* | KNHANES(국민건강영양조사) | 📄 | ⑩ 추세 — 한국 소속 |
| 2025 | Moschella 외, 이탈리아 의약청(AIFA) 약물 표시의 약물유전 정보 — 실행 가능성·타 기관 비교 (39910906) | *Clin Transl Sci* | AIFA 표시·PharmGKB(초록 기준) | 🧾 | ⑫ **약물유전** 규제 문서 대조 |
| 2025 | Qi 외, 난소암 eQTL·pQTL 멘델 무작위화 + 단일세포 치료 표적 (40593373) | *Discov Oncol* | GWAS·QTL 요약 통계·공개 단일세포 | 📄 | ② 멘델 무작위화 |
| 2025 | Qi 외, 유튜브·빌리빌리·틱톡 자궁경부암 영상 품질 (41174620) | *BMC Public Health* | 공개 영상 | 📄 | ⑩ 영상 콘텐츠 품질 |
| 2025 | Qiu 외, 범암종 FUNDC2 발현과 면역 역할 (40294153) | *PLoS One* | TIMER2.0·GEPIA·STRING | 📄 | ⑧ |
| 2025 | Qiu 외, 종양학 LLM 성능의 시간적 변화 (41188901) | *J Transl Med* | 발표 논문의 LLM 정확도 수집(초록 기준) | 🧾 | ⑫ LLM 정확도 재합성 |
| 2025 | Shao 외, 혈장 단백질 멘델 무작위화로 폐암 표적 발굴 (41118010) | *Discov Oncol* | IEU OpenGWAS·pQTL | 📄 | ② 멘델 무작위화 |
| 2025 | Stosic 외, GENOMICON-Seq — 저빈도 변이 검출 앰플리콘·엑솜 서열 모의 (40594441) | *Sci Rep* | 모의 자료 | 📄 | ⑨ 도구 |
| 2025 | Tang 외, 혈장 단백질과 면역항암 독성 — 단백체 전반 멘델 무작위화 (40722787) | *Biomedicines* | GWAS·pQTL 요약 통계 | 📄 | ② 멘델 무작위화 |
| 2025 | Tasnina 외, SynVerse — 약물 상승 예측 딥러닝 모형 구성·평가 틀 (41470047) | *Brief Bioinform* | 공개 자료(Zenodo) | 📄 | ④ 벤치마크 |
| 2025 | Taylor Gonzalez 외, 포도막 흑색종 AlphaMissense 예측과 ClinVar 주석 (40114711) | *Ophthalmol Sci* | AlphaMissense·ClinVar(초록 기준) | 🧾 | ② 예측 × 주석 대조 |
| 2025 | Trac 외, DIPx — 경로 활성 모형 개인별 약물 상승 예측 (40459126) | *Elife* | 공개 약물 조합 자료 | 📄 | ⑨ |
| 2025 | Tsai 외, 장내 미생물 기계학습 대장암·선종 선별 — 5개 공개 집단 (41063289) | *Gut Pathog* | 공개 16S rRNA 자료 5종 | 📄 | ⑨ |
| 2025 | Wang 외, 암 생존자 오래 앉기·식단과 사망 위험 (41137078) | *Nutr J* | NHIS(NCHS 국민건강면접조사) | 📄 | ⑧ 공개 조사 연관 틀 |
| 2025 | Wen 외, CALLY 지수와 암 위험·생존 (41219785) | *World J Surg Oncol* | NHANES 2001~2018 | 📄 | ⑧ 공개 조사 연관 틀 |
| 2025 | Woods 외, 폐암 환자 인플루엔자·폐렴 관련 사망 추세 (40890819) | *Respir Res* | CDC WONDER(초록 기준) | 🧾 | ⑩ 추세 |
| 2025 | Wu 외, 미국 성인 췌장암 사망 추세 1999~2023 (41152706) | *BMC Gastroenterol* | CDC WONDER(초록 기준) | 🧾 | ⑩ 추세 |
| 2025 | Yuan 외, 주요 의학·종양 학술지 추세 분석의 보고 품질 2008~2018 (41586379) | *Explor Res Hypothesis Med* | 발표 논문 | 🧾 | ④ 보고 품질 |
| 2025 | Zhang 외, 암 생존자 우울 위험 예측 모형 (41327641) | *Medicine (Baltimore)* | NHANES 2005~ | 🧾 | ⑨ |
| 2025 | Zhu 외, 틱톡·콰이·빌리빌리 식도암 영상 정보 품질 (40604838) | *BMC Public Health* | 공개 영상 | 📄 | ⑩ 영상 콘텐츠 품질 |
| 2026 | Arul 외, 생존 예측 모수·준모수·기계학습 모형 비교 (42178520) | *BMC Med Res Methodol* | Project Data Sphere(NCCTG 시험, 가입 후 공개) | 📄 | ⑨ |
| 2026 | Chen 외, 무세포 DNA 전장 유전체 서열의 깊이·오류율 절충 대규모 모의 (42635240) | *Bioinformatics* | 모의 자료(초록 기준) | 🧾 | ① 설계 질문으로 |
| 2026 | Jun 외, 맥락 보강 LLM의 정밀 종양 약물 추천 정확도 (41544626) | *Cancer Cell* | 공개 지식 자원·공개 사례 | 📄 | ⑨ LLM |
| 2026 | Kazi 외, ExposoGraph — 발암물질 활성화·해독 경로 시각화 플랫폼 (42138795) | *Med Oncol* | 공개 지식 자원 | 📄 | ⑨ 도구 |
| 2026 | Keetley 외, 종양 전문의가 경쟁사 여러 곳에서 받는 지급금 빈도 (41514166) | *Oncologist* | Open Payments | 📄 | ⑩ |
| 2026 | Lim 외, 오시머티닙 집단 약동학 가상 환자로 최적 용량 탐색 (42942861) | *Pharmaceutics* | 발표 약동학 모형·모의 자료 | 📄 | ⑨ **정량 약리** — 한국 소속 |
| 2026 | Margolis 외, 유방암 약물 승인 근거 시험의 환자 보고 결과 활용 (42573832) | *Breast Cancer Res Treat* | 발표 시험 결과 | 📄 | ⑫ |
| 2026 | Mehta 외, iPepGen — 면역펩타이드유전체 분석 파이프라인 (41742304) | *Genome Biol* | 공개 질량분석 자료 | 📄 | ⑨ 도구 |
| 2026 | Mooghali 외, 확증 시험에 실패한 신속 승인 항암제의 업계 홍보 (40855611) | *J Natl Cancer Inst* | FDA 신속 승인 목록·Open Payments(초록 기준) | 🧾 | ② 승인 이력 × 지급 |
| 2026 | Oh 외, 치매·암·뇌졸중·허혈성 심질환 환자 가족 돌봄자의 자살 생각 (42108477) | *Ann Gen Psychiatry* | KNHANES | 📄 | ⑥ 질환 비교 — 한국 소속 |
| 2026 | Pandey 외, 암종별 동인·승객 변이 심층 신경망 분류 (41841102) | *Bioinform Adv* | 공개 변이 자료(GitHub) | 📄 | ⑨ |
| 2026 | Provatas 외, neomerDB — 암 neomer 표지 DB (41676903) | *Database (Oxford)* | 공개 자료(Zenodo) | 📄 | ④ 자원 구축 |
| 2026 | Su 외, 미국 의사 연구책임자 업계 연구비 분포 (42789511) | *PLoS One* | Open Payments 등 공개 | 📄 | ⑩ |
| 2026 | Sun 孙元辉 외, cfMethDB — 무세포 DNA 메틸화 자료 자원 (41091842) | *Genomics Proteomics Bioinformatics* | 공개 cfDNA 메틸화 자료 | 📄 | ④ 자원 구축 |
| 2026 | Tsuno 외, 일본 승인 항암제 시판 후 요구 사항 2001~2024 (42522100) | *CPT Pharmacometrics Syst Pharmacol* | PMDA 공개 문서(초록 기준) | 🧾 | ⑫ 규제 문서 |
| 2026 | Valentine 외, RAD51과 그 파랄로그의 암 변이 (42133623) | *PLoS One* | COSMIC | 📄 | ⑦ 단백 구조 위치 |
| 2026 | van Onselen 외, 고령 암 생존자 알로스타틱 부하·다중이환과 생존 (41925554) | *Cancer Epidemiol Biomarkers Prev* | NHANES | 📄 | ⑥ |
| 2026 | Whittle 외, 급성골수성백혈병 단일세포 아틀라스 — t(8;21) 나이 관련 조절망 (41671045) | *Elife* | 공개 단일세포 자료 통합 | 📄 | ② 집단 통합 |
| 2026 | Yang 외, 통합 암 치료 학술지 무작위 시험 보고 품질 — CONSORT 대비 (42333464) | *Integr Cancer Ther* | 발표 논문 | 📄 | ④ 보고 품질 |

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
| 2024 | Klümper 외, NECTIN4 증폭과 치료 반응 (38657187) | *J Clin Oncol* | 자체 환자 + TCGA | 📄 |
| 2025 | Nguyen 외, 범암종 복제수 크기 기준 (40603285) | *Nat Commun* | 자체 수막종 자료(GEO 기탁) + TCGA | 📄 |
| 2024 | Moffat 외, 담도암 KRAS 대립유전자 변이 (38709532) | *JAMA Netw Open* | GENIE·cBioPortal + 기관 2곳 + Foundation Medicine | 🧾 |
| 2025 | Maddalena 외, POLE 교정 기능 상실과 치료 반응 (41253491) | *J Immunother Cancer* | cBioPortal 69,223명 + MD Anderson 자체 41명 | 🧾 |
| 2024 | Bergstrom 외, 조직 사진 딥러닝으로 HRD·백금 반응 예측 (39083703) | *J Clin Oncol* | 공개 + 자체 여부 ❓(자료 공유 문구 별첨) | 🧾 |
| 2025 | Hoang 외, Path2Omics 조직 사진→전사체·메틸화 예측 (41166699) | *Cancer Res* | NCI-LGG 집단(비공개) 외 공개 — 한국 소속 | 📄 |
| 2025 | Xia 외, 고령 발병 위암 LODDS 예후 (41122653) | *Front Oncol* | 외부 검증 집단 + SEER·TCGA | 📄 |
| 2024 | Yi 외, 단일 시료 유전자 발현 상태 추정으로 종양 연관 항원 예측 (39561714) | *Cell Rep Methods* | 자체 MAGEC2 면역조직화학 검증 | 📄 |
| 2025 | Hsu 외, COL22A1과 공격적 신경교종 (41117892) | *Discov Oncol* | 자체 수술 검체 75건 정량 면역조직화학 | 📄 |
| 2025 | Wang 외, 위암 면역 침윤 예후 모형 (39810215) | *BMC Med Genomics* | 중산대 암센터 진행 위암 10명 | 📄 |
| 2025 | Zhang 외, 저등급 신경교종 ACSL1·ACSL5 예후·면역 (39924494) | *BMC Cancer* | 자체 서열(GSA HRA007583) + TCGA | 📄 |

## 3. 기관이 자기 자료로 낸 연구 — 그 자료가 지금은 공개돼 우리가 쓸 수 있다

| 연도 | 논문 (PMID) | 학술지 | 지금 받을 수 있는 것 | 근거 |
|---|---|---|---|---|
| 2018 | Thorsson 외, 암의 면역 지형 (29628290) | *Immunity* | TCGA 컨소시엄 논문 — GDC·PanCanAtlas 공개 | 📄 |
| 2019 | Samstein 외, 변이 부담과 면역항암제 생존 (30643254) | *Nat Genet* | MSK 면역항암제 집단, 공개 | 📄 |
| 2022 | Chowell 외, 면역항암제 반응 예측 (34725502) | *Nat Biotechnol* | 보충표 3 + ioexplorer.org | 📄 |
| 2022 | Nguyen 외, MSK-MET 전이 양상 25,000명 (35120664) | *Cell* | 가공 자료 Zenodo 공개, 원시 서열은 승인 | 📄 |
| 2024 | Jee 외, MSK-CHORD (39506116) | *Nature* | CC BY-NC-ND 4.0, 24,950명 | 📄 |
| 2024 | Dermawan 외, 연조직·자궁 육종 유전체 위험 모형 (38488807) | *Clin Cancer Res* | MSK-IMPACT 자료 cBioPortal 공개 | 📄 |
| 2024 | Hickman 외, 뇌척수액 ctDNA 실제 진료 경험 (39289779) | *Acta Neuropathol Commun* | MSK, 변이 자료 공개 | 📄 |
| 2025 | Geng 외, Open Pediatric Cancer(OpenPedCan) 프로젝트 (40891528) | *Gigascience* | 정리된 소아암 자료 공개, 원시 자료는 dbGaP | 📄 |
| 2024 | Li 외, 희귀 신장 종양 단백유전체 (38703764) | *Cell Rep Med* | CPTAC — PDC 공개 | 📄 |
| 2024 | Liu 외, 고등급 신경교종 다층 신호·종양 진화 (38981438) | *Cancer Cell* | CPTAC 단백유전체 — PDC 공개 | 📄 |
| 2024 | Petralia 외, 범암종 단백유전체 종양 면역 (38359819) | *Cell* | CPTAC 범암종 — PDC 공개 | 📄 |
| 2024 | Suehnholz 외, 임상 실행 가능성 지형의 확장 정량(OncoKB) (37849038) | *Cancer Discov* | OncoKB 자료 GitHub 공개 | 📄 |
| 2024 | Marx 외, 조기 발병 대장암 발현 차이·스플라이싱 (38680862) | *Front Oncol* | GEO 기탁(GSE251845·GSE196006) | 📄 |
| 2024 | Poddubskaya 외, 비소세포폐암 면역항암 반응 표지 — RNA·전장 엑솜 (39723204) | *Front Immunol* | 자체 서열을 GEO에 공개(GSE274975) | 📄 |
| 2025 | Abdulla 외, CZ CELLxGENE Discover — 단일세포 자료 통합 플랫폼 (39607691) | *Nucleic Acids Res* | CELLxGENE Census 공개 | 📄 |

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
| 2024 | Hoang 외, 조직 사진 → 추정 발현 → 치료 반응 (38961276) | *Nat Cancer* | TCGA + EGA 임상시험 자료 | 신청 | 📄 | 사진에서 발현을 추정해 반응 예측에 씀 |
| 2025 | Liu 외, 자기지도학습 조직 형태 패턴 (40057490) | *Nat Commun* | TCGA + AVANT 임상시험(Genentech·Roche) | 기업 승인 | 📄 | — |
| 2025 | Cha 외, 유방암 조직 면역 특징의 유전체 상관 (39956271) | *Mod Pathol* | TCGA 원시 서열(dbGaP) | 신청 | 📄 | 한국 연구진 |
| 2026 | Park 외, CYP2C19 유전형과 시탈로프람 치료 결과 (41979220) | *Clin Pharmacol Ther* | UK Biobank 11,079명 | 신청 | 🧾 | **약물유전**, 종양 밖, 한국 소속 |
| 2024 | Innes 외, 간 수치 상승의 유전적 해석 (39425533) | *Liver Int* | UK Biobank | 신청 | 📄 | 종양 밖 |
| 2021 | Dohlman 외, TCMA 암 미생물 지도 (33382980) | *Cell Host Microbe* | TCGA 원시 서열(dbGaP) | 신청 | 📄 | ④ 자원 공개 |
| 2022 | Brown 외, 임상유전체 연구의 지연 진입 선택 편향 (34734967) | *JAMA Oncol* | GENIE BPC | 신청 | 📄 | ④ **자료 결함** — 왼쪽 절단 편향 보정 |
| 2023 | Lavery 외, genieBPC — BPC 자료 처리 파이프라인 (36519837) | *Bioinformatics* | GENIE BPC | 신청·약관 | 📄 | ④ 자료 정리 도구 |
| 2024 | Halabi 외, 전립선암 영상·임상 PFS의 대리 지표 타당성 (38181323) | *J Clin Oncol* | STOPCAP 저장소 기업 임상시험 | 신청 | 📄 | ① 대리 지표 검증 |
| 2024 | Saha 외, 폐선암 성별 유전자 조절망 (39107837) | *Biol Sex Differ* | dbGaP 등 | 신청 | 📄 | ⑥ |
| 2024 | Sanz-Garcia 외, 대장암 복막 전이 유전체·결과 (38329392) | *Cancer Res Commun* | GENIE BPC(Synapse) | 신청·약관 | 📄 | ⑥ |
| 2024 | Zhang 외, 전립선암 다유전자 점수의 생물학·격차 (39444678) | *Cancer Inform* | GWAS·GTEx·TCGA(dbGaP) | 신청 | 📄 | ⑥ |
| 2025 | Chia 외, 리보시클립 짝짓기 보정 간접 비교 (40878695) | *J Comp Eff Res* | NATALEE 임상시험 자료(기업 공유) | 기업 승인 | 📄 | ⑫ |
| 2025 | Lavery 외, 비소세포폐암 치료 효과 이질성 통계법 비교 (40637678) | *J Natl Cancer Inst* | GENIE BPC + 기관 자료 | 신청 | 🧾 | ① 방법 비교 |
| 2025 | Mjelle 외, 전이암 바이러스 지형 (40028540) | *Heliyon* | Hartwig | 신청 | 📄 | — |
| 2025 | Sherry 외, 3상 시험 베이즈 중간 분석 효율 (40789942) | *Br J Cancer* | 개인 수준 자료 184,752명 | 신청 | 🧾 | ① 설계 재분석 |
| 2026 | Daniele 외, 객관적 반응률 평가 변동 요인 (41619193) | *Br J Clin Pharmacol* | Vivli 임상시험 자료 | 신청 | 📄 | ④ 측정 변동 |
| 2024 | Caliskan 외, AML 골수·말초혈 시료 비교 (39157629) | *EJHaem* | Beat AML(dbGaP) | 신청 | 📄 | ⑥ |
| 2024 | Gim 외, TCGA 암 + KoGES 정상 메틸화 군집과 생존·만성질환 (38929750) | *Life (Basel)* | KoGES(국내 신청) | 신청 | 📄 | ⑥ — 한국 소속 |
| 2025 | Buttigieg 외, 침윤 클론성 조혈과 종양 미세환경 (40037357) | *Cell Rep Med* | CPTAC·TCGA(생식계열 판독, 신청) | 신청 | 📄 | ② |
| 2025 | Shao 외, 상동 재조합 복구 변이 유병률과 결과 (40002171) | *Cancers (Basel)* | GENIE BPC(기업 지원) | 신청 | 🧾 | ⑩ |
| 2026 | Hamze 외, 비소세포폐암 조기 치료 중단 요인 (42774563) | *ESMO Real World Data Digit Oncol* | GENIE BPC | 신청 | 🧾 | ⑥ |
| 2026 | Stabellini 외, HER2 양성 유방암 PIK3CA 변이와 결과 (42323696) | *Breast Cancer Res* | GENIE BPC | 신청 | 🧾 | ⑥ |
| 2024 | Du 외, CYP2A6 활성·흡연량 상호작용과 폐암 감수성 (38117513) | *Cancer Res* | ILCCO(dbGaP) | 신청 | 📄 | ⑥ **약물유전** — 한국 소속 |
| 2025 | ElBeblawy 외, 고형암 이중특이 항체 개발 지형 (41388342) | *Cancer Med* | LARVOL CLIN(상용) | 유료 | 📄 | ⑩ |
| 2025 | Lee 외, 텔로미어 길이와 암 위험 — 2표본 멘델 무작위화 (40079752) | *Cancer Epidemiol Biomarkers Prev* | KCPS-II 바이오뱅크·BBJ | 신청 | 📄 | ② — 한국 소속 |
| 2025 | Nain 외, 고령 전립선암 당뇨·메트포르민과 심혈관 결과 (40940951) | *Cancers (Basel)* | SEER-Medicare | 신청 | 📄 | ⑥ |
| 2026 | Chen 외, 부인암 입양 T·NK세포 치료 시험 지형 (42865715) | *Front Immunol* | TrialTrove(상용)·ClinicalTrials.gov·WHO ICTRP | 유료 | 📄 | ⑩ |
| 2026 | Ikushima 외, ERBB2 변이 암 — 미국·일본 범암종 지형 (42056442) | *NPJ Precis Oncol* | C-CAT(라이선스)·GENIE | 라이선스 | 📄 | ⑥ 국가 비교 |
| 2026 | Rodrigues 외, 다발골수종 임상시험 지형 2014~2024 (42098480) | *Ther Innov Regul Sci* | ClinicalTrials.gov + Cortellis(상용) | 유료 | 📄 | ⑩ |
| 2024 | Craver 외, 대기질과 암 위험 (38145439) | *Cancer Causes Control* | All of Us(등록 연구자) | 등록·약관 | 📄 | ② |
| 2024 | Hong 외, 면역항암제 치료 환자 병용 약물과 결과 (38600328) | *J Cancer Res Clin Oncol* | 건강보험 청구 자료(신청) | 신청 | 📄 | ⑥ 병용 약물 — 한국 소속 |
| 2024 | Lee 외, 항암제·표적 치료별 치매 발생 — 인구 기반 집단 (39080315) | *Sci Rep* | 건강보험 청구 자료(신청) | 신청 | 📄 | ⑥ 약물별 — 한국 소속 |
| 2024 | Venner 외, All of Us 병원성 변이 빈도 — 조상별 격차 (38374434) | *Commun Biol* | All of Us 서열(등록 연구자) | 등록·약관 | 📄 | ⑥ 조상 |
| 2025 | Park 외, 소세포폐암 면역항암 치료 중 항구토 스테로이드와 생존 (40596145) | *Sci Rep* | 건강보험 청구 자료(신청) | 신청 | 📄 | ⑥ — 한국 소속 |
| 2025 | Schneider 외, 비소세포폐암 1차 치료 최적화 — 결합 모형·대규모 시험 자료 (40729673) | *CPT Pharmacometrics Syst Pharmacol* | Vivli 시험 자료 | 신청 | 📄 | ⑫ **정량 약리** 결합 모형 |
| 2025 | Yoshida 외, HR+/HER2- 유방암 질병 모형 외부 평가 — 임상 자료 공유 플랫폼 (40671643) | *CPT Pharmacometrics Syst Pharmacol* | 로슈 시험 자료(신청) | 기업 승인 | 📄 | ⑫ **정량 약리** 질병 모형 |
| 2026 | Everall 외, 16개 암종 염색체 변화·변이 시그니처 목록 (41688639) | *Nat Genet* | Genomics England(신청) | 신청 | 📄 | ⑦ |
| 2026 | Pillai 외, All of Us 전립선암 사회인구 추세 (42391057) | *JNCI Cancer Spectr* | All of Us(등록 연구자) | 등록·약관 | 🧾 | ⑥ |
| 2026 | Seo 외, 스타틴 사용과 부위별 암 위험 (42812693) | *J Lipid Atheroscler* | 건강보험 자료(신청) | 신청 | 📄 | ⑥ — 한국 소속 |

## 5. 관찰

근거는 두 갈래다. **빈도**는 §6 체계 표본(손 층 106편 · OpenAlex 층 120편 · 층 없는 단순 무작위 210편)만 근거다. **모양**은 §1~§4 사례 485건(검색식으로 골랐고 무작위 아님)에서 읽은 것이라 추론이다.

1. **"공개 자료만 + 새 실험 없음"(S1)은 대략 다섯 편에 한 편이다** — 세 추정이 있다. 손 층(층당 40, 상위 전수 26) 가중 **13%(±10%p)**, OpenAlex 2년 평균 피인용 층(층당 40) 가중 **42%(±11%p)**, 단순 무작위 210편의 낱말 비율로 보정한 **20%(부트스트랩 95% 15–26)**. 판정 기준 탓은 아니다 — 두 판정자 일치가 3차 107편 86%(κ 0.81), 추가 60편 83%(κ 0.77)이고, S1 판정이 갈린 건은 둘째 판정을 따랐다. 갈린 원인은 표본 구성이다 — 실험·자체 환자 낱말 비율이 손 층 81%, OpenAlex 층 60%, 단순 표본 68%로 다르고, 낱말이 없으면 S1이 61%, 있으면 3%다(라벨 225편). 20%는 이 조건부 비율이 층과 무관하다고 가정한 모형 추정이다(추론). 단순 표본 210편을 직접 판정하면 확정된다.
2. **"공개 자료 분석 + 형식적 세포 실험"(S1E)이 S1보다 흔하다** — 손 층 가중 51%, OpenAlex 층 30%(±10%p), 보정 추정 29%. 중·하위층에 몰리고 상위층에선 드물다(손 층 상위 12%, OpenAlex 상위 10% 12%).
3. **상위층은 자체 자료가 중심이다** — 손 층 상위 26편 중 자체 위주 12, OpenAlex 상위 10% 40편 중 25. 모집단은 중복을 빼면 9,565편이다(4단계 집계, 분기 합 12,174는 이중 계산; 단순 표본 때 다시 받으니 9,575편 — 그사이 PubMed 색인이 늘었다고 추정).
4. **결정적인 수의 유형**: 체계 표본 S1은 상위층 ①질문 재구성·②출처 교차, 아래층 ⑧ 틀 반복으로 갈린다(손 층 17편, OpenAlex 층 20편 — 아래 두 층 ⑧ 11/14). 사례 §1 누적(유형 기록된 355건) ⑧ 77, ⑨ 53, ② 49, ⑫ 41, ⑩ 38, ⑥ 33, ④ 18, ⑦·⑪ 각 15, ⑤ 11, ① 5. 5차 91건은 ②·⑫, 6차 91건은 ⑨ 19·⑫ 15·⑩ 14가 많은데, 둘 다 그 차례 검색식이 겨냥한 결과라 빈도 근거가 아니다. 6차 학술지는 *PLoS One* 4, *Front Nutr* 3 다음 2편씩 흩어졌다(*Nutr J*·*BMC Cancer*·*Respir Res*·*Heliyon*·*Sci Rep*·*Elife*).
5. **유형 목록**(§6 판정에 씀): ① 질문 모양 바꾸기(TIDE, Davoli) ② 출처 교차(ISLE, ENLIGHT, PERCEPTION, CellHit, 멘델 무작위화) ③ 자기 도구로 새 축(PRECOG) ④ 자료 정리·결함 자체(TCGA-CDR, 약물유전자 명명 모순, GENIE BPC 선택 편향, 암 미생물 신호 재검증) ⑤ 사진·영상 같은 다른 매체 ⑥ 하위군 비교(인종·성별·나이·동반 변이·전이 부위) ⑦ 해상도 바꾸기(변이형·도메인·구조 변이·전사체 동형 단위) ⑧ 기존 틀 반복(시그니처·단일 유전자 예후) ⑨ 방법 도구(새 모형으로 성능 비교) ⑩ 희귀 암종·등록 자료 지형(GENIE·CI5 기술 통계) ⑪ 약물감시 불균형 분석(FAERS·JADER·EudraVigilance) ⑫ 발표 결과·규제 문서 재합성(간접 비교·생존 곡선 재구성, FDA·ClinicalTrials.gov·약가). 병리 사진 딥러닝은 GPU가 필요하고, TCIA 영상 radiomics와 나머지는 CPU로 된다(추론: 통계·회귀·고전 기계학습 중심이라는 사실에서, 개별 확인 안 함).
6. **중위·하위 학술지 S1의 흔한 모양**(사례에서): (a) GENIE·cBioPortal로 **하위군 차이**(⑥)나 **희귀 암종 지형**(⑩) — 같은 저자군이 암종만 바꿔 여러 편, 5차에도 GENIE 지형 4편(복막 중피종·피부 편평세포암·말단 흑색종·T-LGL 백혈병); (b) **약물감시**(⑪) — FAERS 외에 JADER·EudraVigilance·VigiBase; (c) GWAS 요약 통계 **멘델 무작위화**(②), 5차 9건(공동 위치·TWAS 포함 12건); (d) **TCIA 영상 + TCGA 발현**(⑤); (e) **발표 결과·문서 재합성**(⑫) — 5차에 네트워크 메타분석 5건, 생존 곡선·발표 자료 재구성 3건, 약가·의료기술평가·비용효과 9건. (e)는 종양 유전체 없이 남이 낸 결과·문서만으로 *JAMA Oncol*(간암 1차 치료 삶의 질 네트워크 메타분석)·*Cancer Discov*(ClinicalTrials.gov 48만 건 + TCGA)·*JAMA Netw Open*(메디케어 이의 결정문 LLM 분석)에도 실렸다. 등록 자료 기술 통계도 *Lancet Oncol*(CI5plus)·*Nat Med*(GLOBOCAN)에 실렸는데, 저자 소속이 자료를 만든 기관인지는 확인하지 않았다. 6차에서 종양 유전체 밖의 공개 자료 다섯 줄기가 더 보였다 — (f) **NHANES·NHIS·KNHANES 공개 조사**로 암 생존자의 영양·지표·생활 습관과 사망 연관(⑧, 16건, *Front Nutr*·*Nutr J*·*Cancer Epidemiol Biomarkers Prev* 등), (g) **CDC WONDER 사망 추세**(⑩, 8건), (h) **Open Payments 지급금**을 처방·지침·승인 이력과 교차(②·⑩, 6건, *Gynecol Oncol*·*JNCI*·*JNCI Cancer Spectr*·*Oncologist*), (i) **공개 영상 품질 평가**(⑩, 3건), (j) **LLM 평가·에이전트**(⑨, *Nat Cancer*·*Cancer Cell*). (j)의 두 편과 *BMJ*(유럽 의약청 승인 항암제의 추가 이득과 매출)가 6차의 상위 학술지 S1이다.
7. **§3 → §1 흐름**: MSK-CHORD(*Nature* 2024-11)·MSK-MET(*Cell* 2022)·GENIE BPC 공개판·Beat AML이 나온 뒤 외부 연구자의 중위·하위 학술지 논문이 따라온다(MSK-CHORD: PubMed 10편 중 외부 8편 · MSK-MET 2025~26년 3편 · BPC 3편 + 4차 3편(§4, 신청) · Beat AML 등 공개 AML 자료 4차 3편 — §1). §3에는 CPTAC 단백유전체 3편(4차)과 자체 서열을 GEO에 올린 2편(5차)이 있다. 5차 CPTAC 쪽은 바로 외부 도구·DB 3편(PhosCancer·OncoProExp·MultiOmicsXplorer)으로 이어졌다. 6차 §3의 CZ CELLxGENE Discover(*Nucleic Acids Res*)도 같은 자리다 — 같은 차례에 그 자료로 만든 AML 단일세포 아틀라스(*Elife*)와 설치형 탐색기(*GigaByte*)가 있다.
8. **한국 연구자**: Q5(155건) 상위 10건 중 S1 6건, 3차 한국 소속 S1 7건, 4차 6건, 5차 14건(§1 12, §4 2), 6차 14건(§1 10: KNHANES 7건·약물 조합 예측·조직 사진 염색체 불안정성·오시머티닙 집단 약동학 가상 환자; §4 4: 건강보험 청구 자료 — 항암제별 치매, 면역항암제 병용 약물, 항구토 스테로이드, 스타틴). 5·6차는 한국 전용 검색식(Q74·Q75·Q95·Q96) 덕이 크다. KNHANES는 가입 후 받는 공개 자료라 사용자도 같은 출발선이고, 건강보험 청구 자료는 신청 자료다.
9. **약물유전 × 공개 자료는 여전히 얇다** — Q7·Q10·Q31·Q40에 이어 Q72(약물유전 유전자 + UK Biobank·FinnGen·gnomAD + 암, 8건)·Q91(약물유전 + cBioPortal·GENIE·TCGA, 0건)에서 S1은 Ukpe 2026(*BMC Med Genomics*, 1000 Genomes로 나이지리아 인구의 항암제 약물유전 변이) 1건, 신청 자료로 Du 2024(*Cancer Res*, CYP2A6 활성 × 흡연량과 폐암, ILCCO dbGaP, 한국 소속) 1건이 더해졌다. 종양 체세포 자료와 약물유전을 함께 쓴 S1은 여전히 AlMulla 2026(*Front Bioinform*) 1건이다. 6차 Q101(PharmGKB·CPIC·DPWG + 항암)·Q102(표시 문서 약물유전 + 항암)에서 S1은 **규제 문서 대조** 2건 — Deb 2024(*Medicines*, FDA 표시의 ADME 유전자 약물유전 정보를 CPIC 지침과 비교), Moschella 2025(*Clin Transl Sci*, 이탈리아 의약청 표시의 약물유전 정보 실행 가능성) — 이고, 종양 자료와 결합한 것은 없었다. 이 두 편은 사용자의 cpic-drift와 같은 설계다(추론: 둘 다 공개 지침·표시 문서끼리의 불일치를 세는 설계라는 점에서). 검색식 여덟 개 기준 "못 찾았다"이지 "없다"가 아니다(2026-12-16, PubMed).
10. **"자료 결함·재현성"(④) 계열이 5차에 늘었다** — 기존 TCGA-CDR·genieBPC·Brown 2022·Ahn 2024·Sepich-Poore 2024·Herbert 2026·Sánchez-Marqués 2024에 더해 Gumbis 2026(*Int J Mol Sci*, 암 CRISPR 스크린 저장소 간 재현성), Liu 2026(*Transl Lung Cancer Res*, 발표된 폐선암 예후 시그니처의 재현·외부 적용 감사), Hagiwara 2026(*Genome Res*, 종양 시료 변이 대립유전자 발현 평가의 교란 요인). Q81(종양 순도 편향)·Q82(시그니처 재현성) 상위 15건 중 이 계열은 각 1건이라, 검색 낱말이 일정하지 않은 장르라는 관찰은 그대로다. 사용자의 cpic-drift·pgx-reporting과 같은 계열이다(추론: 둘 다 공개 자원끼리의 불일치·재현성을 재는 설계라는 점에서). 6차에는 보고 품질 감사 3건(추세 분석·소아 신경종양 계획서·통합 암 치료 학술지 무작위 시험)과 약물 상승 예측 벤치마크 틀 SynVerse(*Brief Bioinform*)가 더해졌다.
11. **정량 약리 × 공개 자료**: 6차 Q115(집단 약동학·모형 기반 메타분석·노출-반응 + 발표 자료)에서 S1 3건 — 발표 연구 요약값으로 종양 동역학을 추정하는 베이즈 생성 모형(*CPT Pharmacometrics Syst Pharmacol* 2024), 비소세포폐암 생존 모형 기반 메타분석(*Comput Struct Biotechnol J* 2024), 발표된 오시머티닙 집단 약동학 모형으로 가상 환자 용량 탐색(*Pharmaceutics* 2026, 한국 소속). 시험 원자료를 쓴 질병 모형 2건(Vivli·로슈 공유 플랫폼)은 §4다. 규제 문서 쪽으로는 FDA 문서로 본 용량 최적화·용량 강도 분석 3건과 일본 시판 후 요구 1건(⑫)이 있다. 사용자 관심인 정량 약리가 공개 요약값만으로 학술지에 실리는 선례다. 검색식 하나 기준이라 빈도는 모른다.

## 6. 체계 검색 — 빈도 측정 (2026-12-16 실행)

- **검색식**(PubMed, 2026-12-16): `(TCGA[tiab] OR "Cancer Genome Atlas"[tiab] OR cBioPortal[tiab] OR GENIE[tiab] OR "MSK-CHORD"[tiab] OR DepMap[tiab]) AND (survival[tiab] OR response[tiab]) AND 2024:2026[dp] AND pubmed pmc[sb] NOT review[pt]` — PMC 전문이 있는 것만(자료 공개 문구를 읽기 위해). PMC 제한 없이는 12,752건. **모집단은 중복 없이 9,565편**이다 — 분기별로 나눠 센 합 12,174는 전자판·인쇄판 날짜가 다른 분기에 걸린 논문을 두 번 셌다(2026-12-16 확인). 손 층 기준 중복 제거 크기는 상위 26 · 중위 264 · 하위 9,275이고, 이 크기로 다시 가중해도 S1 13%·S1E 51%는 그대로다.
- **층**(내가 정한 목록, 영향력 지수 자료로 정한 것 아님 — `scripts/survey.py`의 `TIER_A`·`TIER_B`): 상위 = Nature·Cell·Science 계열 종양·유전체지와 *JCO*·*Lancet Oncol*·*JAMA Oncol*·*Ann Oncol*·*Nat Commun*·*Genome Biol* 등 18종 · 중위 = *Clin Cancer Res*·*Br J Cancer*·*JNCI*·*J Immunother Cancer*·*Bioinformatics* 등 25종 · 하위 = 나머지.
- **표본**: 층당 20편, 분기별로 나눈 결과 안에서 무작위 위치(seed 20261216). 상위층은 같은 논문이 두 번 뽑혀 19편.
- **분류**: PMC 전문의 자료 공개 문구 + 방법 절의 실험 낱말(western blot, qPCR, 형질주입, 생쥐 …) + 자체 환자 모집 낱말을 스크립트가 표시하고, 제목과 함께 내가 판정했다. 판정 1 = Claude. 판정 2 = `sample_labels.tsv`를 보지 않은 별도 하위 에이전트(아래 이중 판정).

| 층 | 모집단 | 표본 | S1 공개만·실험 없음 | S1E 공개 + 자체 실험 | S2 공개 + 자체 환자 | S3 기관 자료 공개 | S4 유료·신청 | 자체 자료 위주 | 판정 불가 |
|---|---|---|---|---|---|---|---|---|---|
| 상위 | 33 | 19 | 5 | 0 | 3 | 1 | 2 | 8 | 0 |
| 중위 | 311 | 20 | 5 | 3 | 2 | 0 | 0 | 9 | 1 |
| 하위 | 11,830 | 20 | 3 | 12 | 2 | 0 | 0 | 3 | 0 |
| 모집단 가중 | 12,174 | 59 | 15% | 59% | 10% | 0% | 0% | 16% | — |

**결정적인 수 유형(S1 13편, 초록으로 판정, `sample_labels.tsv`의 `move`)**: §5-7의 ①~⑦에 둘을 더했다 — ⑧ 기존 틀 반복(시그니처·단일 유전자 예후), ⑨ 방법 도구(새 모형으로 성능 비교).

| 층 | ① 질문 모양 | ② 출처 교차 | ⑦ 해상도 | ⑧ 틀 반복 | ⑨ 방법 도구 | 계 |
|---|---|---|---|---|---|---|
| 상위 | 1 | 3 | 1 | 0 | 0 | 5 |
| 중위 | 0 | 0 | 1 | 0 | 4 | 5 |
| 하위 | 0 | 0 | 0 | 3 | 0 | 3 |

층마다 유형이 갈린다: 상위 = 출처 교차, 중위 = 방법 도구(*Brief Bioinform*·*Bioinformatics*), 하위 = 틀 반복. 단 상위 S1 5편 중 3편(Shi·Carli·Langtry)과 중위 Vaeyens, 하위 Zhu는 초록에 검증 실험이나 자체 집단이 보여 S1 판정 자체를 재검토해야 한다(`move_note`) — 이중 판정(아래)에서 다룬다.

**이중 판정**(2026-12-16, `survey/second_coder.tsv`): 판정 2는 스크립트 출력(`sample_classified.tsv`)·라벨 정의·PubMed 초록만 보고 59편을 다시 판정했다.
- 7개 범주 일치율 69.5%(41/59), Cohen κ = 0.62. S1 대 나머지 이분 일치율 89.8%, κ = 0.65.
- 불일치 18건 중 7건이 OWN↔S2(자체 자료가 주인지 공개 자료와 반반인지), 3건이 S1E↔S2. S1 관련 불일치 6건은 모두 판정 1이 S1, 판정 2가 S1E·S2·S4 — 그중 5건은 위 `move_note`에서 이미 재검토로 표시한 것이고, 나머지 1건(CIBRA)은 Hartwig 신청 자료를 썼다.
- **두 판정이 모두 S1인 것만 세면** 상위 2/19, 중위 3/20, 하위 2/20, 모집단 가중 10%(판정 1만으로는 15%). S1E는 하위층에서 판정 1 12/20, 판정 2 11/20로 거의 같다.
- 합의 S1 7편의 유형: 상위 ①·⑦, 중위 ⑨×3, 하위 ⑧×2. 층별 유형 갈림은 그대로다.

**외부 지표로 층 다시 정하기(3단계, 2026-12-16 2차 실행)**: SCImago는 여전히 Cloudflare 확인 화면(HTTP 403)이라, 이번에 열린 OpenAlex의 학술지 **2년 평균 피인용**(impact factor와 같은 정의)을 썼다(`scripts/survey.py ext_journals`·`sample_ext`, `survey/journals_openalex.tsv`). 모집단 9,565편의 학술지 758종 중 755종(9,455편)이 짝지어졌다.
- **규칙**(내가 정함): 학술지를 피인용 순으로 세워 상위 10% = 상위층(76종, 571편), 다음 15% = 중위층(113종, 2,422편), 나머지·미확인 = 하위층(566종, 6,572편). 층당 20편 무작위(seed 20261217), `survey/sample_ext_labels.tsv`. 판정 1만(이중 판정 없음).
- 지표의 결함: *J Clin Oncol*(2.37)·*Ann Oncol*(1.75)은 학회 초록이 분모에 들어가 하위층으로 떨어지고, *Front Immunol*(7.96)·*Sci Rep*(6.68)은 중위층에 든다 — 손 목록과 층 경계가 크게 다르다.

| 층(OpenAlex) | 모집단 | 표본 | S1 | S1E | S2 | 자체 위주 | S1 비율 (95% CI) | S1E 비율 (95% CI) |
|---|---|---|---|---|---|---|---|---|
| 상위 10% | 571 | 20 | 6 | 1 | 1 | 12 | 30% (15–52) | 5% (1–24) |
| 다음 15% | 2,422 | 20 | 6 | 8 | 2 | 4 | 30% (15–52) | 40% (22–61) |
| 나머지 | 6,572 | 20 | 8 | 5 | 4 | 3 | 40% (22–61) | 25% (11–47) |
| 모집단 가중 | 9,565 | 60 | | | | | **37% (±16%p)** | **28% (±14%p)** |

- **손 층 표(S1 13%·S1E 51%)와 어긋난다.** 판정자 흔들림인지 보려고 1차 하위층 20편을 라벨을 보지 않고 다시 판정했다(`survey/recode_c20.tsv`): 17/20 일치, S1 3편은 모두 같았다 — 판정 기준은 그대로다. 남는 설명은 (a) 층당 20편의 표본 변동(하위층 S1: 손 층 5/40 = 12%(5–26) 대 OpenAlex 층 8/20 = 40%(22–61), 구간이 겹치지 않는다), (b) 이번 나머지 층에 *Discov Oncol*·*Transl Cancer Res*·*Medicine* 같은 "계산만" 논문지가 몰린 구성 차이다(추론: 학술지별 표본 수에서, 학술지별 S1 비율은 재지 않음).
- 층과 상관없이 바뀌지 않은 것: 상위층은 자체 자료 위주(손 층 12/26, OpenAlex 층 12/20)이고 S1E는 상위층에서 드물다(12%·5%).
- **결정적인 수 유형(OpenAlex 층 S1 20편, 3차 실행 1단계, 초록으로 판정, `survey/sample_ext_labels.tsv`의 `move`)**: 상위 10% ①×2·②×2·⑤·⑧ / 다음 15% ⑧×5·② / 나머지 ⑧×6·⑥·②. 손 층 표본과 같은 방향이다 — 상위층은 질문 재구성·출처 교차, 그 아래는 틀 반복(⑧ 12/14). 다만 손 층 중위에서 많던 ⑨ 방법 도구는 OpenAlex 다음 15%에 0편이다(두 학술지는 다음 15% 층에 들지만 그 층 2,422편 중 42편뿐이라 20편 표본에 뽑히지 않았다, `journals_openalex.tsv`). S1 판정 자체가 흔들리는 2편: 40126590(훈련 집단이 자체 조직 미세배열 75명)·39669156(자체 NSCLC 집단으로 검증) — 초록 기준 S2 후보, 이중 판정에서 다룬다.

**표본 확대(4단계, 2026-12-16)**: 층당 40편 목표로 새로 뽑았다(seed 20261218, 첫 표본 PMID 제외, `scripts/survey.py sample_more`). 상위층은 중복을 빼면 26편이 전부라 **전수**가 됐다. 새 47편은 판정 1만(`survey/sample40_labels.tsv`), 첫 59편은 이중 판정 뒤 S1 불일치 6건을 판정 2 쪽으로 고친 값을 합쳤다. 신뢰구간은 Wilson 95%.

| 층 | 모집단 | 표본 | S1 | S1E | S2 | S3 | S4 | 자체 위주 | 불가 | S1 비율 (95% CI) | S1E 비율 (95% CI) |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 상위 | 33 | 26(전수) | 3 | 3 | 5 | 1 | 2 | 12 | 0 | 12% | 12% |
| 중위 | 311 | 40 | 9 | 4 | 7 | 0 | 3 | 16 | 1 | 22% (12–38) | 10% (4–23) |
| 하위 | 11,830 | 40 | 5 | 21 | 3 | 0 | 0 | 11 | 0 | 12% (5–26) | 52% (37–67) |
| 모집단 가중 | 12,174 | 106 | | | | | | | | **13% (±10%p)** | **51% (±15%p)** |

- 첫 표(판정 1, 59편)의 가중 S1 15%·S1E 59%가 13%·51%로 내려갔다. 방향은 같다: 하위층은 S1E가 절반, S1은 층과 상관없이 10~20%대.
- 결정적인 수 유형(S1 17편: 첫 표본 합의 7 + 새 10): 상위 ①·④·⑦ / 중위 ⑨×5, ②·⑤·⑥·⑧ 각 1 / 하위 ⑧×5. 중위의 "방법 도구", 하위의 "틀 반복" 쏠림이 새 표본에서도 되풀이됐다.

**이중 판정 2차(3차 실행 2단계, 2026-12-16, `survey/second_coder_run3.tsv`)**: 손 층 새 47편 + OpenAlex 층 60편 = 107편을 판정 1의 라벨을 보지 않은 별도 하위 에이전트가 다시 판정했다(입력: 스크립트 출력 열·자료 공개 문구·PubMed 초록, 1차와 같은 라벨 정의).
- 7개 범주 일치율: 손 층 47편 95.7%(κ 0.94) · OpenAlex 층 60편 78.3%(κ 0.70) · 합 86.0%(κ 0.81). S1 대 나머지: 97.9%(κ 0.93) · 86.7%(κ 0.71).
- S1 관련 불일치 9건, 1차와 같은 규칙으로 판정 2 쪽을 택했다(`scripts/tiers.py`): S1→S2 3건(Kang 2024 *Nat Commun* 자체 폐암 면역항암제 집단, 그리고 1단계에서 재검토로 표시한 40126590·39669156), S1→S4 1건(42237160, HLA 형을 접근 통제 원자료에서 구함), S1E→S1 3건(실험 낱말이 HPA 공개 염색·인용 맥락), S2→S1 1건(TCGA + 발표 논문 메타분석), OWN→S1 1건.
- 합의 뒤: 손 층 상위 S1 3→2(전수 26편 중), 가중 S1 13%(±10%p)·S1E 51%(±15%p) 그대로(중복 제거 모집단 26·264·9,275로 가중). OpenAlex 층 상위 25%(11–47)·다음 15% 30%(15–52)·나머지 55%(34–74), **가중 S1 47%(±16%p)**, S1E 22%(±13%p). 두 층 정의의 차이가 판정 1만 쓸 때(13% 대 37%)보다 커졌다 — 판정 기준 탓이 아니라는 1차 결론과 맞는다.

**SJR 층(3차 실행 3단계)**: SCImago 순위 CSV(`journalrank.php?year=2024&out=xls`)는 2026-12-16 3차 실행에서도 Cloudflare 확인 화면(HTTP 403)이다. 사람 확인 화면을 넘지 않았고 SJR 재층화는 하지 않았다.

**OpenAlex 층 표본 확대(3차 실행 4단계, 2026-12-16)**: 층당 20편을 더 뽑아 40편으로(seed 20261219, 첫 표본 PMID 제외, `survey.py sample_ext … sample_ext.tsv`), `survey/sample_ext40_labels.tsv`. 새 60편도 같은 하위 에이전트 방식으로 이중 판정했다 — 7개 범주 83.3%(κ 0.77), **S1 대 나머지 100%**(`second_coder_run3.tsv`의 `openalex40`). 표는 S1 관련 불일치를 판정 2 쪽으로 고친 값(`scripts/tiers.py`).

| 층(OpenAlex) | 모집단 | 표본 | S1 | S1E | S2 | S4 | 자체 위주 | S1 비율 (95% CI) | S1E 비율 (95% CI) |
|---|---|---|---|---|---|---|---|---|---|
| 상위 10% | 571 | 40 | 5 | 5 | 4 | 1 | 25 | 12% (5–26) | 12% (5–26) |
| 다음 15% | 2,422 | 40 | 11 | 16 | 6 | 0 | 7 | 28% (16–43) | 40% (26–55) |
| 나머지 | 6,572 | 40 | 20 | 11 | 5 | 0 | 4 | 50% (35–65) | 28% (16–43) |
| 모집단 가중 | 9,565 | 120 | | | | | | **42% (±11%p)** | **30% (±10%p)** |

**13% 대 42%를 가르는 검사(2026-12-16)**: 판정이 아니라 표본 구성이 다르다.
- 판정과 무관한 스크립트 지표(방법 절에 실험 낱말이 하나라도 있는 비율, `wet>0`)가 이미 갈린다 — 손 층 가중 81%, OpenAlex 층 가중 60%. 라벨을 붙인 225편에서 실험·자체 환자 낱말이 없는 논문은 61%가 S1, 낱말이 있는 논문은 3%만 S1이라, 이 지표가 S1 비율을 거의 정한다.
- 손 층 표본기의 결함 하나를 찾았다: 분기별로 나눠 세면 전자판·인쇄판 날짜가 다른 분기에 걸린 논문 2,609편(27%)이 두 번 들어가 **두 배 확률로 뽑힌다**. 손 층 하위 40편 중 이런 논문이 17편(42%, 이중 확률이면 기대 43%), OpenAlex 층 120편 중 23편(19%)이다. 두 날짜를 가진 논문은 인쇄판이 있는 학술지 것이고 실험 낱말 비율이 높다(OpenAlex 표본에서 87% 대 단일 날짜 62%). 다만 1/중복 횟수로 다시 가중해도 손 층 `wet>0`은 83%로 거의 그대로라 이것만으로는 차이가 설명되지 않는다.
- **층 없는 단순 무작위 표본 210편**(중복 제거 모집단 9,575편, 앞 표본 제외, seed 20261220, `survey/srs_classified.tsv`, 스크립트 분류만): `wet>0` **68%(62–74)**, 실험·자체 환자 낱말 모두 없음 **29%(23–35)**. 두 층 표본 값(81%·60%)이 모두 이 구간 밖이다.
- 이 단순 표본의 낱말 비율에 라벨 225편의 조건부 S1 비율(61%·3%)을 곱하면 **S1 ≈ 20%(부트스트랩 95% 15–26)**, S1E ≈ 29%다. 조건부 비율이 층과 상관없이 같다고 가정한 추정이다(추론: 손 층·OpenAlex 층 모두 낱말 없는 논문의 대부분이 S1이었다는 사실에서). 단순 표본 210편을 직접 판정하면 가정 없이 확정된다.

남은 일: 모집단 S1 비율은 손 층 13%·OpenAlex 층 42%·단순 무작위 210편 보정 추정 20%(15–26)로, 마지막이 층 표본의 구성 편차를 피한 값이다. 단순 표본 210편 직접 판정, SJR CSV(사람이 `survey/`에 두면) 재층화가 남았다. 원자료: `survey/sample_labels.tsv`(판정), `survey/sample_classified.tsv`(스크립트 출력). `field-scoring-plan.md` §10의 7단계.

## 출처

PMID는 PubMed에서 2026-12-16 서지를 확인했다(제목·학술지·연도). 📄 표시는 같은 날 PMC 전문에서 자료 공개 문구를 읽었다.
- PMC 링크: TCGA-CDR PMC6066282 · Thorsson PMC5982584 · Litchfield PMC7933824 · Chowell PMC9363980 · SELECT PMC9310669 · xCell PMC5688663 · ENLIGHT PMC10029756 · LORIS PMC11962634 · PERCEPTION PMC13447014 · P-NET PMC8514339 · Kather 2019 PMC7423299 · Kather 2020 PMC7610412 · Chen 2022 PMC10397370 · Trial Pathfinder PMC9007176 · MSK-MET PMC9147702 · Samstein PMC6365097 · MSK-CHORD PMC11655358
- 그 밖: Gentles https://pmc.ncbi.nlm.nih.gov/articles/PMC4852857 · Jiang https://pubmed.ncbi.nlm.nih.gov/30127393/ · Lee 2018 https://pmc.ncbi.nlm.nih.gov/articles/PMC6026173 · 9p21 https://pmc.ncbi.nlm.nih.gov/articles/PMC8460828 · 면역-콜라겐 https://pmc.ncbi.nlm.nih.gov/articles/PMC11110954 · HMF-CPI https://pmc.ncbi.nlm.nih.gov/articles/PMC11310399 · 저산소 https://pmc.ncbi.nlm.nih.gov/articles/PMC12816908/ · COMPASS https://pmc.ncbi.nlm.nih.gov/articles/PMC13472881/ · TCGADEPMAP https://pmc.ncbi.nlm.nih.gov/articles/PMC11358024 · Singal https://jamanetwork.com/journals/jama/article-abstract/2730114 · ALK https://academic.oup.com/oncolo/article/30/5/oyaf005/8126963 · 대조군 재현 https://pmc.ncbi.nlm.nih.gov/articles/PMC10472103 · 776개 https://pubmed.ncbi.nlm.nih.gov/41647353/
- 조회 스크립트: [scripts/pm.py](scripts/pm.py)(제목 → PubMed 서지), [scripts/da.py](scripts/da.py)(PMC 전문의 자료 공개 문구 추출) — 1차.
- 2차·체계 검색: [scripts/survey.py](scripts/survey.py) — `sample`(층별 무작위 표본), `query`(검색식 관련도 상위 N), `classify`(서지 + PMC 전문 자료 공개 문구 + 실험 낱말 표시). 2차는 제목 목록 대신 검색식으로 후보를 뽑았다(기억에서 후보를 꺼내지 않기 위해). 검색식은 `survey/queries.tsv`, 결과는 `survey/*_classified.tsv`. 2026-12-16 실행.
