# 7~12단계(분석·검증·DB)만으로 학술지에 실린 사례

2026-12-16 수집(1차 41건 → 2차 +40건 → 3차 +101건 = 182건). 질문: "새 실험 없이, 남이 만든 자료를 분석해서 학술지에 실린 연구가 있나?"
**§1~§4 표는 전수가 아니다** — 1차는 웹 검색 약 10건 + PubMed 조회, 2차는 방향별 PubMed 검색식 7개(Q1~Q7)의 관련도 상위 10건, 3차는 검색식 30개(Q8~Q37)의 관련도 상위 15건(중복·기존 사례 제외 352편 → 방법 절에 실험·자체 환자 낱말이 없는 것 위주로 101건)에서 골랐다(`survey/queries.tsv`, `survey/expand3*`·`expand4*`). 2·3차 행의 저자·학술지·연도는 PubMed XML에서 스크립트로 옮겼다. 3차 행의 주제 설명은 제목·초록을 보고 내가 줄인 것이다. 빈도는 §6 체계 표본만 근거다.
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

## 5. 관찰

근거는 두 갈래다. **빈도**는 §6 체계 표본(106편, 무작위)만 근거다. **모양**은 §1~§4 사례 182건(검색식으로 골랐고 무작위 아님)에서 읽은 것이라 추론이다.

1. **"공개 자료만 + 새 실험 없음"(S1)은 층과 상관없이 소수다** — 표본 40편/층(상위는 전수 26편) 기준 상위 12%, 중위 22%(95% CI 12–38), 하위 12%(5–26), 모집단 가중 **13%(±10%p)**. 첫 59편 판정 1만 쓴 값(15%)에서 이중 판정(κ 0.62)으로 S1 6건이 빠지며 내려갔다.
2. **하위층의 절반은 "공개 자료 분석 + 형식적 세포 실험"(S1E)이다** — 하위 52%(37–67), 중위 10%, 상위 12%. 하위층이 모집단의 97%(11,830/12,174)라 가중 **51%(±15%p)**. 이 검색식에 걸리는 논문의 다수는 TCGA 분석 뒤에 qPCR·세포 실험을 붙인 형식이다.
3. **상위층은 자체 자료가 중심이다** — 상위 26편 중 자체 위주 12, 공개+자체 5, 유료·신청 2, 기관 자료 공개 1. 상위 18개 학술지는 이 검색식 모집단의 0.3%(33/12,174)뿐이다.
4. **층마다 결정적인 수의 유형이 갈린다**(S1 17편): 상위 ①·④·⑦(질문 모양·자료 정리·해상도), 중위 ⑨ 방법 도구 5편 + ②·⑤·⑥·⑧ 각 1, 하위 ⑧ 틀 반복 5편. 사례 3차 86건(§1)도 같은 쏠림이다 — ⑧ 20, ⑥ 13, ⑨ 12, ②·⑩·⑪ 각 10, ⑦ 4, ⑤ 3, ④ 2, ①·⑫ 각 1. 학술지는 *Sci Rep*·*Cancers*(각 6), *Front Immunol*(5), *Discov Oncol*(4) 순.
5. **유형 목록**(§6 판정에 씀): ① 질문 모양 바꾸기(TIDE, Davoli) ② 출처 교차(ISLE, ENLIGHT, PERCEPTION, CellHit, 멘델 무작위화) ③ 자기 도구로 새 축(PRECOG) ④ 자료 정리·결함 자체(TCGA-CDR, 약물유전자 명명 모순, GENIE BPC 선택 편향) ⑤ 사진 같은 다른 매체(GPU 필요) ⑥ 하위군 비교(인종·성별·나이·동반 변이·전이 부위) ⑦ 해상도 바꾸기(변이형·도메인·구조 변이 단위) ⑧ 기존 틀 반복(시그니처·단일 유전자 예후) ⑨ 방법 도구(새 모형으로 성능 비교) ⑩ 희귀 암종 지형(GENIE 기술 통계) ⑪ 약물감시 불균형 분석(FAERS) ⑫ 발표 결과 재합성(간접 비교). ⑤만 GPU가 필요하고 나머지는 CPU로 된다(추론: 통계·회귀 중심이라는 사실에서, 개별 확인 안 함).
6. **중위·하위 학술지 S1의 흔한 모양 셋**(사례에서): (a) GENIE·cBioPortal·MSK-MET로 **표적 변이의 하위군 차이**(⑥) 또는 **희귀 암종 지형**(⑩) — 같은 저자군이 *Cancers*·*Life*·*J Pers Med*에 암종만 바꿔 여러 편을 냈다(Hsia 4편, Gobel 2편); (b) FAERS **약물감시**(⑪) — 항체-약물 접합체·면역항암제 이상반응, 2025년에 몰려 있다; (c) GWAS 요약 통계 **멘델 무작위화**로 약물 표적(②) — 신청 자료(UK Biobank)의 *요약 통계*는 공개라 §1에 넣었다.
7. **§3 → §1 흐름**: MSK-CHORD(*Nature* 2024-11)·MSK-MET(*Cell* 2022)·GENIE BPC 공개판이 나온 뒤 1~3년 안에 외부 연구자의 중위·하위 학술지 논문이 나온다(MSK-CHORD: PubMed 10편 중 외부 연구자 8편, 그중 2편 medRxiv, 모두 2026년 · MSK-MET 2025~26년 3편 · BPC 공개판 3편 — §1).
8. **한국 연구자**: Q5(155건) 상위 10건 중 S1 6건, Q11(한국 소속 + 표적치료) 등 3차 추가분 중 한국 소속 S1 7건(*Brief Bioinform*, *BMC Res Notes*, *Genes*, *Sci Rep*, *Am J Cancer Res*, *IJMS*, *Discov Oncol*). 같은 출발선의 국내 선례가 중위·하위 학술지에 꾸준히 있다.
9. **약물유전 × 공개 종양 자료는 여전히 얇다** — Q7(83건) 상위 10건 종양 환자 대상 0, Q10(DPYD·UGT1A1·TPMT·NUDT15 + TCGA·GENIE·cBioPortal + 독성·약물유전) **3건**, Q31(약물유전 + gnomAD·1000G·All of Us, 35건)은 대부분 인구집단 빈도 연구. 종양 쪽 S1은 AlMulla 2026(*Front Bioinform*, 범암종 약물유전 변이) 1건, 약물유전 자료 결함은 Ahn 2024(*Genes*, 별표 명명 모순) 1건을 찾았다. 검색식 세 개 기준 "못 찾았다"이지 "없다"가 아니다(2026-12-16, PubMed).
10. TCGA-CDR(*Cell* 2018)·genieBPC(*Bioinformatics* 2023)·Brown 2022(*JAMA Oncol*, BPC 지연 진입 편향)·Ahn 2024는 "남들이 쓰는 자료의 결함·정리"(④) 계열이다 — 사용자의 cpic-drift·pgx-reporting과 같은 계열이다(추론). 단 Q13(TCGA 자료 품질 낱말, 286건) 상위 15건에서는 이 계열이 거의 안 나왔다 — 이 장르는 검색 낱말이 일정하지 않다.

