# 참고할 만한 DB·목록 기록부

2026-12-14 시작. 우리 기준(혼자 재현 가능 → 1등급 → 3년 이내)에 딱 맞지 않아도 비슷하거나 참고할 만한 곳을 **넓게 모아 기록만** 한다. 평가·선별은 하지 않았다. 새로 찾으면 해당 분류 표에 한 줄씩 보탠다.

- 확인 열: **검** = 2026-12-14 검색 결과나 원문으로 존재·내용 확인. **기** = 기억상, 미확인(쓰기 전에 확인).
- 관계 열: 우리 작업에 어떻게 쓸 수 있는지 한마디.
- 이미 쓴 것: [기존 모음 검색](prior-research_existing-collections.md), [선행 작업](prior-research_prior-work.md). 거기서 선별한 논문은 [재현 확인 후보](prior-research_verified-shortlist.md).

## A. 재현 확인·인증 목록

| 이름 | 무엇 | 규모 | 관계 | 주소 | 확인 |
|---|---|---|---|---|---|
| CODECHECK 등록부 | 독립 검사자가 그림·표 1개 이상 재현하면 인증 | 140건(register.json) | 재현 확인 논문 출처 | codecheck.org.uk/register | 검 |
| ReproHack Hub | 저자가 내놓은 코드·자료 공개 논문 + 참가자 재현 점수 0–10 | 미확인 | 재현 시도 기록 | reprohack.org (자동 접근 403) | 검 |
| ReScience C | 재현 시도 자체를 출판하는 학술지. MLRC 보고서 포함 | 2022 특별호 45편 등 | 재현 기록 | rescience.github.io | 검 |
| ML Reproducibility Challenge | ML 학회 논문 재현 보고서 | 연도별 수십 편 | ML 쪽 재현 기록 | paperswithcode.com/rc2020 등 | 검 |
| NARPS | 같은 fMRI 자료를 70여 팀이 분석한 재현·다분석 연구 코드 | 1개 연구 | 분석 다양성 사례 | github.com/poldrack/narps | 검 |
| MIMIC Code Repository | MIMIC 자료로 출판 연구 재현(예: aline 연구 전체) + 공용 개념 SQL | MIMIC-III·IV·CXR | 임상 EHR 재현의 표준 출발점(자료는 인증 접근) | github.com/MIT-LCP/mimic-code | 검 |
| awesome-RR "Ad-hoc reproductions" | 개인이 공개한 비공식 재현 시도 모음 | 10여 건 | 개인 재현 사례 | leipzig/awesome-reproducible-research | 검 |

## B. 실행 가능한 연구 패키지 플랫폼

| 이름 | 무엇 | 규모 | 관계 | 주소 | 확인 |
|---|---|---|---|---|---|
| Code Ocean Open Science Library | 코드·환경·자료 캡슐, 게재 전 실행 검증 | 3,000~4,000개 이상 | 실행 검증 후보 수집원 | codeocean.com/explore | 검 |
| Whole Tale | 코드·자료·환경을 "Tale"로 묶어 재실행 | 미확인 | 실행 패키지 출처 | wholetale.org | 검 |
| Binder (mybinder.org) | GitHub·Zenodo 저장소를 브라우저 Jupyter로 실행 | — | 저장소 실행 수단 | mybinder.org | 검 |
| Renku | 협업·재현 중심 분석 플랫폼 | — | 같음 | renkulab.io | 검 |
| eLife Reproducible Document Stack / ERA | Stencila 기반 실행 가능한 논문 | 소수 | 실행 논문 예시 | elifesciences.org | 검 |
| Dataverse 재현 패키지 | 사회과학 중심 재현 패키지 저장소 | 수천 | 재실행 연구(Trisovic)의 출처 | dataverse.org | 검 |
| GigaScience / GigaDB | 자료·코드·워크플로를 함께 싣는 학술지 DB | 미확인 | 생의학 재현 패키지 | gigadb.org | 기 |
| Jupyter 흥미로운 노트북 갤러리 | 분야별 공개 노트북 | 수백 | 노트북 출처 | github.com/jupyter/jupyter/wiki | 검 |
| Hugging Face Spaces / Colab 링크 논문 | 논문 데모를 바로 실행 | 매우 많음 | ML·생물 AI 모델 데모 | huggingface.co/spaces | 기 |
| Kaggle 노트북·데이터셋 | 공개 분석 노트북 | 매우 많음 | 학습용 재현 재료 | kaggle.com | 기 |

## C. 재현 벤치마크(목록 자체가 재현 가능 논문 모음)

