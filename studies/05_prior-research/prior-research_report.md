# 선행연구 탐색 — 보고

## 2026-12-17 — 재현 계획 작성 (실행 전)

- directions.md 후보 중 **끝까지 갈 확률 + 붙일 입력**으로 6편을 골라 사전등록 목표 수치를 적었다: A 콜레라 부담(자료 동봉) · B 선형 기준선 감사 · C HELPMed · D 농약↔EOCRC · E domainome · F Twigstats.
- 환경 실측(12-17): CPU 12코어, RAM 7 GB 할당, 디스크 903 GB, **GPU·docker·R 없음**. R 후보는 micromamba 또는 러너로 돌린다.
- 뺀 것: GPU 필요(VESM·GPN-Star·Evo 2·COMPASS·국재 벤치마크), RAM·용량 과다(NIDER), 자료 통제(항생제·RGC-ME·Pakistan), 라이선스 없음(tinyRNN·SynTracker·섬유근육통).
- 핵심 측정값은 **R3→R4 전환율**이다. 지금까지 실행으로 확인된 재현은 0편이고, 자동 R3·R3? 판정은 top 1,150편 + chem-pharm 1,236편이다.
- 계획: [prior-research_repro-plan.md](prior-research_repro-plan.md). 아직 실행하지 않았다.

## 2026-12-15 — 방향별 판독 (사용자 지정: 일괄 점수 대신 항목별 최적)

- 문제: utility 효용 상위 30이 범용 라이브러리(joblib·pandas·scikit-learn·napari)로 채워졌고 동반 코드(K1)는 상위 30에 0편. 점수식이 "유명한 범용 도구"를 올린다.
- 사용자 결정: 모두에게 같은 점수를 매기지 말고 방향을 나눠 방향별로 10개 이내를 고른다. 초록을 대량으로 읽고 그 안에서 핵심을 더 읽어 판별한다.
- 방향 6개: D1 질문형 · D2 방법형 · D3 자원형 · D4 벤치마크형 · D5 연장형 · D6 모델형. 신호 규칙은 `work/scripts/direction_pool.py` 머리말.
- 풀: 동반 코드(K1·K2) 붙은 논문 1,840편 → 방향별 상위 70편, 중복 합쳐 360편(`work/results/2026-12-15_directions/`). 초록 360편 전부 판독, 후보 29개 저장소는 메타데이터·파일 구성·README까지 확인.
- 결과: [prior-research_directions.md](prior-research_directions.md). 전공 접점 두꺼운 순서는 D3(Pakistan homLoF·RGC-ME·1kGP ONT 구조변이) → D4(domainome 정답지) → D2(Locityper) → D5(GWAX 감사 틀).
- 남은 일: 고른 후보의 선행 점유 확인(`prior-art-first.md` 4축). 본문은 아직 읽지 않았다.

## 2026-12-14 — 목표 재설정: 분야 무관 코드 효용 분류 (Actions, 진행 중)

- 사용자 결정: 최종 산출물은 "내가 새 결과를 낼 코드 후보"(재현 가능 연구 목록이 아님). 분야가 아니라 활용성으로만 가른다.
- 바꾼 점: ① 대상을 R3·K1/K2 1,150편 부분집합에서 1단계 전 저장소 3,978개로 넓힘(재현 등급·동반 여부는 거름망이 아니라 정보 열). ② 분야 관련성 점수 삭제. ③ 핵심 축을 효용 경로로: U1 도구 적용 · U2 자원 재사용 · U3 부품 이식 · U4 분석 연장 · U5 재현 전용. ④ 라이선스(없으면 재사용 법적 근거 없음)·유지 상태 추가. 규칙: `work/scripts/utility_axes.py` 머리말.
- 원자료(S1~S3)는 그대로 재사용. semantic 실행(49294392417)은 취소하고 코드는 utility로 대체했다.
- 로컬 시험 6개: 복제·신호·점수·요약 생성 확인(23andMe/yhaplo U1² 0.85, 10XGenomics/HumanColonCancer_VisiumHD U5 0.25).
- 다음: 끝나면 Claude가 `top_digests.md`만 읽고 저장소별 "새 결과를 낼 구체적 길"을 판정. 주제로 좁히기 전 `prior-art-first.md` 절차로 선행 점유 확인.
- 작업 목록이 실패를 "대기"로 보이던 문제 수정: 큐가 있고 최근 실행이 실패면 "❌ 실패"와 알림.

