# 선행연구 탐색 — 보고

## 2026-12-14 — 재사용 코드 분류·실행 시험 (Actions, 진행 중)

- 대상: 동반 코드 K1·K2 521행의 저장소. 정적 재사용 점수(0~10: 배포 3, 테스트 1.5, CI·문서·라이선스·최근 갱신 각 1, 릴리스·별 50개·설치 안내 각 0.5)와 종류(도구(배포)/도구(미배포)/분석 코드), 관심 태그(약물·PGx, 인과, 유전체 AI 등).
- 실행: Python 저장소 중 점수 상위 160개(README GPU 언급 2회 이하)를 새 가상환경에 설치 → import → CLI --help → pytest. 8개 병렬, 남의 코드를 돌리는 작업엔 토큰 없음. R 저장소는 다음 회차.
- 이것은 "논문 수치 재현"이 아니라 "지금 내가 설치해 쓸 수 있나"의 측정이다. 논문 수치 재현(T3)은 이 결과 상위에서 고른다.
- 한계: 배포 여부는 패키지 이름으로 PyPI 등을 조회해 같은 이름의 남의 패키지를 오인할 수 있다. 태그는 낱말 규칙이라 거칠다.
- 코드: `work/scripts/reuse_classify.py`, `work/scripts/exec_test.py`, `.github/workflows/prior-research-reuse.yml`. 결과: `work/results/2026-12-14_reuse/`.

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
