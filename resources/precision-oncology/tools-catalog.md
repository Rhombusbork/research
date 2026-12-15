# 정밀종양학 도구 목록

출처: Wolde·Bhardwaj·Pandey, *MedComm* 6:e70243 (2025)에 나온 도구 전부. 단계 번호는 논문 정리
([01 정리](../../bioinformatics/01_current_bioinformatic_tools_precision_oncology.md))와 같다.

**이 컴퓨터** 칸: ✅ `precision-oncology` 환경에 설치 · 🐍 `.venv`에 필요할 때 설치 · ⚠️ 설치는 되나 사람 전체 규모는 메모리 부족 ·
🌐 웹/API로 사용 · 💰 유료 · ❌ 이 컴퓨터에서 안 씀(Windows 전용·GPU 필요·무거운 설치). 메모리·가격 근거는 [requirements-and-costs.md](requirements-and-costs.md).

## 1. 전처리·품질관리

| 도구 | 하는 일 | 이 컴퓨터 | 연결 |
|---|---|---|---|
| FastQC | 리드 품질 보고서 | ✅ | https://www.bioinformatics.babraham.ac.uk/projects/fastqc/ |
| Trimmomatic | 저품질 끝·어댑터 자르기 | ✅ | https://github.com/usadellab/Trimmomatic |
| ComBat | 알려진 배치 효과 보정 (R `sva`) | ✅ | https://bioconductor.org/packages/sva/ |
| SVA | 숨은 잡음 요인 찾아 제거 (R `sva`) | ✅ | 위와 같음 |

## 2. 유전체

| 도구 | 하는 일 | 이 컴퓨터 | 연결 |
|---|---|---|---|
| GATK (HaplotypeCaller) | SNP·indel 검출 표준 | ✅ 작은 구간 / ⚠️ 전장 | https://gatk.broadinstitute.org |
| MuTect2 | 암-정상 비교로 체세포 변이만 | ✅ (GATK 안) | https://gatk.broadinstitute.org |
| VarScan | 민감한 변이 검출 | ✅ | https://github.com/dkoboldt/varscan |
| Strelka | 체세포 변이 검출 | ❌ (Python 2 의존) | https://github.com/Illumina/strelka |
| FreeBayes | 베이즈 방식 변이 검출 | ✅ | https://github.com/freebayes/freebayes |
| DeepVariant | 딥러닝 변이 검출 | ❌ (Docker 필요) / ⚠️ | https://github.com/google/deepvariant |
| ANNOVAR | 변이 주석 | ❌ (등록 후 학계 무료 다운로드) | https://annovar.openbioinformatics.org |
| SnpEff | 변이 주석 | ✅ | https://pcingola.github.io/SnpEff/ |
| CNVkit | 유전자 개수 변화(CNV) 검출 | ✅ | https://cnvkit.readthedocs.io |
| Control-FREEC | CNV 검출 | ✅ | https://boevalab.inf.ethz.ch/FREEC/ |
| FusionCatcher | 융합 유전자 검출 | ❌ (대용량 자료 필요) | https://github.com/ndaniel/fusioncatcher |
| STAR-Fusion | 융합 유전자 검출 | ⚠️ (STAR 기반) | https://github.com/STAR-Fusion/STAR-Fusion |

## 3. 전사체

| 도구 | 하는 일 | 이 컴퓨터 | 연결 |
|---|---|---|---|
| STAR | RNA 리드 정렬 | ✅ 작은 유전체 / ⚠️ 사람 | https://github.com/alexdobin/STAR |
| HISAT2 | RNA 리드 정렬 (메모리 적게) | ✅ | https://daehwankimlab.github.io/hisat2/ |
| HTSeq | 유전자별 리드 세기 | ✅ | https://htseq.readthedocs.io |
| Salmon | 정렬 없이 발현량 추정 | ✅ | https://combine-lab.github.io/salmon/ |
| Kallisto | 정렬 없이 발현량 추정 | ✅ | https://pachterlab.github.io/kallisto/ |
| DESeq2 | 차등발현 유전자 | ✅ | https://bioconductor.org/packages/DESeq2/ |
| edgeR | 차등발현 유전자 | ✅ | https://bioconductor.org/packages/edgeR/ |
| limma | 차등발현 (마이크로어레이·RNA-seq) | ✅ | https://bioconductor.org/packages/limma/ |
| Cell Ranger | 단일세포 원시자료 처리 (10x) | ❌ (등록 후 무료, 무거움) | https://www.10xgenomics.com/support/software/cell-ranger |
| Seurat | 단일세포 군집화 (R) | ✅ | https://satijalab.org/seurat/ |
| Scanpy | 단일세포 군집화 (Python) | 🐍 | https://scanpy.readthedocs.io |
| Monocle3 | 세포 변화 궤적 | ❌ (설치 까다로움) | https://cole-trapnell-lab.github.io/monocle3/ |
| CellBender | 주변 RNA 오염 제거 | ❌ (GPU 권장) | https://github.com/broadinstitute/CellBender |
| scVI | 딥러닝으로 결측 보정 | 🐍 | https://scvi-tools.org |
| Scissor | 단일세포-임상정보 연결 | ❌ (GitHub R 패키지) | https://github.com/sunduanchen/Scissor |
| miRDeep2 | miRNA 찾기 | ❌ | https://github.com/rajewsky-lab/mirdeep2 |
| Infernal | 비암호화 RNA 찾기 | ❌ | http://eddylab.org/infernal/ |

