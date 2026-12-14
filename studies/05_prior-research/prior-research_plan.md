# 선행연구 탐색 — 좋은 논문이 실제로 쓴 GitHub 저장소 수집 계획

- 작성 2026-12-13 · 개정 2026-12-13(우선 기준·1단계 추가) · 브랜치 `study/prior-research` · 진행 상태는 [prior-research_report.md](prior-research_report.md)
- 쓰는 법: **"선행연구 탐색 1단계"** → 세 기준 교집합. 이후 **"선행연구 탐색 2단계 N회차: <분야>"** → 분야별 상세.
- **실행 방식: 수집은 전부 코드가 GitHub Actions에서 돈다.** 결과는 파일에 쌓고 5분마다 커밋한다. Claude는 코드를 쓰고, 끝난 뒤 요약 파일만 읽는다(§6).
- 상태: **계획만 있다. 코드는 아직 없다**(§10 구현 순서).

## 0. 목적

**내가 처음부터 끝까지 다시 돌릴 수 있는, 최상위 학술지의 최근 연구 코드**를 찾고, 이어서 분야별로 넓힌다. 쓰임은 셋이다.
① 재현하며 배울 본보기를 고른다. ② 내 분석의 바탕 도구를 고른다. ③ 주제를 고르기 전, 같은 일을 이미 코드로 한 사람이 있는지 본다([prior-art-first.md](../../prior-art-first.md)의 코드판).

## 1. 우선 기준 — 순서가 곧 가중치

> 2026-12-14: 현재 목표와 포함·제외 기준은 [prior-research_target.md](prior-research_target.md)로 옮겼다. 아래 §1~2는 1단계 수집 당시 기준이다.

사용자 지정(2026-12-13). 앞 기준이 뒤 기준보다 항상 우선한다(사전식 정렬).

| 순위 | 기준 | 1단계 문턱 | 측정 |
|---|---|---|---|
| ① | **완전 재현 가능** | 재현 등급 R3 이상(§2) | 코드 자동 점검 + 표본 시험 재현 |
| ② | 높은 학술지 | 1등급 게재처(§3) | 게재처 목록 대조 |
| ③ | 최근 | 2023-12-13 이후 출판(3년 이내) | 출판일 |

논문의 기여는 셋 중 하나여야 한다. **A 생물정보학 방법·도구 기여**(새 알고리즘·파이프라인), **B 모델 혁신**(새 구조·학습 방식), **C 모델을 써서 의미 있는 생물·임상 결과**(실험·외부 코호트 검증이 붙은 발견).
기여 유형은 순위에 넣지 않고 꼬리표로 둔다. 셋 다 아닌 것(자료 공개만 하는 논문, 리뷰)은 뺀다.

## 2. 재현 등급 — "완전 재현 가능"을 재는 법

**재현 = 논문의 핵심 수치 하나 이상 또는 주요 그림 하나를, 공개된 것만으로 내 환경에서 다시 만들어 낸다.** 공개된 학습 가중치에서 시작하는 것은 허용한다(재학습까지 요구하면 모델 논문 거의 전부가 빠진다 — 추론).

| 등급 | 조건 | 판정 방법 |
|---|---|---|
| R4 재현 확인 | 실제로 돌려 논문 수치·그림과 맞음(허용 오차는 시험 전에 적어 둔다) | 시험 재현(§7 S7) |
| R3 재현 가능 | 아래 다섯을 **모두** 충족 | 자동 점검 + 표본 판독 |
| R2 부분 | 코드·환경은 있으나 자료가 통제 접근이거나 자원이 "불가" 또는 경계 | 자동 점검 |
| R1 코드만 | 코드는 있으나 환경·자료·실행 안내가 빠짐 | 자동 점검 |
| R0 없음 | 코드 없음, "요청 시 제공", 빈 저장소 | 자동 점검 |

**R3의 다섯 조건**

1. **코드 공개**: 저장소가 살아 있고, 논문 결과를 낸 코드가 들어 있다(README만 있는 저장소 제외).
2. **자료 공개**: 입력 자료가 공개 저장소(GEO, SRA, ENA, Zenodo, figshare, PDB, UniProt, gnomAD 등)에 있다. dbGaP·EGA·UK Biobank처럼 신청이 필요한 자료, "요청 시 제공"은 탈락.
3. **환경 고정**: conda/renv 잠금 파일, `requirements.txt`(버전 고정), Dockerfile·컨테이너, Nextflow/Snakemake 중 하나 이상.
4. **실행 안내**: 결과·그림을 다시 만드는 명령이나 노트북이 README에 있다("reproduce", "figure", "run" 등). 예제·중간 산출물 제공이면 가점.
5. **개인이 우회해서라도 닿는 자원 안**: 아래 "가능" 중 하나로 핵심 결과까지 갈 수 있다(사용자 지정, 2026-12-13).