## 2026-12-14 — semantic 실패 원인과 재실행

- 실행 49144731503이 23분 만에 실패: `johnsonandjohnson/deepcellmorpho` 복제가 300초 시간 초과로 `TimeoutExpired`를 냈고, 이를 잡지 않아 작업 전체가 멈췄다(결과 0). 하드웨어가 아닌 코드 결함.
- 수정: 복제 시간 초과·실패는 그 저장소만 건너뛴다(신호 없음으로 기록), 인증 프롬프트 차단. `queue/semantic.run`을 다시 푸시했다.

## 2026-12-14 — 동반 코드 의미 축 분류 (Actions, 진행 중)

- 사용자 정정: 궁금한 것은 설치 여부가 아니라 "이 코드로 내가 유의미한 새 결과를 낼 수 있나, 범용인가, 그 연구 전용인가, 떼어 쓸 부품이 있나". 설치·실행 시험은 취소하고 코드를 지웠다.
- 축(기본값, `work/scripts/semantic_axes.py` 머리말): ① 기여 유형(방법·도구/자원/벤치마크/발견) ② 범용성 0~10(배포 틀·진입점·문서·"내 자료" 안내·테스트·절대경로 없음·그림 스크립트 비중) ③ 외부 사용 증거(월 다운로드·포크·별·피인용 백분위) ④ 관련성(약물·PGx·인과 4, 통계유전·유전체 AI 3) ⑤ 개인 자원 가능 ⑥ 쓸 만한 부품(모델·자료 링크, 가중치, 자료 파일, 핵심 모듈, 워크플로).
- 판정은 결정적 신호까지만 기계가 한다. 의미 판단(새 결과를 낼 길, 떼어 쓸 부분)은 상위 50개 디지스트(`top_digests.md`)를 Claude가 읽고 쓴다.
- 대상: K1·K2 저장소. 얕게 복제해 읽기만 하고 실행하지 않는다.

## 2026-12-14 — 혼자 재현 가능한 연구 모음 검색

- "좋은 학술지 + 생의학 + 혼자 재현 가능"으로 거른 목록·DB는 못 찾음(GitHub 질의 17건, 웹 9건).
- 가까운 것: Code Ocean Open Science Library(실행 검증 캡슐 수천 개), 재현 확인 논문 묶음(CORE-Bench 90, ClaroAI-Bench 35, HeurekaBench 22), CODECHECK·ReproHack. PGx: Haibe-Kains 약물유전체 캡슐 약 18편.
- 기본값: 이들을 "재현 확인" 문으로 1단계에 합친다. 문서: [prior-research_existing-collections.md](prior-research_existing-collections.md).

## 2026-12-14 — 선행 작업 검색

- 같은 일을 통째로 한 작업은 못 찾음(웹 11건 검색, 심층 검색 진행 중). 조각: PMC 노트북 재실행(의존성 선언 15,817개 중 무오류 1,203개), paper-code-graph 공식 라벨, SoMeSci·Softcite 만든/쓴 라벨, HeurekaBench(Nature·Cell 22편).
- ReproScore(423개 저장소): 정적 준비도가 실행 성공을 거의 예측 못 함(AUC 0.536). R3는 거름망으로만, 순위는 자동 실행으로 매기기로 기본값 변경.
- 문서: [prior-research_prior-work.md](prior-research_prior-work.md).

## 2026-12-14 — 1단계 결과 분석

- 자동 R3·R3? 1,150편(연구 논문 8,039편의 14.3%) 중 동반 코드 유력(K1)은 460편(5.7%). 나머지는 남의 도구·출처 약한 저장소가 뽑힌 것. 기존 상위 30 중 K1은 16편.
- 판정기 빈틈: 동반/사용 미구분(선택 오류 92편), 자원 조건 미구현(GPU 언급 669편 통과), Science K1 0편(절 파싱 의심). NEJM·Lancet 1,031편 전부 R0.
- 분석: [prior-research_stage1-review.md](prior-research_stage1-review.md). 후보: `work/results/2026-12-13_top/companion_candidates.tsv`.
- 다음: T2 판독(K1 20·K3 10·K4 10) → 판정기 수정 후 S3·S5 재실행 → T3.

## 2026-12-13 — 1단계 결과 무효, S2부터 재실행

