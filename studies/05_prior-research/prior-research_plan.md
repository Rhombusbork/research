# 선행연구 탐색 — 좋은 논문이 실제로 쓴 GitHub 저장소 수집 계획

- 작성 2026-12-13 · 브랜치 `study/prior-research` · 진행 상태는 [prior-research_report.md](prior-research_report.md)
- 쓰는 법: **"선행연구 탐색 N회차: <분야>"** 로 요청한다. 한 회차 = 한 분야.
- **실행 방식: 수집은 전부 코드가 GitHub Actions에서 돈다.** 결과는 파일에 쌓고 5분마다 커밋한다. Claude는 코드를 쓰고, 끝난 뒤 요약 파일만 읽는다(§4).
- 상태: **계획만 있다. 코드는 아직 없다**(§8 구현 순서).

## 0. 목적

분야마다 **좋은 논문이 실제로 돌린 코드**의 목록을 만든다. 쓰임은 셋이다.
① 내 분석의 바탕 도구를 고른다. ② 주제를 고르기 전, 같은 일을 이미 코드로 한 사람이 있는지 본다([prior-art-first.md](../../prior-art-first.md)의 코드판).
③ 좋은 연구 코드의 구조(환경 고정, 워크플로, 예제 데이터)를 배운다.

"최대한 많이"와 "좋은 논문"은 서로 당긴다. 그래서 **두 층**으로 모은다.

| 층 | 내용 | 누가 | 규모 |
|---|---|---|---|
| 전체 목록 | 분야 논문에 등장한 저장소 전부 | 코드(Actions) | 상한 없음 |
| 대표 목록 | 관문(§1)을 통과한 저장소 | 코드가 후보를 뽑고 Claude가 표본 판독 | 분야당 10~20개 |

## 1. 정의 — 무엇을 세나

**단위는 (논문, 저장소, 관계) 쌍이다.** 저장소 하나가 여러 논문·분야에 걸칠 수 있다.

| 관계 | 뜻 | 판별 단서 | 수집 |
|---|---|---|---|
| 동반 | 논문이 자기 결과를 낸 코드 | Code availability 절, 저자 = 저장소 소유자 | ○ |
| 사용 | 논문이 분석에 쓴 남의 도구 | Methods 절에서 실행 서술 | ○ |
| 언급 | 인용·비교·나열만 | 서론·고찰·참고문헌에만 | × (기록만) |

**좋은 논문 = 아래 관문 셋 중 둘 이상 통과.**