| 판정 | 자원 | 예 |
|---|---|---|
| 가능 | E1 내 PC 그대로 | CPU 12코어, RAM 7 GB(WSL 할당), 디스크 여유 910 GB, GPU 없음 — 2026-12-13 `nproc`·`free -g`·`df -h` 실측, `nvidia-smi` 없음 |
| 가능 | E2 내 PC에서 오래 | 며칠 걸리는 CPU 계산, WSL 메모리 할당 늘리기 |
| 가능 | E3 조금 더 좋은 개인 장비 수준 | RAM 32~64 GB, 소비자용 GPU 한 장 |
| 가능 | E4 무료 러너·무료 GPU | Actions 표준 러너(사양 미확인), Colab 등(조건 미확인) |
| 가능 | E5 돈을 조금 내는 클라우드 GPU | 시간당 대여 GPU 한두 장으로 수 시간~수일. **실제로 빌릴 때는 먼저 묻는다**(유료 서비스) |
| 불가 | 슈퍼컴퓨터·대규모 클러스터 | 수십~수백 GPU, 다중 노드 |
| 불가 | 엄청난 학습량 | 기초모델을 처음부터 학습(수천 GPU-일 규모) |
| 불가 | 기업 규모 토큰 사용 | 상용 LLM 수십억 토큰급 호출이 결과의 핵심인 연구 |
| 불가 | 고난도·고비용 실험 | 재현 대상 결론이 습식 실험·임상시험·동물실험에만 서 있음 |

- 재현 대상은 **계산 결과**다. 논문이 실험 검증을 함께 했더라도, 계산 부분의 핵심 수치를 공개 자료로 다시 낼 수 있으면 가능으로 본다.
- 판정은 논문·README가 밝힌 자원(GPU 종류·수, 학습 시간, 토큰·API 비용)으로 한다. 안 밝혔으면 "미상"으로 두고 S7 시험 재현에서 정한다.
- 가능/불가 사이 경계(예: GPU 8장 수일)는 E5 비용 추정을 적고 R2로 둔다. 비용 문턱은 1단계 첫 결과의 분포를 보고 사용자와 정한다.
- R3 자동 점검은 오탐이 있다. **R3 판정 상위 후보는 반드시 S7 시험 재현으로 R4를 확인**하고, R3→R4 전환율을 보고한다. 이 전환율이 자동 점검의 정확도다.

## 3. 게재처 등급

| 등급 | 게재처 | 쓰는 곳 |
|---|---|---|
| 1등급 | Nature, Science, Cell, Nature Methods, Nature Biotechnology, Nature Genetics, Nature Medicine, NEJM, Lancet | 1단계 문턱 |
| 2등급 | Nature Communications, Nature Machine Intelligence, Cell Genomics, Cell Systems, Genome Biology, Genome Research, AJHG, Science Advances, PNAS, Clinical Pharmacology & Therapeutics, NeurIPS·ICML·ICLR 본 트랙 | 2단계, 1단계 결과가 적을 때 |
| 분야 상위 | 분야 정의 파일(§6)에 분야별로 추가 | 2단계 |

목록은 근거 없이 정한 기본값이다. 1단계 결과의 게재처 분포를 보고 고친다.

## 4. 두 단계

| 단계 | 대상 | 문턱 | 결과 |
|---|---|---|---|
| **1단계 교집합** | 분야 구분 없이 생명과학·의약 전체 | R3 이상 + 1등급 + 3년 이내, 기여 A/B/C | `prior-research_top.md`: 통과 논문 전부 + R4 확인 상위 10편 |
| **2단계 분야별** | F1~F10(§5) 한 회차에 하나 | 문턱 완화: R2 이상 + 2등급 이상 또는 분야 상위, 연도 제한 없음 | 분야별 전체 목록 + 대표 10~20개 |