## 6. 체계 검색 — 빈도 측정 (2026-12-16 실행)

- **검색식**(PubMed, 2026-12-16): `(TCGA[tiab] OR "Cancer Genome Atlas"[tiab] OR cBioPortal[tiab] OR GENIE[tiab] OR "MSK-CHORD"[tiab] OR DepMap[tiab]) AND (survival[tiab] OR response[tiab]) AND 2024:2026[dp] AND pubmed pmc[sb] NOT review[pt]` — PMC 전문이 있는 것만(자료 공개 문구를 읽기 위해). PMC 제한 없이는 12,752건.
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

**외부 지표로 층 다시 정하기(3단계) — 못 했다**: SCImago(www.scimagojr.com)는 Cloudflare 사람 확인 화면(HTTP 403, `cf-mitigated: challenge`)을 돌려주고, 대체 지표인 OpenAlex(api.openalex.org)는 이 클라우드 환경 네트워크 정책이 막았다(2026-12-16). 층 목록은 여전히 손으로 정한 것이다.

**표본 확대(4단계, 2026-12-16)**: 층당 40편 목표로 새로 뽑았다(seed 20261218, 첫 표본 PMID 제외, `scripts/survey.py sample_more`). 상위층은 중복을 빼면 26편이 전부라 **전수**가 됐다. 새 47편은 판정 1만(`survey/sample40_labels.tsv`), 첫 59편은 이중 판정 뒤 S1 불일치 6건을 판정 2 쪽으로 고친 값을 합쳤다. 신뢰구간은 Wilson 95%.

