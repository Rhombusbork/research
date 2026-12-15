# 선행연구 탐색 — 방향별 판독 (2026-12-15)

하나의 점수로 줄 세우는 대신 **기여가 어디에 있는가**로 6개 방향을 나누고, 방향마다 최적 후보를 골랐다.
점수 순위가 범용 라이브러리(joblib, pandas, scikit-learn)로 채워져 동반 코드가 상위 30에 하나도 들지 못한 문제를
대체한다([prior-research_report.md](prior-research_report.md) 2026-12-15 항목).

## 판독 범위와 한계

- 대상: 1단계가 모은 논문 중 **동반 코드(K1·K2)가 붙은 1,840편**. 남의 도구(K3·K4)는 뺐다.
- 방향별 결정적 신호로 상위 70편씩 뽑아 중복을 합친 **360편의 초록을 전부 읽었다**. 규칙·신호는 `work/scripts/direction_pool.py` 머리말. 풀: `work/results/2026-12-15_directions/pool.tsv`, 판독 파일: `reading.md`.
- 후보로 좁힌 29개 저장소는 **메타데이터(별·포크·라이선스·최근 푸시)·파일 구성·README까지 더 읽었다**. 실행하지는 않았다.
- 본문은 읽지 않았다. 숫자는 초록 기준이다. **선행 점유 확인(`prior-art-first.md` 4축)은 아직 하지 않았다** — 아래 "맞붙일 두 자료"는 착수 승인이 아니라 후보다.
- 방향 배정과 선정은 Claude의 판단이고 독립 검증이 아니다.

---

## D1 질문형 — 코드는 평범, 질문과 자료 결합이 기여

가장 참고할 지점: **원래 같은 말을 해야 하는 두 출처를 맞붙여 어긋남을 숫자 하나로 냈다.**

| 논문 | 맞붙인 두 자료 | 한 숫자 | 저장소 상태 |
|---|---|---|---|
| **농약 노출과 조기발병 대장암** (Nat Med 2026-04)[^eocrc] | 공개 DNA 메틸화(TCGA·GEO) ↔ 미국 94개 카운티 21년치 농약 사용 통계 | 피클로람 연관, 발견 코호트 조정 P=4.4×10⁻⁴ → 9개 코호트 복제 P=1.5×10⁻² → 카운티 발생률 검증 P=4.52×10⁻⁴ | R 15개(그림 5), MIT, 입력자료 동봉. 3단 설계(발견→복제→생태학적 검증)가 전부 스크립트 9단계에 있다 |
| **감정조절 능력에는 공통 신경 지문이 없다** (Nature 2026-10)[^nider] | 같은 능력을 잰다는 세 지표(설문·과제 평정·편도체 하향조절) ↔ 40개 fMRI 데이터셋 2,175명 | 셋이 공통 핵심으로 수렴하지 않음. 설문은 전뇌에서 신경 연관 없음 | R 37개, MIT, 사전등록 컨소시엄. Turner 2008과 같은 "어긋남" 모양 |
| **임상 감시가 콜레라 부담을 가린다** (Nat Med 2024-02)[^chol] | 진료 기반 감시 ↔ 종단 혈청학 + 의료이용 행태 | 연간 감염률 1,000명당 535(95% CrI 514–556). 보고 건수는 감염 시기와 일관되게 상관하지 않음 | R 11개, GPL-3.0, **분석 자료가 저장소에 그대로** 있다. 재현 난도가 가장 낮다 |
| **항생제 처방과 장내 미생물** (Nat Med 2026-03)[^abx] | 스웨덴 처방의약품 레지스트리(개인 단위 8년) ↔ 분변 메타지놈 14,979명 | 클린다마이신·플루오로퀴놀론·플루클록사실린을 4–8년 전에 쓴 것이 종의 10–15%의 존재비와 연관 | R 69개, CC0-1.0(재사용 제약 없음). **약물 노출을 다룬다는 점에서 전공과 가장 가깝다.** 자료는 민감정보라 비공개 |
| **시퀀싱 전략별 연관 신호 수확량** (Nat Genet 2024-09)[^yield] | WGS ↔ WES+임퓨테이션, 동일 14.9만 명 100개 형질 | 변이 수는 약 5배 많은데 검출 신호 차이는 1% | 저장소가 거의 비어 있다(코드 8, 라이선스 없음, 떼어 쓸 부품 없음). **설계만 배운다** |
| **193개국 항생제내성 거버넌스** (Nat Med 2026-03)[^amr] | 정책문서 269건으로 만든 거버넌스 지수 ↔ 사용량·내성·사망 (2017–2022) | 지수 30.7→44.5/100. 내성 상승은 국가계획 채택 5년 뒤에야 유의(β=2.43, 95% CI 1.02–3.85) | R 22개가 **전부 그림 스크립트**. 분석 본체는 없다. 설계만 본다 |

