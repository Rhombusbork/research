# 다음 세션 세 개 — 붙여 넣을 지시문

2026-12-16 작성. 새 세션을 열고 아래 상자 하나를 그대로 붙여 넣는다. 세 세션은 서로 다른 파일을 고치므로 동시에 돌려도 충돌하지 않는다.

## 세션 1 — 사례 수집 계속

```text
resources/precision-oncology/cases.md 의 사례 수집을 이어서 해 줘.
- 목표: "새 실험 없이 남이 만든 자료를 분석해 학술지에 실린 연구"를 더 모은다. 지금 41건(§1 공개 18 · §2 혼합 9 · §3 기관 자체→공개 5 · §4 유료·신청 9).
- 방법: 후보 제목을 scripts/titles.txt에 넣고 scripts/pm.py(PubMed 서지 확인) → scripts/da.py(PMC 전문의 Data availability 추출)로 확인한다. 기억으로 학술지·연도를 쓰지 않는다. 근거 칸은 📄/🧾/🧠로 표시.
- 넓힐 방향: 2024~2026년 사례, 면역항암제 밖(표적치료·화학요법·약물유전), 중위 학술지, 한국 연구자 사례, cBioPortal·GENIE·MSK-CHORD·DepMap 자료를 쓴 논문.
- 그다음 cases.md §6 체계 검색(빈도 측정)을 실행한다: 검색식 고정 → 학술지 층별 무작위 표본(층당 20편 상한) → 자료 공개 문구로 §1~§4 분류 → 층별 비율.
- 끝나면 §5 관찰을 새 숫자로 고친다. 커밋·푸시.
```

## 세션 2 — 정밀종양학과 같은 계열의 분야만 좁게 탐색

범위(사용자 지정 2026-12-16): **소프트웨어 도구를 실제 생물 측정 자료(시퀀싱·질량분석·영상 등)에 적용하는 분야**만 본다.
`field-scoring-plan.md`의 넓은 30분야 채점과는 별개 작업이다 — 그 목록을 다시 채점하지 않는다.

```text
정밀종양학과 같은 계열 — "소프트웨어 도구를 실제 생물 측정 자료에 적용하는 분야" — 만 좁게 탐색해 줘.
field-scoring-plan.md 의 넓은 분야 채점(F01~F30)은 다시 하지 않는다.

1. 후보 목록은 내 연상이 아니라 외부 열거에서 뽑는다:
   Galaxy Training Network 주제 목록, nf-core 파이프라인 목록, 교수님 리뷰 2편(bioinformatics/01·02 정리)의 응용 분야.
   중복을 합치고, 사람·질병과 이어지는 응용 분야만 남겨 10±3개로 만든다. 각 줄에 어느 목록에서 왔는지 적는다.
2. 후보마다 같은 다섯 칸을 잰다(분야당 웹 검색 4건 상한, 숫자는 출처와 함께):
   ① 공개 가공 자료의 존재·규모(무엇을 누구나 받을 수 있나)
   ② 분석만으로 학술지에 실린 사례 — 공개 자료 / 유료·신청 자료 각각 2~3건(PubMed로 서지 확인)
   ③ 계산 자원 — 이 노트북(CPU, 메모리 12GB)으로 되는가, GPU·큰 메모리가 필수인가
   ④ 포화 신호 — 같은 틀의 복제 논문이 쏟아지는가
   ⑤ 약학과의 연결 — 약물·처방·약물 반응과 닿는가
   합산 점수는 만들지 않는다. 칸별로 표 하나.
3. 표를 보여 주면 내가 2~3개를 고른다. 고른 분야마다 field-scoring-plan.md §10 의 9단계로 심층 평가한다.
   resources/precision-oncology/ 가 그 형식의 시범이고, 정밀종양학은 이미 끝났으니 비교 기준으로 표에 함께 넣는다.
4. 산출 위치: resources/applied-omics-fields/ (목록·표), 심층 평가는 resources/<분야>/ . 커밋·푸시.
설명할 때는 background-knowledge-method.md §0(용어 먼저, 아래부터 쌓기)을 따른다.
```

## 세션 3 — 이 분야를 깊이 이해하기 (정련 학습법)

`~/study/system/method/1_정련.md`의 틀(원문 → 요약 v1 → 사용자가 다듬기 → "확정")을 연구 분야에 옮긴다. 시험 기출 대신 **사례 논문 원문**이 출처다.
주제 순서는 [tool-usage.md](tool-usage.md)의 사용 빈도를 따른다 — 자주 쓰는 것부터.

```text
정밀종양학을 정련 학습법으로 깊이 공부하고 싶어. ~/study/system/method/1_정련.md 의 틀(원문 → 요약 v1 → 내가 다듬기 → "확정")을 쓰되,
출처는 기출문제가 아니라 resources/precision-oncology/cases.md 의 사례 논문 원문이다.
- 주제 순서(tool-usage.md 빈도순): ① 공개 자료 꺼내기(TCGA·cBioPortal) ② 생존 분석(카플란-마이어·로그순위·콕스) ③ 비모수 검정과 다중검정 보정
  ④ 로지스틱·벌점 회귀 ⑤ 세포 구성 추정(xCell·CIBERSORT) ⑥ 유전자 집합 분석(GSEA·ssGSEA) ⑦ 세포주 자료(DepMap·GDSC) ⑧ 트리 계열 머신러닝.
- 주제마다: 그 도구를 실제로 쓴 사례 논문 한 편을 골라 해당 방법·결과 문단을 원문 그대로 보여 준다 → 요약 v1 → 내가 다듬는다 →
  "확정"하면 resources/precision-oncology/refined/<번호>_<주제>.md 에 저장. 가능하면 같은 공개 자료로 작은 재현(노트북에서, 환경 precision-oncology)을 붙인다.
- 설명은 background-knowledge-method.md §0(용어 목록 먼저 → 내가 모르는 것 표시 → 아래부터 쌓기, 결론은 끝)을 따른다.
- 진도는 resources/precision-oncology/refined/README.md 한 표로 관리하고, 주제마다 커밋·푸시.
```

## 이 세션에서 끝낸 것 (넘겨줄 상태)

| 파일 | 상태 |
|---|---|
| `tools-explainer.md` | 측정 원리(0.5절)~13단계 직관 설명 완료 |
| `tools-catalog.md` | 도구 전부, 링크 118개 점검 |
| `requirements-and-costs.md` · `compute-options.md` | 메모리·가격·클라우드·외장 GPU 비교 완료 |
| `environment.yml` | 설치 완료(`micromamba run -n precision-oncology …`) |
| `cases.md` | 81건, 체계 검색(§6) 실행 — S1 모집단 가중 15% |
| `field-scoring-plan.md` §10 | 심층 평가 9단계 추가. 좁은 계열 탐색(세션 2)도 이 9단계를 쓴다 |
| `C:\Users\user\.wslconfig` | 메모리 12GB 설정 — `wsl --shutdown` 후 적용, 아직 미적용 |

남은 사용자 몫: 교수님께 정밀종양학 방향을 여쭐지, KISTI 연구실 배정이 있는지 확인.
