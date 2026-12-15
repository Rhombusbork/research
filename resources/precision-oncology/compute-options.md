# 계산 자원 선택지 — 노트북·무료 자원·임대·외장 GPU

조사 2026-12-16, 웹 검색(standard). 가격은 대부분 제3자 집계라 결제 전에 공식 화면에서 다시 확인한다.
도구별 메모리 요구량은 [requirements-and-costs.md](requirements-and-costs.md) §1.

## 1. 이 노트북

삼성 Galaxy Book6 Pro. 메모리 2GB × 8개가 기판에 붙어 있고 최대 16GB라 **증설 불가**(Windows 하드웨어 조회).
GPU는 Intel Arc B370 내장 — CUDA가 없어 NVIDIA 전용 도구(AlphaFold, Parabricks, 대부분의 딥러닝 학습 코드)는 못 쓴다.

### WSL 몫 늘리기 — 설정 파일은 만들어 두었다

`C:\Users\user\.wslconfig` (2026-12-16 생성):

```ini
[wsl2]
memory=12GB     # 기본은 Windows 메모리의 절반(약 7GB)
swap=16GB       # 메모리가 모자라면 디스크를 대신 씀 (느림)
processors=12
```

**적용**: Windows PowerShell에서 `wsl --shutdown` → WSL을 다시 연다 → 리눅스에서 `free -g`로 `total`이 11~12인지 확인.
**주의**: 15GB 중 12GB를 WSL에 주면 Windows 쪽 브라우저·한글이 느려질 수 있다. 느리면 `memory=10GB`로 낮춘다. 되돌리려면 파일을 지우고 다시 `wsl --shutdown`.

### 메모리를 시간으로 바꿀 수 있나 — 도구가 "쪼개서 처리"를 지원할 때만

| 도구 | 8~12GB로 | 근거 |
|---|---|---|
| STAR | `--genomeSAsparseD 2`나 `3`으로 색인을 성기게 하면 메모리가 줄고 정렬이 느려진다. 사람에서 정확히 얼마나 주는지는 못 찾았다 → **HISAT2로 대체**가 현실적 | STAR 매개변수 문서, 작성자 답변[^sparse] |
| GATK | 염색체·구간별로 쪼개 한 조각씩 돌리면 조각당 메모리가 작다. 시간은 조각 수만큼 늘어난다 | 직접 근거 없음 — 전체 20GB 힙과 GATK의 구간 지정 실행 기능에서 추론 |
| DeepVariant | CPU판은 조각 수를 줄이면 돈다. 96 vCPU에서 5시간 → 12코어면 단순 비례로 **약 40시간** | 비례 추론. Docker 필요 |
| AlphaFold 3 | **불가.** GPU가 전제 | — |

스왑(디스크를 메모리처럼)은 "4배 느림"이 아니라 메모리를 마구 읽는 도구에서 수십 배 이상 느려진다 — 디스크가 메모리보다 훨씬 느리기 때문(추론).

**컴퓨터 여러 대**: 일이 **독립 조각**(시료별, 염색체별)으로 나뉘면 대수에 거의 비례해 빨라진다. 그러나 **메모리는 합쳐지지 않는다** — 8GB 4대는 32GB 1대가 아니다(추론: 이 도구들은 여러 컴퓨터의 메모리를 묶어 쓰지 않는다).

## 2. 무료 자원 — 제한은 있지만 돈이 안 든다

| 곳 | 받는 것 | 제한 | 쓸 곳 |
|---|---|---|---|
| **Galaxy** (usegalaxy.org) | 공용 서버에서 FastQC·STAR·GATK·DESeq2를 웹 클릭으로 | 저장 용량 한도, 대기열 | 사람 전체 규모 정렬을 **가장 쉽게** 해 볼 곳 |
| **Kaggle** (계정 있음) | 메모리 29GB·4코어, GPU 주 약 30시간 | 세션 12시간, 저장 20GB. 29GB는 2025 말 상향 보도이고 공식 문서 미확인[^kaggle] | STAR 성긴 색인, GATK 염색체 단위, GPU 딥러닝 실습 |
| **Azure for Students** | **100달러 크레딧, 카드 없이**, 12개월, 재학 중 매년 갱신 | 학교 이메일 인증, 수량 한정[^azure] | 64GB 서버를 수십~수백 시간 |
| **Google Cloud 체험** | 300달러 크레딧, 90일 | 신규 사용자 1회, 결제수단 등록 요구 문구가 출처마다 다름[^gcp] | 큰 메모리·GPU 단기 실험 |
| Google Colab 무료 | 메모리 약 12GB, GPU 가끔 | 한도 비공개·변동[^colab] | 작은 실습 |
| Oracle Cloud 상시 무료 | ARM 2코어·12GB (2026-06에 4코어·24GB에서 축소)[^oci] | ARM이라 bioconda 도구 일부가 없다(추론) | **쓸 이유 적음** — WSL 12GB와 비슷 |
| KISTI 국가슈퍼컴 | 연구실·과제 단위 배정 | 개인 무료 계정은 못 찾음[^kisti] | 교수님께 문의 |