**이 방향의 공통 수법**: ① 같아야 할 두 출처의 차이를 잰다(콜레라, 감정조절, 시퀀싱 수확량) ② 서로 무관한 공개 자료를 처음 연결한다(농약, 항생제, 거버넌스). 둘 다 코드는 데이터 관리와 회귀 수준이다.

## D2 방법형 — 특수한 아이디어로 만든 방법

| 논문 | 아이디어 한 줄 | 저장소 상태 |
|---|---|---|
| **Dyna-1** (Nature 2026-08)[^dyna] | **NMR 스펙트럼에서 "빠진 것"을 신호로 쓴다.** 밀리초 운동은 신호를 검출 한계 밖으로 퍼뜨리므로, BMRB 약 1만 단백질의 미할당 잔기가 곧 동역학의 표지다 | Python 111, HF 모델·데이터셋·Colab 공개, 별 122. 라이선스 자체 문구(확인 필요). GPU 3회 언급 |
| **Twigstats** (Nature 2025-01)[^twig] | **고정돼 있던 시간축을 연다.** 최근 시점의 합착만 보도록 계보를 시간 층화해 f-통계량 검정력을 한 자릿수 배 올렸다 | R 패키지, 문서·테스트·시뮬레이션 자료 동봉, MIT, 2026-11 푸시. 범용성 8/10 |
| **Locityper** (Nat Genet 2025-10)[^loc] | 짧은 읽기로 **과다다형 유전자**(HLA·KIR·MUC·FCGR)를 판정한다. 범유전체에서 뽑은 좌위 반수체형에 읽기를 정렬하고 정렬·삽입크기·깊이 프로파일을 함께 최적화 | Rust, 문서·컨테이너·예제, MIT, 별 52, 2026-12-09 푸시. **CYP2D6 같은 유사유전자·구조변이 좌위와 직결된다** |
| **tinyRNN** (Nature 2025-07)[^tiny] | **유닛 1~4개짜리 RNN**이 고전 인지모델과 큰 신경망을 모두 이기고, 동역학계 개념으로 해석까지 된다 | Python 251(그림 31), 별 49, **라이선스 없음 → 재사용 법적 근거 없음** |
| **SynTracker** (Nat Biotechnol 2024-06)[^syn] | SNP 대신 **synteny(블록 순서)**로 균주를 비교한다. 기존 도구가 쓰지 않던 신호라 SNP 오류·DB 의존에서 자유롭다 | Python 9개로 작다. 진입점·"내 자료" 안내·예제 있음. **라이선스 없음** |
| **SVision-pro** (Nat Biotechnol 2024-03)[^svp] | 유전체 간 차이를 **그림으로 그려** instance segmentation으로 구조변이를 찾는다. 추론 모델 사전 설정이 필요 없다 | Python 56, 모델 정의 있음, GPU 3회 |

**추출한 장치**: "빠진 것을 신호로"(Dyna-1), "남이 고정한 축을 연다"(Twigstats), "남이 안 쓰는 신호"(SynTracker), "극단적 축소"(tinyRNN), "다른 형식으로 바꿔 푼다"(SVision-pro). 앞의 둘은 `research-advice.md` A7의 생성 장치와 같다.

## D3 자원형 — 전수 계산·통합 자원 (붙여 쓸 재료)

