# 메모리 요구량과 가격

조사 2026-12-16, 웹 검색(standard). 근거가 약한 숫자는 그렇다고 적었다.
이 컴퓨터: WSL 메모리 7GB(Windows 본체 15GB의 약 절반), GPU 없음, 디스크 여유 908GB.

## 1. 무거운 도구 네 개 — 메모리

| 도구 | 사람 전체 규모에 필요한 것 | 근거 강도 | 이 컴퓨터 |
|---|---|---|---|
| **STAR** | 메모리 ≈ 유전체 크기 × 10바이트. 사람(약 30억 염기)이면 **약 30GB, 권장 32GB**[^star]. 참조 서열을 "toplevel" 파일로 주면 168GB까지 요구한 사례도 있어 "primary assembly" 파일을 써야 한다[^starb] | 프로토콜 논문 + 사용자 보고 | ❌ 사람. HISAT2로 대체하면 된다(메모리가 훨씬 적다 — 기억상, 미확인) |
| **GATK HaplotypeCaller (전장)** | 프로세스 하나당 Java 힙 **약 20GB**에서 2 스레드로 끝까지 돌았다[^gatk]. 바닥선은 4GB[^gatkm]. 브로드연구소 공식 전장 수치는 **못 찾았다** | HPC 벤치마크 | ⚠️ 염색체 하나·작은 구간만 |
| **DeepVariant** | CPU판: 30배 깊이 전장 하나가 96 vCPU 서버(AWS m5.24xlarge)에서 **약 5시간**[^dv]. GPU판(Parabricks): GPU 2장이면 CPU 메모리 **최소 100GB**[^dv]. 구글 공식 CPU 메모리 수치는 **못 찾았다** | NVIDIA 문서(오래된 수치 포함) | ❌ 전장. 작은 구간 예제만 |
| **AlphaFold 3** | GPU **A100 또는 H100 80GB 1장**(공식 지원), 메모리 **64GB 권장**, 디스크 **약 630GB~1TB**(유전체 DB)[^af3] | EBI 교육 자료·TACC 문서 | ❌. 대신 **AlphaFold Server**(웹, 비상업 무료)와 **AlphaFold DB**(이미 계산된 구조 2억여 개 — 기억상, 미확인)를 쓴다 |

**결론**: 네 개 모두 사람 전체 규모는 이 컴퓨터로 안 된다. Windows 본체가 15GB라 WSL 몫을 늘려도 STAR(32GB)·GATK(20GB+여유)에 못 미친다.
필요해지면 클라우드를 시간 단위로 빌리는 길이 있다(가격은 아래 §3 AWS/Google Cloud 줄).

## 2. 웹 서비스·데이터베이스 — 가격

| 이름 | 가격 | 근거 |
|---|---|---|
| GEPIA2 | 무료 | 등록 기록 "Free, Freely available"[^gepia] |
| cBioPortal | 무료 공개 포털, 소스 공개 | 기억상, 미확인 |
| DAVID | 무료 | 기억상, 미확인 |
| STRING | 무료. 자료는 **CC BY 4.0**(출처 표시하면 상업 이용도 가능). 단 일부 증거 파일은 별도 조건[^string] | NAR 2021 논문 |
| GNPS | 무료 | 기억상, 미확인 |
| TCGA (GDC) | 공개 등급 무료. 원시 서열 같은 **통제 등급은 dbGaP 승인** 필요 | 기억상, 미확인 |
| COSMIC | **학계 무료**(등록). 상업은 기관 규모·용도별 유료, 가격 비공개[^cosmic] | GenomeWeb 기사(오래됨) |
| GEO | 무료 | 기억상, 미확인 |
| KEGG | 웹·REST API는 학계 무료. **FTP 대량 다운로드는 유료 구독**(학계 기관만 가입)[^kegg]. 학계 연 2,000~5,000달러라는 수치는 제3자 추정이라 **미확인**. 상업은 별도 라이선스 | KEGG 공식 약관 + 제3자 |

## 3. 유료 서비스 — 가격

네 곳 모두 **공개 정가가 없다**. 견적을 받아야 한다. 아래는 기관이 공개한 실제 사례다.