## 3. 큰 메모리를 몇 시간 빌리기 — 구체 절차와 값

**기준 서버**: AWS `r7i.2xlarge` = 8 vCPU · **64GB**. 미국 동부 기준 **주문형 시간당 0.53달러, 스팟 약 0.20달러**(제3자 집계, 2026)[^aws].
스팟은 남는 서버를 싸게 빌리는 대신 AWS가 필요하면 회수한다(중단율 20% 이상 보고). 중간 저장이 되는 작업에만 쓴다.

| 일 | 걸리는 시간(추정) | 비용(스팟 기준) |
|---|---|---|
| STAR 사람 색인 만들기 | 약 1시간(제3자 안내 30~60분)[^star] | 약 0.2~0.5달러 |
| RNA-seq 시료 10개 정렬 | 수 시간 | 1~2달러 |
| GATK 전장 1명 | 하루 안쪽(모름 — 시료·설정에 따라 크게 다름) | 수 달러 |

**절차(한 번 익히면 반복)**
1. 계정: Azure for Students(카드 불필요) 또는 AWS·GCP 가입 → **예산 알림**을 먼저 건다(예: 10달러 넘으면 메일).
2. 서버 만들기: 메모리 64GB급 리눅스 서버 선택(AWS `r7i.2xlarge`, Azure `E8s` 계열, GCP `n2-highmem-8`). 디스크 200GB.
3. 접속: 노트북 WSL에서 `ssh`로 들어간다.
4. 설치: 이 폴더의 `environment.yml`을 복사해 `micromamba create` — 노트북과 같은 환경이 그대로 생긴다.
5. 실행 → 결과 파일을 노트북으로 내려받는다(`scp`).
6. **서버 삭제.** 꺼 두기만 하면 디스크 요금이 계속 나간다. 사고는 대부분 여기서 난다(추론).

## 4. 외장 GPU를 살까, GPU를 빌릴까

| 선택 | 처음 드는 돈 | 시간당 | 할 수 있는 것 |
|---|---|---|---|
| **외장 GPU 구매** | 케이스 약 220달러(AOOSTAR AG02, 중고가 비교) ~ 350달러(Razer Core X V2, 전원 별도)[^egpu] + RTX 5060 Ti 16GB 약 700~800달러(2026 메모리 가격 급등 후)[^gpu] = **약 950~1,150달러** | 0 (전기요금 제외) | GPU 메모리 16GB. AlphaFold 3(80GB 권장, 40GB로 설정 변경 시 일부)는 **못 돌린다**. 노트북 본체 메모리 16GB 한계도 그대로 |
| **GPU 임대 — RTX 4090** (24GB) | 0 | RunPod 공용 약 0.34달러, Vast.ai 중앙값 약 0.47달러[^rent] | 딥러닝 학습·추론 대부분 |
| **GPU 임대 — A100 80GB** | 0 | RunPod 공용 약 1.19~1.39달러, Vast.ai 0.4~1.5달러 변동[^rent] | AlphaFold 3 공식 지원 사양 |

**손익분기**: 외장 GPU 약 1,000달러 ÷ RTX 4090 임대 0.34달러 ≈ **약 2,900시간**. 하루 4시간씩 2년을 매일 써야 본전이다(추론, 위 가격 기준).
게다가 임대한 4090(24GB)이 사서 다는 5060 Ti(16GB)보다 크다. **구매는 연구가 GPU를 매일 쓰는 단계에 들어선 뒤에 판단**한다.
이 노트북의 썬더볼트 버전·외장 GPU 호환 여부는 확인하지 않았다(모름 — 삼성 사양표 확인 필요).

## 5. 가장 가성비 좋은 순서

1. **Galaxy** — 0원, 설치 없음. 표준 파이프라인(정렬·변이 검출·차등발현)은 여기서 끝난다.
2. **Kaggle** — 0원, 29GB·GPU. 코드로 직접 하고 싶을 때.
3. **Azure for Students 100달러** — 카드 없이 64GB 서버. 주문형 0.53달러로 환산하면 약 190시간분(AWS 가격으로 추산 — Azure 실제 단가는 미확인).
4. **AWS 스팟** — 64GB 시간당 약 0.2달러. 크레딧이 떨어진 뒤.
5. GPU가 필요하면 **RunPod·Vast.ai 시간 임대**. 외장 GPU 구매는 마지막.