| 자원 | 무엇을 전수로 냈나 | 붙이는 길 |
|---|---|---|
| **RGC-ME** 98.4만 엑솜 (Nature 2024-05)[^rgcme] | 미스센스 1,040만·pLOF 110만. LOF 비관용 유전자 3,988개(이 중 86개는 종전에 관용 판정), **pLOF엔 관용인데 미스센스가 결핍된 영역을 가진 유전자 1,482개** | 브라우저 공개. 약물유전자별 제약 정도를 전수로 잴 재료. 저장소는 코드 2개로 빈약 |
| **1kGP ONT 구조변이** 1,019명 (Nature 2025-07)[^ont] | 서열 해상 biallelic SV 10만+, 다대립 VNTR 30만 유전형 | IGSR FTP 완전 공개. **CYP2D6형 구조변이·하이브리드 대립유전자의 집단 빈도 재료** |
| **PAN-GO functionome** (Nature 2025-02)[^pango] | 인간 단백질코딩 유전자 82%를 덮는 통합 기능 68,667개, 진화 모델 기반 | GAF 파일 공개, BSD-3-Clause, 컨테이너·테스트 있음 |
| **TranslAGE** (Nat Med 2026-08)[^tage] | 중재연구 51건(공개+비공개)을 조화시키고 **후성 시계 16종 + DNAm 지표 94종을 일괄 계산** | `methylCIPHER` R 패키지(별 29, 테스트·"내 자료" 안내). 약물·생활습관 중재가 시계를 얼마나 움직이는가 |
| **범인구 G×E compendium** (Nature 2026-01)[^gxe] | 유럽·일본 44만 명 + 복제 54만 명의 유전×환경 상호작용 전장 요약통계 | NBDC에 요약통계 공개. **유전×약물 노출을 다룰 통계 틀** |
| **Pakistan Genome Resource** (Nature 2026-06)[^pgr] | 17.3만 명에서 **6,476개 유전자의 동형접합 LOF 보유자** — 자연 발생 LOF를 약리학적 억제의 모방으로 쓴다 | 부표에 엑솜 전역 homLoF 목록. 전공과 직결. 개인 수준 자료는 통제 |

## D4 벤치마크·정답지형 — 고정 정답지로 기존 순위를 뒤집기

| 논문 | 무엇을 뒤집었나 | 저장소 상태 |
|---|---|---|
| **딥러닝 섭동 예측이 선형 기준선을 못 이긴다** (Nat Methods 2025-08)[^lin] | 기초모델 5종 + 딥러닝 2종 **전부가** 의도적으로 단순한 선형 기준선을 넘지 못함 | Python 30개로 작다. MIT, 별 98, Zenodo 보존. **가장 싸게 따라 할 수 있는 감사 설계** |
| **HELPMed** (Nat Med 2026-02)[^help] | LLM 단독은 질환 식별 94.9%인데, **같은 LLM을 쓴 일반인 1,298명은 34.5% 미만**으로 대조군과 차이 없음. 표준 의학 벤치마크는 이 실패를 예측하지 못했다 | MIT, 데이터 HF 공개, 재현 노트북 하나로 주결과 산출 |
| **domainome** (Nature 2025-01)[^dom] | 500개 도메인 50만+ 변이의 안정성을 직접 측정 → **병원성 미스센스의 60%가 안정성 저하**로 설명됨 | Zenodo 공개, MIT. **AlphaMissense→APF2와 같은 재사용 길**: 약물유전 미스센스를 이 정답지에 붙인다 |
| **세포내 국재 예측기 벤치마크** (Nat Methods 2026-07)[^loc2] | 2배 큰 정답셋 3,814개로 재면 기존 예측기가 **세분 구획·다중국재·오국재 병원성 변이에서 무너진다** | Zenodo, MIT, 진입점·예제 있음. 실행은 N(대형 GPU) |
| **VESM** (Nat Methods 2026-03)[^vesm] | ESM 계열을 자기증류로 합쳐 변이효과 예측 최고 성능, 바이오뱅크 연속 표현형의 중증도까지 정량 | **프로테옴 전체 점수를 HF에 공개** — 자원으로도 쓴다. 라이선스 자체 문구 |

## D5 재분석 연장형 — 공개 요약통계·레지스트리로 발견을 낸다