- 1단계를 먼저 끝낸다. 1단계 통과 논문은 2단계 해당 분야 대표 목록에 자동으로 들어간다.
- 2단계 정렬도 §1의 순서(재현 → 학술지 → 최근)를 따른다. 독립 재사용(아래 G3)은 같은 순위 안에서 가르는 데만 쓴다.
- **G3 독립 재사용**: 개발팀 밖 논문이 그 저장소를 실제로 씀. [출판 근거 평가 절차](../../resources/ai-genomics-tools/tools-detailed.md#출판-근거-평가-절차) E5로 잰다. 3년 이내 논문은 재사용이 쌓이기 전이라 1단계에서는 재지 않는다.

**단위는 (논문, 저장소, 관계) 쌍이다.** 관계는 셋이다. 동반(논문이 자기 결과를 낸 코드, Code availability 절), 사용(분석에 쓴 남의 도구, Methods 절), 언급(인용만 — 기록만 하고 세지 않는다).
**1단계는 동반 코드만 본다.** 재현 대상은 그 논문의 결과이기 때문이다.

## 5. 분야와 순서 (2단계)

관심 분야(CLAUDE.md) 순서로 돈다. 시드는 **기억상 이름이며 미확인**이다. 수집 결과로 확인되기 전에는 세지 않는다.

| # | 분야 | 하위 | 기억상 시드(미확인) |
|---|---|---|---|
| F1 | 약물유전체(PGx) | star allele 호출, PGx 해석·보고, CPIC 구현 | PharmCAT, Aldy, StellarPGx, Cyrius, PyPGx |
| F2 | 정량약리 | popPK/PD, PBPK, QSP, 모형 기반 신약개발 | nlmixr2, mrgsolve, OSP Suite(PK-Sim) |
| F3 | 인과추론·약물역학 | 표적시험 모사, 관찰자료 인과효과, 실사용 자료 | OHDSI HADES, DoWhy, EconML, tmle |
| F4 | 통계유전 | GWAS, MR, coloc, 미세매핑, PRS | TwoSampleMR, coloc, SuSiE, LDSC, REGENIE |
| F5 | 유전체 AI | 변이 효과 예측, 서열→기능 모형, 단백질 언어모형 | AlphaMissense, ESM, SpliceAI, Enformer |
| F6 | 단일세포·공간 | 전처리, 통합, 세포 유형 | Scanpy, Seurat, scvi-tools |
| F7 | 단백질 구조·설계 | 구조 예측, 설계 | AlphaFold, ColabFold, RFdiffusion |
| F8 | 약물발견 ML | 물성·활성 예측, 화학정보학 | Chemprop, RDKit, TDC |
| F9 | 임상 예측·의료 LLM | EHR 모형, 임상 NLP | — |
| F10 | 재현성 인프라 | 워크플로, 환경 | nf-core, Snakemake |

- 여러 분야에 걸치는 저장소는 **주 분야 하나 + 태그**로 기록한다.
- TwoSampleMR·coloc·Scanpy·nf-core는 이미 [tools-detailed.md](../../resources/ai-genomics-tools/tools-detailed.md)에서 E1~E7을 쟀다. 다시 재지 않고 링크한다.

## 6. 수집 경로 — 들어가는 문

### 1단계: 게재처에서 출발해 코드로 간다

1단계는 검색어가 아니라 **게재처 목록에서 출발**한다. 1등급 9개 학술지의 3년 치 논문 전부를 먼저 세고, 거기서 코드를 찾는다. 검색어에서 출발하면 검색어에 안 걸린 논문이 빠지기 때문이다.

| 순서 | 할 일 | 출처 |
|---|---|---|
| P1 목록 | 1등급 학술지 × 2023-12-13 이후 × 연구 논문(article)만 전부 | OpenAlex `primary_location.source.id` + `publication_date` + `type` |
| P2 분야 거르기 | 생명과학·의약 주제만 남김 | OpenAlex topics/concepts. 경계 사례는 남긴다(재현율 우선) |
| P3 코드 찾기 | 논문마다 코드 주소를 네 길로 찾는다 | ① Europe PMC 전문(OA)의 Code availability 절 ② Zenodo API에서 그 논문 DOI를 `related_identifiers`로 가진 레코드 → GitHub 원본 ③ GitHub 검색에서 README·`CITATION.cff`에 그 DOI ④ Code Ocean 캡슐 |
| P4 자료 찾기 | Data availability 절에서 접근 유형 분류: 공개 저장소 / 통제 접근 / 요청 시 / 없음 | Europe PMC 전문, 없으면 출판사 공개 페이지 |
| P5 재현 점검 | §2 R3 다섯 조건을 저장소 파일 목록·README로 자동 점검 | GitHub API(트리, README), 자원은 논문·README의 GPU·메모리·학습 시간·토큰 비용 언급 |
| P6 기여 분류 | A/B/C/제외 | 제목·초록 규칙 분류 + 통과 후보는 Claude가 초록 판독 |
| P7 시험 재현 | R3 상위 후보부터 R4 확인(§7 S7) | Actions 러너 또는 내 PC |

Springer Nature는 영구 식별자(Zenodo·Code Ocean)를 요구하고 GitHub 링크만으로는 부족하다고 명시한다[^sn]. 그래서 P3의 ②(Zenodo 역추적)가 1등급 중 Nature 계열의 주 경로다. 비OA 논문은 ①이 안 되므로 ②③④로 메운다.

### 2단계: 분야별 다섯 문

검색엔진 하나는 같은 상위 결과만 돈다. **한 회차에 문을 둘 이상** 쓴다(D1 + D2~D5 중 하나 이상).

| 문 | 방법 | 이 문으로만 잡히는 것 | 한계 |
|---|---|---|---|
| D1 논문 전문 → 저장소 | Europe PMC 분야 검색식 + 코드 주소, 피인용순 상위 N편과 최근 24개월 N편의 전문에서 추출 | 생의학 논문의 동반·사용 코드, 절 위치 | OA 전문만. arXiv 계열 거의 없음 |
| D2 소프트웨어 언급 데이터셋 | CZ Software Mentions: 2022판 PMC-OA 240만 편·고유 언급 112만[^czs], 2024 확장판 bioRxiv·medRxiv·Europe PMC + GitHub 메타데이터[^czs24] | "사용" 관계를 대량으로 | 2024년 이후 논문 없음. 연결은 부분적 |
| D3 ML 논문 ↔ 코드 | Papers with Code 아카이브(2025-07 서비스 종료, HF `pwc-archive`에 보존)[^pwc], Hugging Face 논문 API | Europe PMC 사각지대인 CS·ML 논문 | 아카이브는 2025-07에서 멈춤 |
| D4 저장소 → 논문 | GitHub 검색(topic, `CITATION.cff`·README의 DOI), Zenodo GitHub 연동 DOI, Bioconductor·CRAN·PyPI·bioconda 인용 정보 | 본문에 URL이 없는 동반 코드 | 별 수 편향 |
| D5 큐레이션·기관 | awesome 목록 교차, 기관 조직(OHDSI, Open Systems Pharmacology, nf-core, scverse, PharmGKB/ClinPGx) | 공동체 표준 도구 | 목록 편집자 편향 |

코드 주소 패턴은 두 단계 모두 `github.com`, `gitlab.com`, `bitbucket.org`, `zenodo.org`·`10.5281/zenodo`, `codeocean.com`.

## 7. 실행 구조 — GitHub Actions

**원칙: 수집·측정은 러너의 코드가 한다. Claude는 대화 중에 API를 부르거나 논문 전문을 읽지 않는다.**
Claude 토큰은 코드 작성, 분야 정의 파일 작성, 끝난 뒤 `summary.md`와 판독 표본 읽기에만 쓴다.

### 파일

| 파일 | 역할 |
|---|---|
| `.github/workflows/prior-research-collect.yml` | 러너에서 수집기를 돌리고 5분마다 결과를 커밋·푸시 |
| `work/scripts/collect.py` | 단계 실행기. `--job top` (1단계) 또는 `--job field --field pgx` (2단계). 로컬에서도 같은 명령 |
| `work/scripts/stages/` | 단계별 코드(아래 표) |
| `work/fields/top.yaml`, `work/fields/<분야>.yaml` | 1단계: 게재처 목록·날짜·R3 조건·자원 규칙. 2단계: 검색식, 게재처, 상한, 쓸 문 |
| `work/queue/<작업>.run` | 실행 요청 표지. 이 파일을 푸시하면 실행된다 |
| `work/results/<작업>/` | 산출 TSV, `state.json`, `progress.md`, `summary.md` |

### 단계 (각 단계는 앞 단계 파일만 읽고, 다시 돌려도 같은 결과)

| 단계 | 하는 일 | 산출 |
|---|---|---|
| S1 목록·검색 | 1단계: P1·P2. 2단계: 문별 검색. 페이지 커서를 state에 저장 | `papers.tsv` |
| S2 코드·자료 찾기 | 1단계: P3·P4. 2단계: 전문에서 코드 주소·절 위치·앞뒤 문장(300자 이내). **전문 자체는 러너 임시 폴더에만 두고 커밋하지 않는다** | `links.tsv`, `data_access.tsv` |
| S3 저장소 점검 | 주소 정규화(소문자, `.git` 제거, 리다이렉트·포크·Zenodo 해소), GitHub API로 기록 필드와 R3 조건 1·3·4·5 자동 점검 | `repos.tsv` |
| S4 논문 지표 | OpenAlex 피인용·`citation_normalized_percentile`, 게재처 등급 | `papers.tsv` 열 추가 |
| S5 판정 | 재현 등급, 관계(동반/사용/언급), §1 사전식 정렬. 판독용 무작위 표본 20개 | `ranked.tsv`, `review_sample.tsv` |
| S6 요약 | 건수 깔때기(P1→P7 각 단계 남은 수), 등급 분포, 상위 30, 실패 목록, ID 중복 수 | `summary.md` |
| S7 시험 재현 | 후보 하나씩: 저장소 받기 → 환경 구성 → 안내된 명령 실행 → 지정 수치·그림 비교. 시간 상한 후보당 2시간. 실패하면 어디서 막혔는지(환경/자료/코드/계산) 기록 | `repro/<repo>.md`, `repro.tsv` |

S7은 남의 코드를 실행한다. 러너 안에서만 돌리고, 저장소 쓰기 권한(`contents: write`)은 S7 작업에서 빼고 결과만 별도 작업이 커밋한다. 내 PC에서 돌릴 때는 컨테이너 안에서 돌린다.

### 끊겨도 이어지게 — 체크포인트

- 처리 단위(논문 1편, 저장소 1개)마다 결과를 TSV에 **덧붙인다**. 처리한 ID는 `state.json`의 완료 목록에 넣는다.
- **5분마다**(`CHECKPOINT_SEC=300`): 파일 flush → `state.json`·`progress.md` 갱신 → 그 작업 결과 폴더만 경로 지정 커밋 → `pull --rebase` → push, 3회 재시도. 메시지 `ckpt(prior-research/<작업>): S3 812/1738`.
- 다시 시작하면 `state.json`을 읽고 완료 목록을 건너뛴다. **끊겨도 잃는 것은 최대 5분 치다.**
- GitHub 호스트 러너는 작업 하나가 6시간을 넘으면 강제 종료된다[^lim]. `timeout-minutes: 350`으로 두고, 스크립트는 시작 후 340분에 스스로 멈춰 마지막 체크포인트를 쓰고 `state.json`에 `unfinished`를 남긴다.
- `concurrency: prior-research-<작업>`(취소 없음)로 같은 작업 실행 둘이 state를 덮어쓰지 않게 한다.

### 실행 방법

- **시작**: `work/queue/<작업>.run`을 커밋·푸시한다. 워크플로는 `push` 트리거(이 경로만)로 `study/prior-research` 브랜치에서 돈다.
- `schedule`(cron)은 쓰지 않는다. 스케줄 실행은 기본 브랜치(main)에서만 돌고[^ev], 이 저장소는 main에 병합하지 않는다([docs/commits.md](../../docs/commits.md) 6).
- 체크포인트 푸시는 새 실행을 만들지 않는다. `GITHUB_TOKEN`이 만든 이벤트는 워크플로를 다시 부르지 않기 때문이다(예외는 `workflow_dispatch`·`repository_dispatch`)[^tok].
- **이어 돌리기**: `unfinished`로 끝나면 `gh workflow run --ref study/prior-research`로 자기를 다시 부른다. main에 없는 워크플로에서 되는지는 **확인 안 했다**(기억상 기본 브랜치 등록이 필요, 미확인). 안 되면 queue 파일을 다시 푸시한다. §10 시험 실행에서 확인한다.
- **진행 확인**: `git pull` 후 `progress.md` 한 파일만 본다.
- **실패**: 한 경로가 실패해도 나머지는 계속하고, 실패는 `progress.md`에 남긴 뒤 실행을 실패로 끝낸다 → GitHub가 저장소 주인에게 메일을 보낸다.
- **로컬 대체**: 같은 `collect.py`를 로컬에서 `--no-push`로 돌린다.

### 지킬 것

- 커밋하지 않는 것: 논문 전문, 대용량 자료([docs/commits.md](../../docs/commits.md) 5). 대용량 자료는 러너에서 받아 `actions/cache`에 둔다.
- 저장소는 공개(PUBLIC, 2026-12-13 `gh repo view` 확인)다. 공개 저장소의 표준 러너가 무료라는 것은 기억상이며 미확인이다. 유료가 되는 설정이면 먼저 묻는다.
- API 요청에 사용자 이메일·이름을 넣지 않는다(일반 User-Agent). GitHub API는 `GITHUB_TOKEN`, Europe PMC·OpenAlex는 요청 간격을 둔다.
- 로컬 세션은 커밋 전에 `git pull --rebase`한다. 러너는 `work/results/<작업>/`만 건드린다.

## 8. 절차

### 1단계 (한 번)

| 단계 | 누가 | 할 일 |
|---|---|---|
| T0 정의 | Claude | `fields/top.yaml`: 1등급 목록의 OpenAlex source ID, 날짜, R3 조건, 자원 가능/불가 규칙, 재현 허용 오차 원칙 |
| T1 실행 | 코드 | queue 푸시 → S1~S6 |
| T2 판독 | Claude | `summary.md` 깔때기와 표본 20개만 읽는다. R3 자동 점검과 기여 분류가 맞는지 재고, 틀리면 규칙을 고쳐 S3·S5만 다시 돌린다 |
| T3 시험 재현 | 코드 + Claude | §1 순서 상위 후보부터 S7. 후보마다 재현할 수치·그림과 허용 오차를 **먼저** 적는다. 10편이 R4가 될 때까지, 또는 R3 후보가 끝날 때까지 |
| T4 기록 | Claude | `prior-research_top.md`, report 갱신, 커밋 |

**완료 조건**: 깔때기 단계별 수, R3→R4 전환율, R4 논문마다 재현한 수치와 차이, 탈락 사유 분포(자료 통제/자원 불가/환경 없음/코드 없음).
**통과 논문이 너무 적으면**(10편 미만) 문턱을 하나씩 푼다. 순서는 §1의 역순: 먼저 날짜(5년), 다음 게재처(2등급). 재현은 풀지 않는다.

### 2단계 (분야마다)

| 단계 | 누가 | 할 일 |
|---|---|---|
| R0 분야 정의 | Claude | `fields/<분야>.yaml`: 범위, 분야 상위 게재처, 검색식 2~3개(동의어 포함), 상한(피인용 상위 200 + 최근 24개월 100), 쓸 문 |
| R1 실행 | 코드 | queue 푸시 → S1~S6 |
| R2 판독 | Claude | `summary.md`와 표본 20개만 읽고 판정 규칙 정확도를 잰다 |
| R3 대표 선정 | Claude | §1 순서로 10~20개, 선정 이유 한 줄씩. 상위 3개는 S7 시험 재현 |
| R4 기록 | Claude | report 갱신, 결과 폴더 README, 커밋 |

**완료 조건**: 문 둘 이상 사용, 판정 규칙 정확도 측정, 대표마다 선정 이유와 재현 등급, 사라진 저장소 비율.

## 9. 기록 형식과 함정

`work/results/<작업>/` 아래: `ledger.tsv`(시각, 경로, 검색식, 건수, 남긴 수), `papers.tsv`(doi, 연도, 게재처·등급, 피인용, 기여 유형), `links.tsv`, `data_access.tsv`(자료 접근 유형, 저장소·번호), `repos.tsv`(상태, R3 조건 1~5 각각의 판정과 근거 파일, 라이선스, 영구 식별자, 확인일), `ranked.tsv`, `repro.tsv`(후보, 목표 수치, 얻은 값, 차이, 걸린 시간, 막힌 곳), `state.json`.
분야가 둘 이상 끝나면 `prior-research_catalog.md`로 합친다.

1. **자원 표기 누락.** GPU·학습 시간·토큰 비용을 안 밝힌 논문이 많을 수 있다(추론). "미상"을 불가로 치지 않는다.
2. **재현 가능해 보임 ≠ 재현됨.** Dockerfile이 있어도 안 돌 수 있다. R4만이 확인이다.
3. **재학습 대 추론.** 공개 가중치로 수치를 다시 내는 것과 처음부터 학습하는 것은 다르다. `repro.tsv`에 어느 쪽인지 적는다.
4. **자료가 "공개"인데 실제로는 막힘.** 링크가 죽었거나 계정이 필요한 경우. S2가 링크를 실제로 열어 본다.
5. **최상위 학술지 편향.** 1등급 논문은 대규모 계산·통제 자료가 많아 R3 탈락이 클 수 있다(추론). 그래서 깔때기의 탈락 사유를 반드시 보고한다.
6. **별 수 ≠ 쓰임, 언급 ≠ 사용, 피인용 시점 편향, OA 편향.** 2단계에서 G3·표본 판독·최근 24개월 축·D2~D4로 막는다.
7. **한 DB가 죽으면 질문을 옮긴다**([prior-art-first.md](../../prior-art-first.md) 1단계). **두 경로로 같은 값을 재서 맞춘다.**
8. **체크포인트 버그.** 재시작 뒤 행이 중복되면 수치가 부풀려진다. S6은 ID 중복 수를 항상 보고한다.

## 10. 구현 순서 (요청이 있을 때)

1. `collect.py` 뼈대: state 읽기/쓰기, 5분 체크포인트, 마감 시각 정지, `--no-push`.
2. 1단계 S1(OpenAlex 목록)·S2(Zenodo 역추적 + Europe PMC)와 워크플로 파일.
3. **시험 실행**: 학술지 하나, 1개월 치로 queue 푸시. 확인할 것: 5분 체크포인트, 취소 후 재실행 시 이어짐(중복 0), 자기 재호출, 러너 사양.
4. S3~S6 → 1단계 본 실행 → S7 시험 재현.
5. 2단계 F1 PGx부터.

기존 스크립트에서 가져올 것: `resources/ai-genomics-tools/scripts/evidence.py`(E1~E4), `context.py`(언급 문장 분류), `citers.py`(인용 역추적). MCP는 쓰지 않는다.

## 11. 기본값으로 정한 것

| 항목 | 고른 것 | 이유 |
|---|---|---|
| 우선순위 | 재현 → 학술지 → 최근(3년) | 사용자 지정 |
| 재현 범위 | 핵심 수치·그림 하나 이상, 공개 가중치 허용 | 재학습 요구 시 모델 논문 대부분 탈락(추론) |
| 자원 범위 | 내 PC·오래 돌리기·개인 장비 수준·무료 GPU·소액 클라우드 GPU까지 가능. 슈퍼컴퓨터·대규모 학습·기업 규모 토큰·고비용 실험은 불가 | 사용자 지정. 내 PC는 실측(GPU 없음) |
| 1등급 목록 | 9개 학술지(§3) | "Nature 같은 레벨" 요청. 근거 없는 기본값 |
| 1단계 출발점 | 게재처 목록 전수 | 검색어 출발 시 누락 |
| 문턱 완화 순서 | 날짜 → 게재처, 재현은 고정 | 사용자 우선순위의 역순 |
| 폴더·브랜치 | `prior-research` | 폴더명 영어 규칙([docs/placement.md](../../docs/placement.md)) |
| 체크포인트 | 5분 | 사용자 지정 |

[^czs]: CZ Software Mentions: A large dataset of software mentions in the biomedical literature. arXiv:2209.00693; 자료 doi:10.5061/dryad.6wwpzgn2c
[^czs24]: CZ Software Mentions — Expanded 2024. doi:10.5061/dryad.zgmsbccjk
[^pwc]: 종료 시점·리다이렉트는 2차 자료(codesota.com/papers-with-code/shutdown)로만 확인, 공식 공지는 미확인. 아카이브: huggingface.co/datasets/pwc-archive/links-between-paper-and-code
[^sn]: Springer Nature Code Policy, springernature.com/gp/open-science/code-policy (2026-12-13 확인)
[^lim]: GitHub Docs, Limits in GitHub Actions — GitHub 호스트 러너 작업 실행 시간 최대 6시간. docs.github.com/en/actions/reference/actions-limits (2026-12-13 확인)
[^ev]: GitHub Docs, Events that trigger workflows — `schedule`은 기본 브랜치의 마지막 커밋에서 실행. docs.github.com/en/actions/reference/workflows-and-actions/events-that-trigger-workflows (2026-12-13 확인)
[^tok]: GitHub Docs, GITHUB_TOKEN — 이 토큰이 만든 이벤트는 새 워크플로 실행을 만들지 않음, `workflow_dispatch`·`repository_dispatch` 예외. docs.github.com/en/actions/concepts/security/github_token (2026-12-13 확인)