| 층 | 모집단 | 표본 | S1 | S1E | S2 | S3 | S4 | 자체 위주 | 불가 | S1 비율 (95% CI) | S1E 비율 (95% CI) |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 상위 | 33 | 26(전수) | 3 | 3 | 5 | 1 | 2 | 12 | 0 | 12% | 12% |
| 중위 | 311 | 40 | 9 | 4 | 7 | 0 | 3 | 16 | 1 | 22% (12–38) | 10% (4–23) |
| 하위 | 11,830 | 40 | 5 | 21 | 3 | 0 | 0 | 11 | 0 | 12% (5–26) | 52% (37–67) |
| 모집단 가중 | 12,174 | 106 | | | | | | | | **13% (±10%p)** | **51% (±15%p)** |

- 첫 표(판정 1, 59편)의 가중 S1 15%·S1E 59%가 13%·51%로 내려갔다. 방향은 같다: 하위층은 S1E가 절반, S1은 층과 상관없이 10~20%대.
- 결정적인 수 유형(S1 17편: 첫 표본 합의 7 + 새 10): 상위 ①·④·⑦ / 중위 ⑨×5, ②·⑤·⑥·⑧ 각 1 / 하위 ⑧×5. 중위의 "방법 도구", 하위의 "틀 반복" 쏠림이 새 표본에서도 되풀이됐다.

남은 일: 외부 지표 층(SJR CSV를 사람이 내려받아 `survey/`에 두면 바로 재층화 가능). 새 47편의 이중 판정. 원자료: `survey/sample_labels.tsv`(판정), `survey/sample_classified.tsv`(스크립트 출력). `field-scoring-plan.md` §10의 7단계.

## 출처

PMID는 PubMed에서 2026-12-16 서지를 확인했다(제목·학술지·연도). 📄 표시는 같은 날 PMC 전문에서 자료 공개 문구를 읽었다.
- PMC 링크: TCGA-CDR PMC6066282 · Thorsson PMC5982584 · Litchfield PMC7933824 · Chowell PMC9363980 · SELECT PMC9310669 · xCell PMC5688663 · ENLIGHT PMC10029756 · LORIS PMC11962634 · PERCEPTION PMC13447014 · P-NET PMC8514339 · Kather 2019 PMC7423299 · Kather 2020 PMC7610412 · Chen 2022 PMC10397370 · Trial Pathfinder PMC9007176 · MSK-MET PMC9147702 · Samstein PMC6365097 · MSK-CHORD PMC11655358
- 그 밖: Gentles https://pmc.ncbi.nlm.nih.gov/articles/PMC4852857 · Jiang https://pubmed.ncbi.nlm.nih.gov/30127393/ · Lee 2018 https://pmc.ncbi.nlm.nih.gov/articles/PMC6026173 · 9p21 https://pmc.ncbi.nlm.nih.gov/articles/PMC8460828 · 면역-콜라겐 https://pmc.ncbi.nlm.nih.gov/articles/PMC11110954 · HMF-CPI https://pmc.ncbi.nlm.nih.gov/articles/PMC11310399 · 저산소 https://pmc.ncbi.nlm.nih.gov/articles/PMC12816908/ · COMPASS https://pmc.ncbi.nlm.nih.gov/articles/PMC13472881/ · TCGADEPMAP https://pmc.ncbi.nlm.nih.gov/articles/PMC11358024 · Singal https://jamanetwork.com/journals/jama/article-abstract/2730114 · ALK https://academic.oup.com/oncolo/article/30/5/oyaf005/8126963 · 대조군 재현 https://pmc.ncbi.nlm.nih.gov/articles/PMC10472103 · 776개 https://pubmed.ncbi.nlm.nih.gov/41647353/
- 조회 스크립트: [scripts/pm.py](scripts/pm.py)(제목 → PubMed 서지), [scripts/da.py](scripts/da.py)(PMC 전문의 자료 공개 문구 추출) — 1차.
- 2차·체계 검색: [scripts/survey.py](scripts/survey.py) — `sample`(층별 무작위 표본), `query`(검색식 관련도 상위 N), `classify`(서지 + PMC 전문 자료 공개 문구 + 실험 낱말 표시). 2차는 제목 목록 대신 검색식으로 후보를 뽑았다(기억에서 후보를 꺼내지 않기 위해). 검색식은 `survey/queries.tsv`, 결과는 `survey/*_classified.tsv`. 2026-12-16 실행.