## 4. 단백체

| 도구 | 하는 일 | 이 컴퓨터 | 연결 |
|---|---|---|---|
| MaxQuant | 질량분석 단백질 식별·정량 | ❌ (등록 후 무료) | https://www.maxquant.org |
| Proteome Discoverer | 질량분석 처리 (Thermo) | 💰 | https://www.thermofisher.com/proteomediscoverer |
| MSFragger | 빠른 펩타이드 검색 | ❌ (학계 무료 라이선스) | https://msfragger.nesvilab.org |
| Skyline | 표적 정량 | ❌ (Windows 전용) | https://skyline.ms |
| OpenMS | 무료 공개 질량분석 도구 모음 | ❌ | https://openms.de |
| PeptideShaker | 검색 결과 해석 | ❌ | https://compomics.github.io/projects/peptide-shaker |
| DIA-NN | DIA 자료 처리 | ❌ | https://github.com/vdemichev/DiaNN |
| MS-DIAL | DIA·대사체 자료 처리 | ❌ (Windows 중심) | https://systemsomicslab.github.io/compms/msdial/main.html |
| DeepNovo | 딥러닝 펩타이드 서열 추론 | ❌ (GPU) | https://github.com/nh2tran/DeepNovo |
| Perseus | 단백체 통계 | ❌ (Windows) | https://maxquant.net/perseus/ |
| PhosphoSitePlus | 번역 후 변형 DB | 🌐 | https://www.phosphosite.org |
| STRING | 단백질 상호작용 네트워크 | 🌐 API | https://string-db.org |
| BioGRID | 상호작용 DB | 🌐 | https://thebiogrid.org |
| Cytoscape | 네트워크 그리기 (데스크톱) | ❌ (Windows에 설치) | https://cytoscape.org |
| AlphaFold | 단백질 구조 예측 | 🌐 DB·Server / ⚠️ 직접 실행 | https://alphafold.ebi.ac.uk · https://alphafoldserver.com |
| I-TASSER | 구조 예측 웹 서버 | 🌐 | https://zhanggroup.org/I-TASSER/ |
| PyMOL | 구조 시각화 | ❌ (데스크톱) | https://pymol.org |

## 5. 후성유전체

| 도구 | 하는 일 | 이 컴퓨터 | 연결 |
|---|---|---|---|
| Bismark | 바이설파이트 정렬·메틸화 판정 | ✅ | https://www.bioinformatics.babraham.ac.uk/projects/bismark/ |
| methylKit | 차등 메틸화 구간 | ✅ | https://bioconductor.org/packages/methylKit/ |
| DSS | 차등 메틸화 구간 | ✅ | https://bioconductor.org/packages/DSS/ |
| EpiDISH | 메틸화로 세포 구성 추정 | ✅ | https://bioconductor.org/packages/EpiDISH/ |
| MACS | ChIP/ATAC 피크 찾기 | ✅ (MACS3) | https://github.com/macs3-project/MACS |
| SICER | 넓은 신호 구간 찾기 | ❌ | https://github.com/zanglab/SICER2 |
| ChromHMM | 유전체 상태 분류 | ❌ (Java, 받아서 실행) | https://compbio.mit.edu/ChromHMM/ |

## 6. 대사체