| 논문 | 연장 가능한 지점 | 저장소 상태 |
|---|---|---|
| **GWAX 프록시 편향** (Nat Genet 2024-11)[^gwax] | 부모 병력 기반 알츠하이머 GWAS가 **생존 편향과 비무작위 참여**로 왜곡됨. 교육수준과의 유전상관이 크게 오도됨 | `GSUB`(GWAS-by-subtraction) 도구 하나, R 13kB, GPL-3.0. **같은 감사를 다른 질환·다른 프록시에 그대로 돌릴 수 있다** |
| **다코호트 프로테오지노믹스** (Cell 2026-05)[^pqtl] | 7.9만 명, pQTL 2.4만+. cis(생산·기능) vs trans(조절) 도구가 서로 다른 표현형 통찰을 준다. 약물 표적·재창출 후보 도출 | R 모듈이 크고 MR·공존국재 파이프라인 포함(103kB 스크립트), GPL-3.0 |
| **섬유근육통 GWAS 256만 명** (Nat Med 2026-07)[^fm] | 26개 좌위, 최강 신호가 **HTT 코딩변이**, 조절자 GPR52. 만성통증·정신질환과 유전상관 0.7 초과 | 요약통계 GWAS Catalog + PGS Catalog 공개. 저장소는 코드 4개, **라이선스 없음** |
| **다면발현 공유 유전분산(PHBC)** (Nat Genet 2026-06)[^phbc] | 질환의 SNP 유전율 중 보조질환들과 공유되는 몫: 15개 질환 평균 27±3%, 62개로 넓히면 48±5% | 요약통계 전부 공개(alkesgroup). R, 문서·테스트 있으나 **라이선스 없음** |
| **자궁내막증 다중오믹스** (Nat Genet 2026-04)[^endo] | 80개 좌위 + 조직별 전사·후성·단백 통합 → **약물 재창출 분석**(유방암·피임·조산 예방약) | Zenodo 공개. 도구 12개를 엮은 파이프라인 |

## D6 사전학습 모델형

| 모델 | 쓸모 | 개인 자원 가능성 |
|---|---|---|
| **GPN-Star** (Nature 2026-09)[^gpn] | 계통수·전장 정렬을 쓰는 유전체 언어모델. 코딩·비코딩 변이효과 예측 최고 성능, 병원성·미세매핑 GWAS 변이 우선순위에서 기존 방법을 크게 앞섬 | **사전계산 예측값을 HF에 공개** → 점수만 받아 쓰면 GPU 없이 가능. MIT, 별 390, 2026-12-07 푸시 |
| **Evo 2** (Nature 2026-03)[^evo] | 9조 염기, 100만 토큰 문맥. 미조정으로 BRCA1 변이 영향 예측 | Apache-2.0, 별 4,355, 컨테이너·테스트. 추론에 GPU 필요(조건부) |
| **TxGNN** (Nat Med 2024-09)[^tx] | 17,080개 질환 제로샷 약물 재창출. 적응증 예측 49.2%, 금기 35.1% 개선 | KG는 Harvard Dataverse 공개, MIT, 별 298. **2024-05 이후 푸시 없음** |
| **COMPASS** (Nat Med 2026-07)[^comp] | 면역관문억제제 반응 예측. 44개 면역 개념 병목 구조, 33개 암종 1만 종양 학습, 16개 코호트에서 22개 방법보다 우수 | 가중치 동봉, MIT, 별 123, 문서·예제·"내 자료" 안내 |
| **Protein2PAM** (Nat Biotechnol 2026-02)[^p2p] | Cas 단백질 서열만으로 PAM 특이성 예측, 변이 설계로 Nme1Cas 절단률 최대 50배 | HF에 학습자료·가중치 공개. 실행 조건부 |

## 순위에서 뺀 것 (도구 창고로만 둔다)

범용 라이브러리(joblib, pandas, scikit-learn, pysam, napari, zarr 등)와 **재현 전용** 저장소 652개.
전자는 효용 점수를 독점하지만 "새 결과를 낼 길"을 열지 않고, 후자는 그 논문 바깥으로 나가지 않는다.

## 다음 한 걸음

1. 방향 중 하나를 고른다. 전공 접점이 가장 두꺼운 순서는 D3(Pakistan homLoF·RGC-ME·1kGP ONT) → D4(domainome 정답지) → D2(Locityper) → D5(GWAX 감사 틀)다.
2. 고른 후보에 대해 `prior-art-first.md` 4축으로 선행 점유를 확인한다. 확인 전에는 주제로 부르지 않는다.
3. `research-advice.md` A8(한 문장·한 숫자 시험)과 A4(평가 기준 한 줄)를 통과시킨다.