| 이름 | 분야 | 규모 | 관계 | 확인 |
|---|---|---|---|---|
| CORE-Bench (arXiv 2409.11363) | CS·사회과학·의학, Code Ocean | 90편·270과제(학습분 45편 공개, 시험분 암호화) | 실행 확인 캡슐 | 검 |
| ClaroAI-Bench (bioRxiv 2026.05.08.723611) | NIH 생의학 | 35편, D1~D5 점수 공개 | 재현 확인 논문 | 검 |
| sc-HeurekaBench (arXiv 2601.01678) | Nature·Cell 단일세포 | 13편(50 OEQ) | 재현 확인 논문 | 검 |
| BixBench (arXiv 2503.00096) | 생물정보 분석 과제 | 53 시나리오·296문항 | 분석 과제 재료 | 검 |
| LAB-Bench | 생물 연구 과제 | 미확인 | 참고 | 검(이름만) |
| PaperBench (arXiv 2504.01848) | ICML 2024 논문 20편 처음부터 재구현 | 20편 | ML 재구현 | 검 |
| ReplicationBench (arXiv 2510.24591) | 천체물리 | 20편·111과제 | 타 분야 예시 | 검 |
| PRBench (arXiv 2603.27646) | 물리 | 30과제 | 타 분야 예시 | 검 |
| ReplicatorBench (arXiv 2602.11354) | 사회·행동과학 | 미확인 | 타 분야 예시 | 검 |
| REPRO-Bench (Hu 외 2025) | 사회과학 | 미확인 | 타 분야 예시 | 검(표 언급) |
| Multi100 LLM 재분석 (arXiv 2606.13670) | 사회과학 76편 | Claude 재분석 29% 엄격 일치 | 자동 재현 정확도 참고 | 검 |
| Scaling Reproducibility (Xu & Yang, arXiv 2602.16733) | 사회과학 | Claude Code 재현 파이프라인 | 자동 재현 설계 참고 | 검 |
| Agentic reproduction 비교 (Kohler 외, arXiv 2604.21965) | 혼합 | 에이전트별 성능 | 같음 | 검 |
| ReproBAIT (arXiv 2610.19810) | 생물 AI 도구 재구축 | 3개 도구 | 참고 | 검 |
| AUTOEXPERIMENT | 코드 일부를 가린 재현 | 미확인 | 참고 | 검(이름만) |
| FIRE-Bench, PaperRepro, PaperBenchX(arXiv 2610.39744) | 혼합 | 미확인 | 참고 | 검(이름만) |

## D. 논문–코드 연결 데이터셋·소프트웨어 언급

| 이름 | 규모 | 관계 | 확인 |
|---|---|---|---|
| paper-code-graph (HF codeofpaper) | 논문 418,755편–저장소 182,583개, 공식 라벨 | 동반 판별 정답 후보 | 검 |
| Papers with Code 아카이브 (HF pwc-archive) | ML 논문–코드 연결, 2025-07 서비스 종료 후 보존 | 같음(ML) | 검 |
| OpenDORS (arXiv 2512.01570, Zenodo 17560612) | 소프트웨어 134,352개·저장소 134,154개 | 넓은 저장소 수집 | 검 |
| CZ Software Mentions | 1,930만 언급, 2,070만 편 | "사용" 관계 대량 | 검 |
| SoftwareKG | PMC 320만 편 언급 역할 분류 | 만든/쓴 구분 | 검 |
| SoMeSci / Softcite / 통합본(Zenodo 8033868) | 금표준 언급 라벨 | 분류기 학습 | 검 |
| RepoFromPaper | 논문의 주 구현 저장소 추출, CS F1 0.947 | 동반 판별 방법 | 검 |
| EnSU (Context-Based URL Classification) | URL이 소프트웨어/자료, 저자/제3자 구분 F1 0.90 | 같음 | 검 |
| Nature 2024 노트북 연구 (arXiv 2603.22726) | Nature 2024 논문 1,239편 → 저자 저장소 518개 | 1등급 동반 코드 선례 | 검 |
| Samuel & Mietchen 자료 (Zenodo 6802158, 8226725) | PMC 노트북 27,271개 실행 결과 | 실행 결과 비교 기준 | 검 |
| Trisovic 자료 (Harvard Dataverse) | R 파일 9,000개 재실행 결과 | 같음 | 검 |
| SciCat (arXiv 2312.06382) | 과학 소프트웨어 저장소 43만 개 | 저장소 쪽 출처 | 검 |
| Escamilla 외 GitHub 링크 연구 | arXiv·PMC 264만 편의 저장소 주소, 93.98% 살아 있음 | 링크 소실 기준 | 검 |
| bio.tools | 생명과학 도구·DB 약 12,000개 등록부 | 도구 쪽 메타데이터 | 검 |
| Research Software Directory, Software Heritage, Zenodo–GitHub 연동, JOSS | 연구 소프트웨어 등록·보관 | 저장소 보관·인용 | 기 |
| Bioconductor workflows, nf-core, Dockstore, BioContainers | 검토된 파이프라인·컨테이너 | 실행 환경 재료 | 기 |
| WorkflowHub, Galaxy Training Network | 워크플로 등록부, 출판 분석 재현 튜토리얼 | 브라우저 재현 | 검 |