| 도구 | 하는 일 | 이 컴퓨터 | 연결 |
|---|---|---|---|
| XCMS | 피크 찾기·정렬 (R) | ✅ | https://bioconductor.org/packages/xcms/ |
| MZmine | 피크 처리 (데스크톱) | ❌ | https://mzmine.github.io |
| MetaboAnalyst | 대사체 통계 웹 | 🌐 | https://www.metaboanalyst.ca |
| MetFrag | 분자 조각 예측으로 동정 | 🌐 | https://ipb-halle.github.io/MetFrag/ |
| GNPS | 질량분석 공유·비교 플랫폼 | 🌐 | https://gnps.ucsd.edu |
| KEGG | 경로 DB | 🌐 REST API | https://www.kegg.jp |
| HMDB | 사람 대사체 DB | 🌐 | https://hmdb.ca |
| Reactome | 경로 DB | 🌐 API | https://reactome.org |
| LipidSearch | 지질 분석 (Thermo) | 💰 | https://www.thermofisher.com |
| LipidBlast | 지질 스펙트럼 라이브러리 (MoNA) | 🌐 | https://mona.fiehnlab.ucdavis.edu |

## 7. 멀티오믹스 통합

| 도구 | 하는 일 | 이 컴퓨터 | 연결 |
|---|---|---|---|
| MOFA+ | 공통 변동 요인 | ✅ (R `MOFA2`) | https://biofam.github.io/MOFA2/ |
| mixOmics | 여러 층에서 변수 선택 | ✅ | http://mixomics.org |
| iCluster | 환자 아형 분류 | ❌ (iClusterPlus, 선택 설치) | https://bioconductor.org/packages/iClusterPlus/ |
| SNF | 유사도 네트워크 융합 | ✅ (`SNFtool`) | https://cran.r-project.org/package=SNFtool |
| Sangerbox 3 | 클릭형 통합 웹 | 🌐 | http://sangerbox.com |
| Galaxy | 클릭형 분석 웹 | 🌐 | https://usegalaxy.org |

## 8. 경로·네트워크

| 도구 | 하는 일 | 이 컴퓨터 | 연결 |
|---|---|---|---|
| GSEA | 유전자 집합 농축 분석 | 🌐 (Java 앱) | https://www.gsea-msigdb.org |
| DAVID | 농축 분석 웹 | 🌐 | https://davidbioinformatics.nih.gov (옛 주소 david.ncifcrf.gov는 응답 없음) |
| clusterProfiler | 농축 분석 (R) | ✅ | https://bioconductor.org/packages/clusterProfiler/ |
| Metascape | 농축 분석 웹 | 🌐 | https://metascape.org |
| IPA | 상용 경로 분석 (QIAGEN) | 💰 | https://www.qiagen.com/us/products/ingenuity-pathway-analysis/ |
| GeneMANIA | 공동발현으로 기능 예측 | 🌐 | https://genemania.org |

## 9. 선별 알고리즘·AI

| 도구 | 하는 일 | 이 컴퓨터 | 연결 |
|---|---|---|---|
| Lasso / Elastic Net | 벌점 회귀로 변수 선택 | ✅ (R `glmnet`) / 🐍 | https://glmnet.stanford.edu |
| scikit-learn | 랜덤 포레스트·SVM·k-means·PCA | 🐍 | https://scikit-learn.org |
| XGBoost | 부스팅 분류 | 🐍 | https://xgboost.readthedocs.io |
| t-SNE / UMAP | 차원 축소 시각화 | 🐍 | https://umap-learn.readthedocs.io |
| TensorFlow / Keras / PyTorch | 딥러닝 (CNN·GNN·전이학습) | 🐍 (CPU만) | https://pytorch.org |
| SHAP | 예측 설명 | 🐍 | https://github.com/shap/shap |
| LIME | 예측 설명 | 🐍 | https://github.com/marcotcr/lime |
| PandaOmics | AI 표적 발굴 (Insilico Medicine) | 💰 | https://pandaomics.com |

## 10. 검증

| 도구 | 하는 일 | 이 컴퓨터 | 연결 |
|---|---|---|---|
| survival / survminer | 카플란-마이어·콕스 모형 (R) | ✅ | https://cran.r-project.org/package=survminer |
| GEPIA2 | TCGA·GTEx 발현·생존 웹 | 🌐 | http://gepia2.cancer-pku.cn |
| TIMER2 | 면역세포 침윤 고려 생존 웹 | 🌐 | http://timer.cistrome.org |
| SurvExpress | 생존 검증 웹 | ⚠️ 2026-12-16 접속 안 됨 | http://bioinformatica.mty.itesm.mx:8080/Biomatec/SurvivaX.jsp |
| OncoLnc | 생존 검증 웹 | 🌐 | http://www.oncolnc.org |
| PrognoScan | 생존 검증 웹 | ⚠️ 2026-12-16 404 (폐쇄 가능성) | http://dna00.bio.kyutech.ac.jp/PrognoScan/ |
| TCGAbiolinks | TCGA 받기·분석 (R) | ✅ | https://bioconductor.org/packages/TCGAbiolinks/ |

