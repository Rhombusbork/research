# 다음 세션 두 개 — 붙여 넣을 지시문

2026-12-16 작성. 새 세션을 열고 아래 상자 하나를 그대로 붙여 넣는다. 두 세션은 서로 다른 파일을 고치므로 동시에 돌려도 충돌하지 않는다.

## 세션 1 — 사례 수집 계속

```text
resources/precision-oncology/cases.md 의 사례 수집을 이어서 해 줘.
- 목표: "새 실험 없이 남이 만든 자료를 분석해 학술지에 실린 연구"를 더 모은다. 지금 41건(§1 공개 18 · §2 혼합 9 · §3 기관 자체→공개 5 · §4 유료·신청 9).
- 방법: 후보 제목을 scripts/titles.txt에 넣고 scripts/pm.py(PubMed 서지 확인) → scripts/da.py(PMC 전문의 Data availability 추출)로 확인한다. 기억으로 학술지·연도를 쓰지 않는다. 근거 칸은 📄/🧾/🧠로 표시.
- 넓힐 방향: 2024~2026년 사례, 면역항암제 밖(표적치료·화학요법·약물유전), 중위 학술지, 한국 연구자 사례, cBioPortal·GENIE·MSK-CHORD·DepMap 자료를 쓴 논문.
- 그다음 cases.md §6 체계 검색(빈도 측정)을 실행한다: 검색식 고정 → 학술지 층별 무작위 표본(층당 20편 상한) → 자료 공개 문구로 §1~§4 분류 → 층별 비율.
- 끝나면 §5 관찰을 새 숫자로 고친다. 커밋·푸시.
```

## 세션 2 — 다른 분야 탐색

```text
field-scoring-plan.md 를 따라 분야 탐색을 이어서 해 줘.
1. 정밀종양학(임상유전체 공개 자료 2차 분석)을 F31로 추가해 §6 순서대로 채점한다. 씨앗 출처: 지도교수 제공 리뷰(Wolde 외 2025, MedComm 6:e70243). 이미 모은 근거는 resources/precision-oncology/ 에 있다(특히 cases.md).
2. resources/field-scoring/fields.tsv 에서 축 D가 '—'로 멈춘 분야 중 측정 가능한 것을 마저 잰다(분야당 웹 검색 4건 상한).
3. §9대로 축별 상위를 뽑아 표로 보여 준다(합산 금지). 어느 축을 10점으로 둘지는 내가 정한다.
4. 내가 고른 분야 하나에 §10 심층 평가 9단계를 적용한다. 정밀종양학 폴더(resources/precision-oncology/)가 그 형식의 시범이다.
설명할 때는 background-knowledge-method.md §0(용어 먼저, 아래부터 쌓기)을 따른다.
```

## 이 세션에서 끝낸 것 (넘겨줄 상태)

| 파일 | 상태 |
|---|---|
| `tools-explainer.md` | 측정 원리(0.5절)~13단계 직관 설명 완료 |
| `tools-catalog.md` | 도구 전부, 링크 118개 점검 |
| `requirements-and-costs.md` · `compute-options.md` | 메모리·가격·클라우드·외장 GPU 비교 완료 |
| `environment.yml` | 설치 완료(`micromamba run -n precision-oncology …`) |
| `cases.md` | 41건, 체계 검색(§6) 미실행 |
| `field-scoring-plan.md` §10 | 심층 평가 9단계 추가, 정밀종양학은 채점표에 아직 없음 |
| `C:\Users\user\.wslconfig` | 메모리 12GB 설정 — `wsl --shutdown` 후 적용, 아직 미적용 |

남은 사용자 몫: 교수님께 정밀종양학 방향을 여쭐지, KISTI 연구실 배정이 있는지 확인.