## E. 대규모 재현·반복 프로젝트(습식 실험 포함)

| 이름 | 무엇 | 확인 |
|---|---|---|
| Reproducibility Project: Cancer Biology | 2010–2012 고영향 암생물학 논문 23편 50개 실험 반복, OSF에 전부 공개 | 검 |
| Brazilian Reproducibility Initiative | 브라질 생의학 실험 60~100개 다기관 반복, OSF 공개 | 검 |
| FORRT Replication Database | 심리학 원 연구 1,239개와 반복 결과 | 검 |
| FORRT FLoRA (Zotero 플러그인) | 내 문헌에 반복 연구가 있는지 대조 | 검(저장소) |
| Institute for Replication, Replication WIKI | 경제학 재현 | 기 |
| DARPA SCORE / Many Labs | 사회과학 재현 대규모 | 기 |

## F. 사람이 만든 목록

| 이름 | 무엇 | 확인 |
|---|---|---|
| leipzig/awesome-reproducible-research | 재현 사례·실행 논문·도구·DB 종합 | 검 |
| crazyhottommy/papers_to_replicate_figures | 그림 재현 후보 최근 논문 9편 + 자료 번호 | 검 |
| inoue0426/awesome-computational-biology | 계산생물학 도구·자원 | 검(저장소) |
| tudu1223/awesome-computational-biology-papers | 단일세포·섭동·공간 오믹스 논문 | 검(저장소) |
| ying531/awesome-replicability-data | 반복 연구용 공개 자료 | 검(저장소) |
| klemenjak/nilm-papers-with-code | 분야별 논문–코드 목록의 예(에너지) | 검(저장소) |
| xi-zhao/RunThePaper | 에이전트가 논문을 재구현한 실행 사례(물리·양자 중심) | 검 |
| IFB-ElixirFr/ReproHackathon | 프랑스 오믹스 재현 해커톤 | 검 |

## G. 혼자 할 연구의 재료(공개 벤치마크·챌린지·자료)

| 이름 | 무엇 | 확인 |
|---|---|---|
| Open Problems in single-cell | 단일세포 과제 11~12개, 방법 97개, 금표준 자료 81개 | 검 |
| Therapeutics Data Commons (PyTDC) | 치료제 ML 과제·자료 | 검 |
| DREAM Challenges (Synapse) | 생의학 예측 챌린지 | 검(언급) |
| Polaris | 신약 ML 벤치마크 | 기 |
| CAGI | 변이 영향 예측 평가 | 기 |
| PhysioNet Challenges | 생체신호 챌린지 | 기 |
| CZ CELLxGENE | 단일세포 공개 자료 | 기 |
| OHDSI HADES | 관찰자료 인과·약물역학 도구(계획서 F3) | 기 |

## H. 약학·정량약리

| 이름 | 무엇 | 확인 |
|---|---|---|
| Haibe-Kains 연구실 Code Ocean 캡슐 | 약물유전체·약물반응 논문 약 18편 실행 캡슐 | 검 |
| PharmacoDB 2.0 / PharmacoGx / ORCESTRA | 세포주 약물유전체 자료 통합, 처리 파이프라인과 DOI 붙은 자료 객체 | 검 |
| OSP PBPK Model Library | 공개 PBPK 약물 모델 + 평가 보고서, 자동 재검증 체계 | 검 |
| DDMoRe Model Repository, BioModels | PK/PD·시스템 모델 저장소 | 기 |
| PharmGKB(ClinPGx)·CPIC·PharmVar | PGx 지식·지침·대립유전자 자료 | 기(이 저장소 다른 연구에서 사용 중) |
| GDSC·DepMap | 세포주 약물 감수성·유전체 | 기 |

## I. 학술지 재현 정책·배지

| 이름 | 무엇 | 확인 |
|---|---|---|
| Biostatistics | 2009년부터 D(자료)·C(코드)·R(재현 확인) 표지 | 검 |
| ACM 결과·산출물 배지 | 독립 검증 배지 | 검 |
| Psychological Science Open Data 배지 | 배지 논문의 재현 점검 연구 있음 | 검 |
| Springer Nature 코드 정책·Code Ocean 연동 | Nature Methods·Biotech 코드 동료심사 | 검 |
| AJPS·JASA 재현 검증 | 게재 전 재현 검증으로 알려짐 | 기 |

## 검색 기록

2026-12-14, 웹 검색: 에이전트 재현 벤치마크 목록, 반복 연구 DB(심리·경제), 실행 논문 플랫폼, PharmacoGx·ORCESTRA, 생의학 반복 프로젝트, 생의학 챌린지 플랫폼, PBPK·모델 저장소, 학술지 재현 배지, 연구 소프트웨어 등록부, MIMIC 재현 코드. 앞선 두 문서의 검색(웹 20건, GitHub 17건, Undermind 심층 1건)도 출처다.