## 11. 암 특화

| 도구 | 하는 일 | 이 컴퓨터 | 연결 |
|---|---|---|---|
| cBioPortal | 암 유전체·임상 탐색 | 🌐 API | https://www.cbioportal.org |
| OncoKB | 변이-치료제 지식 DB | 🌐 (API는 등록) | https://www.oncokb.org |
| GDSC | 세포주 약물 반응 | 🌐 | https://www.cancerrxgene.org |
| PRISM (DepMap) | 세포주 약물 반응 | 🌐 | https://depmap.org/repurposing/ |
| CellMiner | NCI-60 세포주 자료 | 🌐 | https://discover.nci.nih.gov/cellminer/ |
| PharmacoDB | 세포주 약물 반응 통합 | 🌐 | https://pharmacodb.ca |
| CIBERSORTx | 면역세포 구성 추정 | 🌐 (등록) | https://cibersortx.stanford.edu |
| xCell | 세포 구성 점수 (R) | ❌ (GitHub R 패키지) | https://github.com/dviraran/xCell |
| EPIC | 세포 구성 추정 (R) | ❌ (GitHub R 패키지) | https://github.com/GfellerLab/EPIC |

## 12. 공개 데이터베이스

| DB | 담긴 것 | 이 컴퓨터 | 연결 |
|---|---|---|---|
| TCGA (GDC) | 암 환자 유전체·전사체 | 🌐 API · R `TCGAbiolinks` | https://portal.gdc.cancer.gov |
| ICGC ARGO | 여러 집단 암 유전체 | 🌐 | https://platform.icgc-argo.org |
| COSMIC | 암 체세포 변이 | 🌐 (등록) | https://cancer.sanger.ac.uk/cosmic |
| GEO | 발현 실험 자료 | 🌐 API (E-utilities) | https://www.ncbi.nlm.nih.gov/geo/ |
| ArrayExpress | 발현 실험 자료 | 🌐 | https://www.ebi.ac.uk/biostudies/arrayexpress |
| PRIDE | 단백체 자료 | 🌐 API | https://www.ebi.ac.uk/pride/ |
| PeptideAtlas | 펩타이드 자료 | 🌐 | https://peptideatlas.org |
| MetaboLights | 대사체 자료 | 🌐 | https://www.ebi.ac.uk/metabolights/ |
| UCSC Xena | 여러 오믹스 함께 보기 | 🌐 | https://xenabrowser.net |
| dbGaP | 통제 등급 자료 신청 | 🌐 (기관 승인 필요) | https://www.ncbi.nlm.nih.gov/gap/ |

## 13. 클라우드·자료 수집

| 플랫폼 | 하는 일 | 이 컴퓨터 | 연결 |
|---|---|---|---|
| Galaxy | 클릭형 분석 (무료 공용 서버) | 🌐 | https://usegalaxy.org |
| DNAnexus | 클라우드 분석 플랫폼 | 💰 | https://www.dnanexus.com |
| Seven Bridges (Velsera) | 클라우드 분석 플랫폼 | 💰 | https://www.sevenbridges.com |
| AWS / Google Cloud | 대용량 계산 임대 | 💰 (사용량 과금) | https://aws.amazon.com · https://cloud.google.com |
| REDCap | 임상 자료 수집 (기관 설치) | ❌ | https://projectredcap.org |
| OpenClinica | 임상 자료 수집 | 💰 | https://www.openclinica.com |

## 링크 점검 (2026-12-16, curl 118개)

정상 103개. 차단·일시 오류(403·429·500·502)는 사이트가 자동 접속을 막은 것으로 보고 그대로 뒀다(GATK, HMDB, cBioPortal, Thermo, Cell Ranger, GSEA, Galaxy, OpenClinica).
응답 없음: MaxQuant·Perseus(시간 초과), SurvExpress. 404: PrognoScan. 410: GDSC(cancerrxgene.org, 자동 접속 거부로 추정 — 브라우저로 확인 필요). DAVID는 새 주소로 바꿨다.