| 이름 | 과금 방식 | 공개된 사례 |
|---|---|---|
| **IPA** (QIAGEN) | 좌석·모듈별 견적 | Cornell 사용자당 **연 1,500달러**, TU Dresden 그룹당 **연 3,500유로**(시간당 60유로), Iowa 좌석당 **연 약 32,000달러**(시간당 75달러로 재분배)[^ipa]. 기관 협상가라 개인 구매가와 다르다 |
| **Proteome Discoverer** (Thermo) | 견적. 기본 + 추가 모듈 따로. **60일 체험판** 있음[^pd] | 가격 없음 |
| **DNAnexus** | 계산·저장 사용량 과금 + 기관 계약[^cloud] | 단가 비공개 |
| **Seven Bridges** (Velsera) | 아래 클라우드 비용을 그대로 넘기고 + 기업 라이선스[^cloud] | 단가 비공개 |
| AWS / Google Cloud | 사용 시간 과금 | 예: GPU 4장 서버에서 DeepVariant 30배 전장 1회 **1.46~2.14달러**(NVIDIA Parabricks 벤치마크)[^dv] |

**학생이 쓸 길**: 소속 대학이 IPA 같은 기관 라이선스를 갖고 있는지 먼저 확인한다(`resources-jeju-univ.md`). 없으면 무료 대체 도구가 있다 —
IPA → clusterProfiler·Metascape·Reactome, Proteome Discoverer → MaxQuant·MSFragger, DNAnexus·Seven Bridges → Galaxy 공용 서버.

[^star]: Dobin & Gingeras 계열 STAR 프로토콜, PMC4631051 — "at least 10 x GenomeSize bytes … 32GB is recommended for human". https://pmc.ncbi.nlm.nih.gov/articles/PMC4631051
[^starb]: Biostars 질문 — toplevel 파일로 약 168GB 요구, primary assembly로 30~35GB. https://www.biostars.org/p/429839
[^gatk]: NIH HPC GATK 튜토리얼 5장 — "a minimum of 20GB memory is required … with 2 threads". https://hpc.nih.gov/training/gatk_tutorial/haplotype-caller.html
[^gatkm]: Minnesota Supercomputing Institute GATK 페이지. https://www-archive.msi.umn.edu/sw/gatk
[^dv]: NVIDIA Parabricks 문서 — DeepVariant 매뉴얼(CPU 5시간), 벤치마크 가이드(GPU 수별 최소 메모리, AWS 실행 비용). https://docs.nvidia.com/clara/parabricks/4.2.0/documentation/ToolDocs/man_deepvariant.html · https://docs.nvidia.com/clara/parabricks/latest/Tutorials/CloudGuides/BenchmarkingGuide.html
[^af3]: EMBL-EBI AlphaFold 3 교육 과정, TACC AlphaFold3 문서. https://www.ebi.ac.uk/training/online/courses/alphafold/alphafold-3-and-alphafold-server/using-the-alphafold-3-source-code · https://docs.tacc.utexas.edu/software/alphafold3/
[^gepia]: GEPIA2, Tang et al. 2019 *NAR* (PMID 31114875); 등록 기록 RRID:SCR_026154.
[^string]: Szklarczyk et al. 2021 *NAR* 49:D605 (PMID 33237311) — "freely available without restrictions, under CC BY 4.0". https://string-db.org/cgi/download.pl
[^cosmic]: GenomeWeb, "Qiagen takes over commercial sales of Sanger's COSMIC database". https://www.genomeweb.com/informatics/qiagen-takes-over-commercial-sales-sangers-cosmic-database
[^kegg]: KEGG 약관 — FTP는 구독자 전용, 상업 이용은 Pathway Solutions 라이선스. https://www.kegg.jp/kegg/legal.html · 제3자 가격 추정 https://apis.io/finops/kegg/overview/
[^ipa]: Cornell BRC https://biotech.cornell.edu/core-facilities-brc/services/software-licensing · TU Dresden https://genomecenter.tu-dresden.de/infohub/bioinformatics/ipa_instructions.html · Iowa https://humangenetics.medicine.uiowa.edu/node/286
[^pd]: Thermo 카탈로그 https://www.thermofisher.com/order/catalog/product/CSW0064774 · 3.2 릴리스 노트(60일 데모).
[^cloud]: Seven Bridges 가격 문서 https://docs.sevenbridges.com/docs/about-pricing · DNAnexus AWS Marketplace https://aws.amazon.com/marketplace/pp/prodview-qrnsj2jbqlt2k

## 4. 이 노트북으로 버티는 법 (2026-12-16 추가)

**노트북**: 삼성 Galaxy Book6 Pro. 메모리 2GB × 8개가 기판에 붙어 있고 최대 16GB라 **증설 불가**(Windows 하드웨어 조회). GPU는 Intel Arc B370 내장 — CUDA가 없어 NVIDIA 전용 도구(AlphaFold, Parabricks)는 못 쓴다.