[^eocrc]: Nat Med 2026-04, doi 10.1038/s41591-026-04166-9 영역. 저장소 `CancerCompBioLab/EOCRCexposome`. 초록·저장소 메타데이터 기준, 본문 미확인.
[^nider]: Nature 2026-10. 저장소 `MaurizioSicorello/NIDER_project`. 초록 기준.
[^chol]: Nat Med 2024-02. 저장소 `HopkinsIDD/cholera_burden_cascade`(데이터 동봉). 초록 기준.
[^abx]: Nat Med 2026-03. 저장소 `MolEpicUU/antibiotic_gut`. 초록 기준.
[^yield]: Nat Genet 2024-09. 저장소 `rgcgithub/ukb_genetic_association_yield`, `DecodeGenetics/graphtyper`. 초록 기준.
[^amr]: Nat Med 2026-03. 저장소 `SkylarZeng/global_amr_governance_2017-2022`. 초록 기준.
[^dyna]: Nature 2026-08. 저장소 `WaymentSteeleLab/Dyna-1`. 초록·README 기준.
[^twig]: Nature 2025-01. 저장소 `leospeidel/twigstats`, `leospeidel/twigstats_paper`. 초록·README 기준.
[^loc]: Nat Genet 2025-10. 저장소 `tprodanov/locityper`. 초록·README 기준. 256개 의학 관련 좌위에서 median QV>35, Illumina·HiFi 파이프라인 대비 10.9·1.7점 우위(초록).
[^tiny]: Nature 2025-07. 저장소 `jil095/tinyRNN`. 초록 기준.
[^syn]: Nat Biotechnol 2024-06. 저장소 `leylabmpi/SynTracker`. 초록 기준.
[^svp]: Nat Biotechnol 2024-03. 저장소 `songbowang125/SVision-pro`. 초록 기준.
[^rgcme]: Nature 2024-05. 저장소 `rgcgithub/rgc_me_analysis`(코드 2개). 수치는 초록 기준.
[^ont]: Nature 2025-07. 저장소 `marschall-lab/project-ont-1kg` 등 17개. 초록·README 기준.
[^pango]: Nature 2025-02. 저장소 `pantherdb/pango`, `pantherdb/db-PAINT`. 초록 기준.
[^tage]: Nat Med 2026-08. 저장소 `HigginsChenLab/methylCIPHER`, `LaskySuLab/OMICmAge`. 초록·README 기준. 라이선스 NOASSERTION.
[^gxe]: Nature 2026-01. 저장소 7개(`google-deepmind/deepmind-research` 등은 남의 도구). 초록 기준.
[^pgr]: Nature 2026-06. 저장소 `ericminikel/genetic_support`(CC-BY-4.0, 데이터 동봉), `tkzeng/Pangolin`. 초록 기준.
[^lin]: Nat Methods 2025-08. 저장소 `const-ae/linear_perturbation_prediction-Paper`. 초록·README 기준.
[^help]: Nat Med 2026-02. 저장소 `am-bean/HELPMed`. 초록·README 기준.
[^dom]: Nature 2025-01. 저장소 `lehner-lab/domainome`. 초록·README 기준.
[^loc2]: Nat Methods 2026-07. 저장소 `CellProfiling/seq2loc_benchmark`. 초록 기준.
[^vesm]: Nat Methods 2026-03. 저장소 `ntranoslab/vesm`. 초록·README 기준.
[^gwax]: Nat Genet 2024-11. 저장소 `qlu-lab/GSUB`, `qlu-lab/GNOVA-2.0`. 초록·README 기준.
[^pqtl]: Cell 2026-05. 저장소 `comp-med/scallop-ukbb-ma`. 초록 기준.
[^fm]: Nat Med 2026-07. 저장소 `i-kerrebijn/fibromyalgia_GWAS_meta-analysis`. 초록 기준.
[^phbc]: Nat Genet 2026-06. 저장소 `yjzhao1004/pleioh2g`, `mglev1n/ldscr`. 초록 기준.
[^endo]: Nat Genet 2026-04. 저장소 12개. 초록 기준.
[^gpn]: Nature 2026-09. 저장소 `songlab-cal/gpn`. 초록·README 기준.
[^evo]: Nature 2026-03. 저장소 `ArcInstitute/evo2`. 초록·README 기준.
[^tx]: Nat Med 2024-09. 저장소 `mims-harvard/TxGNN`. 초록·README 기준.
[^comp]: Nat Med 2026-07. 저장소 `mims-harvard/COMPASS`. 초록 기준.
[^p2p]: Nat Biotechnol 2026-02. 저장소 `Profluent-AI/Protein2PAM`. 초록 기준.