| 관문 | 기준 | 측정 | 왜 필요한가 |
|---|---|---|---|
| G1 게재처 | 분야별로 미리 고정한 상위 학술지·학회 본 트랙 목록 | 분야 정의 파일(§4)에 적어 둠 | 피인용만 쓰면 리뷰·논쟁 논문이 올라온다 |
| G2 분야 보정 영향 | 같은 해·같은 분야 대비 피인용 상위 10% | OpenAlex `citation_normalized_percentile` | 게재처만 쓰면 프리프린트·신생 분야를 놓친다 |
| G3 독립 재사용 | 개발팀 밖 논문이 그 저장소를 실제로 씀 | 표본 판독, [출판 근거 평가 절차](../../resources/ai-genomics-tools/tools-detailed.md#출판-근거-평가-절차) E5 | 유명함과 쓰임을 가른다 |

- 출판 2년 미만 논문은 G2를 면제하고 G1+G3로 본다(피인용이 쌓이기 전).
- 기준값(상위 10%, 2년, 분야당 10~20개)은 근거 없이 정한 기본값이다. 첫 두 회차 뒤 분포를 보고 조정한다.

저장소 쪽은 순위가 아니라 **기록 필드**로 둔다: 존재 여부, archived, 라이선스, 환경 파일(conda/renv/Docker), 워크플로(Snakemake/Nextflow), 예제 데이터, 영구 식별자(Zenodo/Software Heritage), 마지막 커밋.

## 2. 분야와 순서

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

- 여러 분야에 걸치는 저장소(Scanpy 등)는 **주 분야 하나 + 태그**로 기록한다.
- TwoSampleMR·coloc·Scanpy·nf-core는 이미 [tools-detailed.md](../../resources/ai-genomics-tools/tools-detailed.md)에서 E1~E7을 쟀다. 다시 재지 않고 링크한다.

## 3. 수집 경로 — 들어가는 문

검색엔진 하나는 같은 상위 결과만 돈다. **한 회차에 문을 둘 이상** 쓴다(D1 + D2~D5 중 하나 이상). 모두 공개 API·공개 데이터라 Actions에서 그대로 돈다.

| 문 | 방법 | 이 문으로만 잡히는 것 | 한계 |
|---|---|---|---|
| D1 논문 전문 → 저장소 | Europe PMC 분야 검색식 + `"github.com"`, 피인용순 상위 N편과 최근 24개월 N편의 전문 XML에서 URL 추출 | 생의학 논문의 동반·사용 코드, 절(section) 위치 | 공개 접근(OA) 전문만. arXiv 계열 거의 없음 |
| D2 소프트웨어 언급 데이터셋 | CZ Software Mentions: 2022판 PMC-OA 240만 편·고유 언급 112만[^czs], 2024 확장판 bioRxiv·medRxiv·Europe PMC + GitHub 메타데이터[^czs24] | "사용" 관계를 대량으로, 이름만 나오고 URL 없는 경우 | 2024년 이후 논문 없음. 연결은 부분적 |
| D3 ML 논문 ↔ 코드 | Papers with Code 아카이브(2025-07 서비스 종료, 자료는 HF `pwc-archive`에 보존)[^pwc], Hugging Face 논문 API | Europe PMC 사각지대인 CS·ML 논문 | 아카이브는 2025-07에서 멈춤 |
| D4 저장소 → 논문(역방향) | GitHub 검색(topic, `CITATION.cff`·README의 DOI), Zenodo GitHub 연동 DOI, Bioconductor·CRAN·PyPI·bioconda의 인용 정보 | 논문 본문에 URL이 없는 동반 코드 | 별 수 편향. 논문 연결은 확인 필요 |
| D5 큐레이션·기관 | awesome 목록 교차, 학술지 소프트웨어 섹션, 기관 조직(OHDSI, Open Systems Pharmacology, nf-core, scverse, PharmGKB/ClinPGx) | 분야 공동체가 표준으로 쓰는 것 | 목록 편집자 편향 |

**D1에서 GitHub URL만 찾으면 안 된다.** Springer Nature 정책은 영구 식별자(Zenodo·Code Ocean)를 요구하고 GitHub 링크만으로는 부족하다고 명시한다[^sn]. 그래서 Nature 계열 논문은 Code availability에 Zenodo DOI만 적는 경우가 있다.
추출 패턴에 `github.com`, `gitlab.com`, `bitbucket.org`, `zenodo.org`·`10.5281/zenodo`, `codeocean.com`를 함께 넣고, Zenodo 레코드는 `related_identifiers`로 GitHub 원본을 되찾는다.

## 4. 실행 구조 — GitHub Actions

**원칙: 수집·측정은 러너의 코드가 한다. Claude는 대화 중에 API를 부르거나 논문 전문을 읽지 않는다.**
Claude 토큰은 코드 작성, 분야 정의 파일 작성, 끝난 뒤 `summary.md`와 판독 표본 20쌍 읽기에만 쓴다.

### 파일

| 파일 | 역할 |
|---|---|
| `.github/workflows/prior-research-collect.yml` | 러너에서 수집기를 돌리고 5분마다 결과를 커밋·푸시 |
| `work/scripts/collect.py` | 단계 실행기. `--field pgx --stage all`. 로컬에서도 같은 명령으로 돈다 |
| `work/scripts/stages/s1_search.py` … `s6_summary.py` | 단계별 코드(아래 표) |
| `work/fields/<분야>.yaml` | 분야 정의: 검색식, G1 게재처 목록, 상한 N, 쓸 문(D1~D5) |
| `work/queue/<분야>.run` | 실행 요청 표지. 이 파일을 푸시하면 실행된다 |
| `work/results/<분야>/` | 산출 TSV, `state.json`, `progress.md`, `summary.md` |

### 단계 (각 단계는 앞 단계 파일만 읽고, 다시 돌려도 같은 결과)

| 단계 | 하는 일 | 산출 |
|---|---|---|
| S1 검색 | 문별 검색. Europe PMC는 `cursorMark`로 페이지를 넘기고 커서를 state에 저장 | `papers.tsv` |
| S2 전문 추출 | 전문 XML에서 코드 주소·절 위치·앞뒤 문장(300자 이내) 추출. **전문 자체는 러너 임시 폴더에만 두고 커밋하지 않는다** | `links.tsv` |
| S3 저장소 상태 | 주소 정규화(소문자, `.git` 제거, 리다이렉트·포크·Zenodo 해소), GitHub API로 §1 기록 필드, 사라진 것은 Software Heritage 조회 | `repos.tsv` |
| S4 논문 지표 | OpenAlex로 피인용·`citation_normalized_percentile`, 게재처를 G1 목록과 대조 | `papers.tsv` 열 추가 |
| S5 관계 판정 | 규칙: Code/Data availability 절 = 동반, Methods = 사용, 참고문헌만 = 언급. 무작위 20쌍을 판독용으로 뽑음 | `pairs.tsv`, `review_sample.tsv` |
| S6 요약 | 건수·분포·사라진 저장소 비율·대표 후보 상위 30·실패 목록 | `summary.md` |

### 끊겨도 이어지게 — 체크포인트

- 처리 단위(논문 1편, 저장소 1개)마다 결과를 TSV에 **덧붙인다**. 처리한 ID는 `state.json`의 완료 목록에 넣는다.
- **5분마다**(`CHECKPOINT_SEC=300`): 파일 flush → `state.json`·`progress.md` 갱신 → 그 분야 결과 폴더만 경로 지정 커밋 → `pull --rebase` → push, 3회 재시도. 메시지 `ckpt(prior-research/<분야>): S2 812/1738`.
- 다시 시작하면 `state.json`을 읽고 완료 목록을 건너뛴다. **끊겨도 잃는 것은 최대 5분 치다.**
- GitHub 호스트 러너는 작업 하나가 6시간을 넘으면 강제 종료된다[^lim]. `timeout-minutes: 350`으로 두고, 스크립트는 시작 후 340분에 스스로 멈춰 마지막 체크포인트를 쓰고 `state.json`에 `unfinished`를 남긴다.
- `concurrency: prior-research-<분야>`(취소 없음)로 같은 분야 실행 둘이 state를 덮어쓰지 않게 한다.

### 실행 방법

- **시작**: `work/queue/<분야>.run`을 커밋·푸시한다. 워크플로는 `push` 트리거(이 경로만)로 `study/prior-research` 브랜치에서 돈다.
- `schedule`(cron)은 쓰지 않는다. 스케줄 실행은 기본 브랜치(main)에서만 돌고[^ev], 이 저장소는 main에 병합하지 않는다([docs/commits.md](../../docs/commits.md) 6).
- 체크포인트 푸시는 새 실행을 만들지 않는다. `GITHUB_TOKEN`이 만든 이벤트는 워크플로를 다시 부르지 않기 때문이다(예외는 `workflow_dispatch`·`repository_dispatch`)[^tok].
- **이어 돌리기**: `unfinished`로 끝나면 마지막 단계에서 `gh workflow run --ref study/prior-research`로 자기를 다시 부른다. 이것이 main에 없는 워크플로에서도 되는지는 **확인 안 했다**(기억상 dispatch는 기본 브랜치 등록이 필요, 미확인). 안 되면 queue 파일을 다시 푸시해 수동으로 잇는다. §8의 시험 실행에서 확인한다.
- **진행 확인**: `git pull` 후 `progress.md` 한 파일만 본다(단계, 처리 수/전체, 속도, 마지막 체크포인트 시각, 실패 수).
- **실패**: 한 문(D1~D5)이 실패해도 나머지는 계속하고, 실패는 `progress.md`에 남긴 뒤 실행을 실패로 끝낸다 → GitHub가 저장소 주인에게 메일을 보낸다.
- **로컬 대체**: 러너가 막히면 같은 `collect.py`를 로컬에서 돌린다. 체크포인트 규칙은 같고 `--no-push`로 푸시만 끈다.

### 지킬 것

- 커밋하지 않는 것: 논문 전문, CZ 데이터셋 원본 같은 대용량 자료([docs/commits.md](../../docs/commits.md) 5). 대용량 자료는 러너에서 받아 `actions/cache`에 둔다.
- 저장소는 공개(PUBLIC, 2026-12-13 `gh repo view` 확인)다. 공개 저장소의 표준 러너가 무료라는 것은 기억상이며 미확인이다. 유료가 되는 설정이면 먼저 묻는다.
- API 요청에 사용자 이메일·이름을 넣지 않는다(일반 User-Agent). GitHub API는 `GITHUB_TOKEN`, Europe PMC는 요청 간격을 둔다.
- 로컬 세션은 커밋 전에 `git pull --rebase`한다. 러너가 같은 브랜치에 5분마다 푸시하기 때문이다. 러너는 `work/results/<분야>/`만 건드린다.

## 5. 회차 절차 (한 분야)

| 단계 | 누가 | 할 일 |
|---|---|---|
| R0 분야 정의 | Claude | `fields/<분야>.yaml`: 범위, G1 게재처, 검색식 2~3개(동의어 포함), 상한(피인용 상위 200 + 최근 24개월 100), 쓸 문. 기존 저장소 자료 확인 |
| R1 실행 | 코드 | queue 파일 푸시 → S1~S6 |
| R2 판독 | Claude | `summary.md`와 `review_sample.tsv` 20쌍만 읽는다. S5 규칙 정확도를 잰다. 정확도가 낮으면 규칙을 고쳐 S5만 다시 돌린다 |
| R3 대표 선정 | Claude | 관문 통과 + 독립 재사용 많은 순으로 10~20개, 선정 이유 한 줄씩. G3가 필요한 후보만 E5 표본 판독 |
| R4 기록 | Claude | report 갱신, 결과 폴더 README, 커밋 |

**완료 조건**: 문 둘 이상 사용, S5 규칙 정확도 측정, 대표 목록마다 선정 이유, 사라진 저장소 비율 보고.

## 6. 기록 형식

`work/results/<분야>/` 아래. 날짜는 `state.json`과 각 행의 확인일 열에 둔다.

- `ledger.tsv` — 시각, 문, 검색식, 건수, 남긴 수. 같은 검색을 두 번 하지 않고, "못 찾았다"를 "없다"로 쓰지 않기 위해.
- `papers.tsv` — doi, pmcid, 연도, 게재처, 피인용, G1, G2 백분위, 출처 문.
- `links.tsv` — pmcid, 주소, 종류(github/zenodo/…), 절, 문장.
- `pairs.tsv` — doi, repo, 관계(동반/사용/언급), 판정 방법(규칙/판독).
- `repos.tsv` — repo, 주 분야, 태그, 상태, archived, 별, 마지막 커밋, 라이선스, 환경 파일, 워크플로, 영구 식별자, G3 독립 사용 수, 확인일.
- `state.json` — 단계, 문별 커서, 완료 ID, 마지막 체크포인트, `unfinished` 여부.

분야가 둘 이상 끝나면 누적 목록을 `prior-research_catalog.md` 하나로 합친다(분야별 대표표 + 전체 목록 링크).

## 7. 함정

1. **별 수 ≠ 쓰임.** 별은 관심을 잰다. 대표 선정은 G3로 한다.
2. **피인용 시점 편향.** 피인용순만 보면 오래된 논문만 남는다. 최근 24개월 축을 따로 둔다.
3. **언급을 사용으로 세는 오류.** 참고문헌의 URL은 대부분 언급이다. R2 표본 판독이 검증기다.
4. **비어 있는 동반 저장소.** "code coming soon", README만 있는 저장소가 있다. 파일 수·커밋 수로 거른다.
5. **OA 편향.** D1은 공개 접근 전문만 읽는다. 구독 논문은 D2·D4로 메운다.
6. **한 DB가 죽으면 질문을 옮긴다.** Europe PMC가 실패하면 OpenAlex·PubMed로 같은 질문([prior-art-first.md](../../prior-art-first.md) 1단계).
7. **두 경로로 같은 값을 재서 맞춘다.** 같은 논문 집합에서 D1과 D2가 찾은 저장소 수를 대조한다.
8. **체크포인트 자체의 버그.** 재시작 뒤 행이 중복되면 수치가 부풀려진다. S6은 ID 중복 수를 항상 보고한다.

## 8. 구현 순서 (요청이 있을 때)

1. `collect.py` 뼈대: state 읽기/쓰기, 5분 체크포인트, 마감 시각 정지, `--no-push`.
2. S1·S2(Europe PMC만)와 워크플로 파일.
3. **시험 실행**: 상한 N=20으로 queue 푸시. 확인할 것: 체크포인트 커밋이 5분마다 생기는가, 중간에 실행을 취소한 뒤 다시 돌리면 이어지는가(중복 0), 자기 재호출(`gh workflow run --ref`)이 되는가.
4. S3~S6, 이어서 D2~D5.
5. F1 PGx 본 실행.

기존 스크립트에서 가져올 것: `resources/ai-genomics-tools/scripts/evidence.py`(E1~E4), `context.py`(언급 문장 분류), `citers.py`(인용 역추적).
MCP(Undermind 등)는 쓰지 않는다. Actions에서 돌지 않고 Claude 토큰을 쓰기 때문이다.

## 9. 기본값으로 정한 것

| 항목 | 고른 것 | 이유 |
|---|---|---|
| 폴더·브랜치 이름 | `prior-research`(선행연구 탐색) | 폴더명은 영어로 둔다는 저장소 규칙([docs/placement.md](../../docs/placement.md)) |
| 실행 위치 | 이 저장소의 `study/prior-research` 브랜치 | main 병합 금지 규칙 안에서 돌 수 있는 유일한 트리거가 push |
| 체크포인트 주기 | 5분 | 사용자 지정 |
| 좋은 논문 | 관문 3개 중 2개 | 한 기준만 쓰면 생기는 편향을 서로 막는다(§1) |
| 분야 순서 | F1 PGx부터 | 사용자 연구 관심 순서 |
| 대표 목록 크기 | 분야당 10~20개 | 판독 가능한 양. 근거 없는 기본값 |

[^czs]: CZ Software Mentions: A large dataset of software mentions in the biomedical literature. arXiv:2209.00693; 자료 doi:10.5061/dryad.6wwpzgn2c
[^czs24]: CZ Software Mentions — Expanded 2024. doi:10.5061/dryad.zgmsbccjk
[^pwc]: 종료 시점·리다이렉트는 2차 자료(codesota.com/papers-with-code/shutdown)로만 확인, 공식 공지는 미확인. 아카이브: huggingface.co/datasets/pwc-archive/links-between-paper-and-code
[^sn]: Springer Nature Code Policy, springernature.com/gp/open-science/code-policy (2026-12-13 확인)
[^lim]: GitHub Docs, Limits in GitHub Actions — GitHub 호스트 러너 작업 실행 시간 최대 6시간. docs.github.com/en/actions/reference/actions-limits (2026-12-13 확인)
[^ev]: GitHub Docs, Events that trigger workflows — `schedule`은 기본 브랜치의 마지막 커밋에서 실행. docs.github.com/en/actions/reference/workflows-and-actions/events-that-trigger-workflows (2026-12-13 확인)
[^tok]: GitHub Docs, GITHUB_TOKEN — 이 토큰이 만든 이벤트는 새 워크플로 실행을 만들지 않음, `workflow_dispatch`·`repository_dispatch` 예외. docs.github.com/en/actions/concepts/security/github_token (2026-12-13 확인)