| 방법 | 효과 | 한계 |
|---|---|---|
| WSL 몫 늘리기 (`C:\Users\user\.wslconfig`에 `memory=12GB`) | 7GB → 약 12GB | 32GB에는 못 미친다 |
| 스왑(디스크를 메모리처럼) | 안 죽고 끝까지 가게는 한다 | 메모리를 마구 읽는 도구(STAR 색인)는 수십 배 이상 느려진다 — 디스크가 메모리보다 훨씬 느리기 때문(추론) |
| 외장 GPU (썬더볼트 eGPU) | GPU 도구 가능 | AlphaFold 3는 메모리 64GB도 요구해 여전히 부족 |

**메모리를 시간으로 바꿀 수 있나 — 도구가 "쪼개서 처리"를 지원할 때만.**

| 도구 | 8GB로 | 근거 |
|---|---|---|
| STAR | `--genomeSAsparseD 2`나 `3`으로 색인을 성기게 만들면 메모리가 줄고 정렬이 느려진다. 사람에서 정확히 얼마나 주는지는 못 찾았다. 8GB까지 내려간다는 근거 없음 → **HISAT2로 대체**가 현실적 | STAR 매개변수 문서, 작성자 답변[^sparse] |
| GATK | 염색체·구간별로 쪼개 한 조각씩 돌리면 조각당 메모리가 작다. 시간은 조각 수만큼 늘어난다 | 직접 근거 없음 — 전체 20GB 힙(§1)과 GATK가 구간 지정 실행을 지원한다는 사실에서 추론 |
| DeepVariant | CPU판은 조각(shard) 수를 줄이면 돈다. 96 vCPU에서 5시간 → 12코어면 단순 비례로 **약 40시간** | §1 수치에서 비례 추론. Docker 필요 |
| AlphaFold 3 | **불가.** GPU가 전제 | §1 |

**컴퓨터 여러 대**: 일이 **독립 조각**(시료별, 염색체별)으로 나뉘면 대수에 거의 비례해 빨라진다. 그러나 **메모리는 합쳐지지 않는다** — 8GB 4대는 32GB 1대가 아니다. STAR 색인처럼 한 덩어리를 메모리에 다 올려야 하는 일은 대수를 늘려도 안 된다(추론: 이 도구들이 여러 컴퓨터 메모리를 묶는 방식을 지원하지 않는다).

**무료·저가 클라우드**

| 곳 | 사양 | 쓸 곳 |
|---|---|---|
| **Kaggle** (사용자 계정 있음) | 무료. 메모리 29GB·4코어, GPU 주 약 30시간, 세션 12시간, 저장 20GB — 2025 말 상향 보도, 공식 문서 미확인[^kaggle] | STAR 성긴 색인, GATK 염색체 단위, Scanpy. 저장 20GB가 사람 색인(약 30GB)보다 작은 점이 걸림 |
| **Galaxy** (usegalaxy.org) | 무료 공용 서버. FastQC·STAR·GATK·DESeq2를 웹에서 클릭으로 | 사람 전체 규모 정렬을 가장 쉽게 해 볼 곳 |
| Google Colab 무료 | 메모리 약 12GB(오래된 제3자 수치). 구글은 한도를 공개하지 않는다[^colab] | 작은 실습 |
| KISTI 국가슈퍼컴 | 개인 무료 계정은 못 찾았다. 연구실·과제 단위 배정이 보통[^kisti] | 교수님께 연구실 배정 문의 |
| AWS / Google Cloud | 시간 과금 | 큰 메모리가 꼭 필요할 때만 몇 시간 빌린다 |

[^sparse]: STAR 매개변수 문서 "bigger numbers decrease needed RAM at the cost of mapping speed reduction"; Biostars https://www.biostars.org/p/9527727 ; STAR 메일링 리스트 https://groups.google.com/g/rna-star/c/wsDlUdTTrrU/m/W983tAIqAQAJ
[^kaggle]: https://lilys.ai/en/notes/google-tpu-20251128/free-kaggle-gpu-29gb-4-cpu-update · https://gpuperhour.com/blog/free-cloud-gpus-and-credits
[^colab]: Colab FAQ https://research.google.com/colaboratory/faq.html
[^kisti]: 국가슈퍼컴퓨터 6호기 사용자 모집(2026) https://www.fnnews.com/news/202609081641263322 · KISTI 국가슈퍼컴퓨팅센터 https://www.ksc.re.kr
