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

## 4. 노트북 한계·클라우드·외장 GPU

[compute-options.md](compute-options.md)로 옮겼다 (2026-12-16).