- 첫 본 실행의 summary는 **S2 8,039편 중 262편(3.3%, 전부 Nature 2023-12~2024-12)만으로 만들어졌다.** 진행 표시는 8,039/8,039였지만 `access.tsv`·`links.tsv`는 첫 체크포인트(262행) 뒤로 늘지 않았다(커밋 `7ddd325`~`e19fea2` 모두 263줄).
- 원인: 수집기가 TSV 핸들을 열어 둔 채 덧붙였고, 체크포인트의 `git pull --rebase`(그 사이 같은 브랜치에 다른 커밋이 푸시됨)가 파일을 새로 써서 핸들이 지워진 옛 파일을 가리켰다.
- 수정: `Table`이 체크포인트마다 열고-덧붙이고-닫고, 파일 키 집합이 메모리와 다르면 멈춘다(교체·축소 모의 시험 통과). `state.json`을 S1 완료로 되돌리고 `queue/top.run`을 다시 푸시했다. S1(15,407편)은 결함 전에 끝나 그대로 쓴다.
- 종전 summary의 R3 39편·상위 30은 버린다.

## 2026-12-13 — 1단계 시작

- 수집기 `work/scripts/collect.py`와 워크플로 `.github/workflows/prior-research-collect.yml`을 만들고 러너에서 1단계 본 실행을 걸었다. 진행: `work/results/2026-12-13_top/progress.md`.
- 로컬 시험(Nature Methods 2025-11, OpenAlex 33편): 참고문헌 20개 이상 25편, 코드 주소 13편, 자동 등급 R3 5 · R3? 2 · R2 1 · R1 5 · R0 12. 체크포인트 뒤 재실행이 끝난 6편을 건너뛰고 이어 감을 확인.
- 계획과 달라진 점: 설정은 YAML 대신 JSON(의존성 없음). 전문은 NCBI PMC efetch를 먼저 쓰고 Europe PMC는 보조 — 로컬에서 Europe PMC 전문 API가 60초 시간 초과. 1단계 P3의 ③ GitHub DOI 검색·④ Code Ocean은 아직 없다.
- 시험에서 본 한계: 비OA 논문은 참고문헌에 코드가 없으면 놓친다(예: cryo-EM 기초모델 논문 "코드 주소 없음"). 참고문헌 경유 저장소는 남의 도구일 수 있다(예: napari). 둘 다 T2 표본 판독에서 잰다.

## 2026-12-13 — 계획 개정: 우선 기준과 1단계

- 우선 기준(사용자 지정): ① 완전 재현 가능 ② 1등급 학술지 ③ 3년 이내(2023-12-13 이후). 앞 기준이 항상 우선.
- 1단계: 세 기준 교집합을 분야 구분 없이 먼저 찾는다. 게재처 9곳의 3년 치 논문 전수 → 코드(Zenodo 역추적 포함)·자료 접근 → 재현 등급 R0~R4 → 상위 후보 시험 재현.
- 재현 자원 범위: 내 PC·오래 돌리기·개인 장비 수준·무료 GPU·소액 클라우드 GPU까지 가능. 슈퍼컴퓨터·대규모 학습·기업 규모 토큰·고비용 실험은 불가.
- 2단계: 기존 분야별 계획을 문턱 완화해 그대로 진행.
- 상태: 여전히 계획만 있다.

## 2026-12-13 — 계획 작성

- 현재 상태: **계획 문서만 있다.** 수집 코드·결과 없음.
- 계획: [prior-research_plan.md](prior-research_plan.md). 수집은 GitHub Actions에서 코드로만 돌고, 결과는 파일에 쌓아 5분마다 커밋한다.
- 확인한 사실(계획서 각주): Papers with Code는 2025-07 종료(2차 자료), 아카이브는 Hugging Face에 보존. Springer Nature는 GitHub 링크만으로는 부족하다고 명시해 Zenodo DOI 추출이 필요. GitHub 호스트 러너 작업 한도 6시간, `schedule`은 기본 브랜치에서만 실행.
- 미확인: `workflow_dispatch` 자기 재호출이 main에 없는 워크플로에서 되는지, 공개 저장소 러너 무료 여부. 둘 다 구현 첫 시험 실행에서 확인한다(계획서 §8).
- 다음: 요청이 오면 계획서 §8 순서로 구현 → 시험 실행(N=20) → F1 PGx.