## 6. GPU가 없으면 연구의 무엇이 막히나

사용자의 관심 축(약물유전체, 정량약리, 인과추론, 유전체 AI 도구 — `research-goals.md`)으로 나눈다. 전부 추론이다 — 근거는 각 도구가 GPU를 요구하는지에 대한 위 사실들.

| 막힘 정도 | 일 | 이유 |
|---|---|---|
| **안 막힘** | 통계·회귀·생존분석, 약동학 모형, 인과추론(멘델 무작위화 포함), 약물유전자 표 작업, 차등발현·농축 분석, 공개 DB 조회 | CPU 계산이다. 현재 진행 중인 연구 3개(iei, prior-research, pgx-reporting)도 여기 속한다(추론 — 각 보고서의 실행 방식에서) |
| **우회 가능** | 단백질 구조, 변이 효과 점수 | AlphaFold DB·AlphaMissense처럼 **이미 계산해 공개한 결과**를 내려받아 쓰면 GPU가 필요 없다 |
| **느려짐** | 단백질 언어모델로 변이 수천 개 점수 매기기, DeepVariant | CPU로도 되지만 몇 배~수십 배 느리다(추론) |
| **막힘** | 새 단백질·복합체 구조를 직접 예측(AlphaFold 3), 딥러닝 모델 학습·미세조정, 큰 단일세포 딥러닝(scVI 대규모), 병리 이미지 CNN | GPU 메모리 수십 GB가 전제. 이때는 §4의 시간 임대 |

요약하면, 지금 하는 연구는 GPU 없이 된다. GPU는 **"AI 모델을 직접 만들거나 고치는"** 방향으로 갈 때 필요해지고, 그 시점에도 구매보다 임대가 싸다.

[^sparse]: STAR 매개변수 문서 "bigger numbers decrease needed RAM at the cost of mapping speed reduction"; https://www.biostars.org/p/9527727 ; https://groups.google.com/g/rna-star/c/wsDlUdTTrrU/m/W983tAIqAQAJ
[^kaggle]: https://lilys.ai/en/notes/google-tpu-20251128/free-kaggle-gpu-29gb-4-cpu-update · https://gpuperhour.com/blog/free-cloud-gpus-and-credits
[^azure]: Microsoft Azure for Students https://azure.microsoft.com/en-us/free/students/ · 약관 https://azure.microsoft.com/en-us/offers/ms-azr-0170p/
[^gcp]: Google Cloud 무료 체험 https://docs.cloud.google.com/free · FAQ https://cloud.google.com/signup-faqs
[^colab]: https://research.google.com/colaboratory/faq.html
[^oci]: InfoQ 2026-07 https://infoq.com/news/2026/07/oracle-cloud-free-tier-limits/ · Oracle 문서 https://docs.oracle.com/iaas/Content/FreeTier/resourceref.htm
[^kisti]: https://www.fnnews.com/news/202609081641263322 · https://www.ksc.re.kr
[^aws]: Vantage https://instances.vantage.sh/aws/ec2/r7i.2xlarge · Holori https://calculator.holori.com/aws/ec2/r7i.2xlarge/us-east-1
[^star]: rustar-aligner 안내(STAR와 같은 색인 형식) https://scverse.org/rustar-aligner/guides/genome-index/
[^egpu]: Tom's Hardware(Razer Core X V2, 전원 없음) https://www.tomshardware.com/pc-components/gpus/razer-unveils-core-x-v2-egpu-enclosure-with-tb5-bandwidth-costs-usd400-but-no-longer-has-a-power-supply-and-i-o-expansion-requires-a-separate-thunderbolt-5-dock · TweakTown 350달러 https://www.tweaktown.com/news/108032/razers-new-core-x-v2-external-thunderbolt-5-gpu-enclosure-now-available-costs-dollars350/index.html · AG02 비교 https://tech-insider.org/onexgpu-vs-deg1-vs-aoostar-ag02-2026/
[^gpu]: TweakTown 2026-08(중앙값 804.99달러) https://www.tweaktown.com/news/113088/geforce-rtx-5060-ti-16gb-pricing-hits-800-in-the-us-as-memory-crisis-takes-hold/index.html · TechSpot 2026 중반 https://techspot.com/article/3152-gpu-pricing-mid-2026
[^rent]: RunPod 가격 https://www.runpod.io/gpu-cloud/pricing · Vast.ai https://vast.ai/blog/how-much-does-it-cost-to-rent-a-gpu-in-the-cloud · 비교 https://www.spheron.network/blog/gpu-cloud-pricing-comparison-runpod-vs-vastai-2026/
