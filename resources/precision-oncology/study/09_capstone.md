# 09 종합 — LORIS를 공개 자료로 재현

개념 00~08을 마친 뒤 한 편을 처음부터 끝까지 따라가 전체 흐름으로 묶는다.
원문: Chang 외 2024, *Nat Cancer*, PMID 38831056, PMC11962634. 전문 XML은 `sources/PMC11962634.xml`(로컬). 아래 숫자는 모두 이 원문의 Methods·Results에서 옮겼다(2026-12-17 확인).

## 왜 LORIS인가
- 자료가 전부 공개다. 저자가 정리한 자료와 코드가 Zenodo(doi:10.5281/zenodo.11186449)와 GitHub(rootchang/LORIS)에 있다 [근거: 원문 Data/Code availability].
- 쓰는 개념이 이 과정 그대로다: 01 공개 자료 → 04 로지스틱 LASSO·교차검증·ROC → 02 생존 → 08 랜덤 포레스트 비교.
- 노트북 CPU로 된다. 표 하나(수천 행 × 수십 열)에 회귀를 돌리는 일이기 때문이다 [추론: 집단 크기 최대 1,479명, 지표 6~16개라는 사실에서].

## 재현 원칙
1. **원문 Methods만 보고 먼저 짠다.** 저자 코드는 숫자가 안 맞을 때 원인을 찾는 데만 연다. 처음부터 저자 코드를 돌리면 "실행"이지 재현이 아니다.
2. 원문 숫자와 다르면 지우지 않고 9단계 기록에 남긴다.
3. 원자료는 커밋하지 않는다. 내려받기 스크립트만 커밋한다.

## 자료 지도
**자료는 한 파일이다.** 저자 GitHub의 `02.Input/AllData.xlsx`(839 KB)에 집단 10개가 시트별로 이미 정리돼 있다(2026-12-17 받음, `capstone/data/raw/`, 커밋 안 함). Zenodo는 이 망에서 403으로 막혔지만 필요 없다.
받기: `curl -L -o AllData.xlsx https://raw.githubusercontent.com/rootchang/LORIS/main/02.Input/AllData.xlsx`

| 시트 | 인원 | 쓰임 |
|---|---|---|
| Chowell_train | 964 (2015 73 · 2016 314 · 2017 577명) | 범암종 모형 학습 |
| Chowell_test | 515 (2018) | 범암종 시험 |
| MSK1 · MSK2 | 453 · 104 | 범암종 시험 (MSK2는 학습에 없던 CNS·원발 불명) |
| Kato_panCancer · Pradat_panCancer | 35 · 57 | 범암종 시험 |
| Shim_NSCLC · Vanguri_NSCLC · Ravi_NSCLC | 198 · 246 · 309 | 비소세포폐암(NSCLC) 전용 모형 시험 |
| MSK_nonICB | 841 | 예후 대조 (면역항암제 없이도 점수가 생존을 가르나). 저자 LORIS 값 열 포함 |

파일 상태(확인함): 지표 6개(`TMB`, `Systemic_therapy_history`, `Albumin`, `NLR`, `Age`, `CancerType` + 원-핫 `CancerType1~18`), 반응(`Response`), 생존(`PFS/OS_Months·Event`), 투여 연도가 열로 있다. 훈련 시트에 결측 0. TMB 자르기는 **안 돼 있다**(최댓값 178.2) — 코드에서 한다. Kato·Ravi의 NLR·알부민은 이미 채워져 있다.

## 단계

### 1. 자료 받기와 개수 맞추기 (개념 01)
- `AllData.xlsx` 한 파일을 받는다(위 curl 한 줄, `capstone/data/get_data.sh`).
- 시트별 인원, 암종 수, 반응자 비율을 센다. 훈련 반응률은 0.29(확인함).
- **맞춰볼 수:** 전체 투여자 2,881명, 반응 825명(약 29%), 18개 고형암. Chowell 1,479명, 16개 암종.

### 2. 지표 정의와 전처리 (개념 04)
- 지표 6개: TMB, 이전 전신치료 이력(PSTH: 항암화학·표적치료를 받았으면 1), 혈중 알부민, NLR(호중구/림프구 비), 나이, 암종(원-핫 16개).
- 결과 변수: RECIST 1.1에서 CR·PR은 반응(1), SD·PD는 무반응(0).
- 극단값 자르기: TMB 50, NLR 25, 나이 85에서 자른다.
- 표준화: 학습 전에 z-점수로 바꾼다(나무 모형은 원래 값 그대로 쓴다).
- 결측: Kato·Ravi에는 NLR·알부민이 없어 Chowell 훈련 평균으로 채웠다. 원문은 "3.8과 6.2를 각각"(NLR, 알부민 순)이라 썼지만 **실제는 알부민 3.8, NLR 6.2**다. 훈련 평균이 알부민 3.81, NLR 6.17이고 파일의 채움값도 그렇다(2026-12-17 확인). 원문 문장의 순서 오류다.
- 플랫폼 맞추기: 전장 엑솜(WES) TMB는 $\text{TMB}_{\text{MSK}} = 1.05 \times \text{TMB}_{\text{WES}} / S$ 로 바꾼다($S$ = 엑솜 길이, Mb). 이 식은 Shim·Ravi·Pradat에 쓴다. Vanguri의 dNLR은 $\text{NLR} = 2 \times \text{dNLR}$ 로 바꾼다.

### 3. 훈련/시험 분할 (개념 08)
- 무작위가 아니라 **시간**으로 나눈다: 2015~2017 투여자는 훈련(964명), 2018 투여자는 시험(515명). 원문은 TRIPOD 지침을 근거로 시간 분할이 무작위 분할보다 강한 검증이라고 쓴다.
- **맞춰볼 수:** 964 / 515.

### 4. 모형 맞추기 (개념 04)
- 하이퍼파라미터 찾기: scikit-learn `LogisticRegression(solver="saga", penalty="elasticnet", class_weight="balanced")`에 `RandomizedSearchCV`, 5겹 교차검증, 기준 AUC. 탐색 범위: l1_ratio 0~1(0.1 간격), C $10^{-3}$~$10^{3}$(로그 간격 1), max_iter 100~1,000.
- 원문의 최적값: **l1_ratio = 1(순수 LASSO), C = 0.1**, max_iter 100.
- 계수: 5겹 교차검증을 2,000번 반복해 얻은 10,000개 모형의 계수 평균을 쓴다.
- **맞춰볼 식** (원래 단위로 되돌린 계수):

$$\text{LORIS} = \frac{1}{1+e^{-S}}$$
$$S = 0.0371\,\min(\text{TMB},50) - 0.8775\,\text{PSTH} + 0.5382\,\text{Alb} - 0.033\,\min(\text{NLR},25) + 0.0049\,\min(\text{Age},85) + \text{CTCT} - 2.0886$$

  CTCT(암종 보정항)의 예: 췌장 −1.1169, 신장 +0.5451, 식도 +0.55. 전체 16개 값은 원문 Methods에 있다.
- 우리 계수는 z-점수 단위로 나오므로 원래 단위로 되돌려야 비교할 수 있다: $\beta_{\text{raw}} = \beta_z / \sigma$, 절편은 $\beta_0 - \sum \beta_z \mu / \sigma$.
- 확인할 것: 같은 하이퍼파라미터에서 계수 부호와 크기 순서(TMB > PSTH > 알부민 > NLR > 나이 > 암종)가 같은지.

### 5. 판별 성능 (개념 04 · 08)
- 훈련 자료 안에서 5겹 교차검증 2,000회 반복. 지표는 AUC, AUPRC, 정확도, F1, MCC, 균형 정확도. 학습 점수와 검증 점수의 차이도 기록한다(과적합 크기).
- 시험 집단(Chowell 시험, MSK1, MSK2, Kato, Pradat)에서 AUC는 부트스트랩 1,000회로 95% 신뢰구간을 낸다. TMB 단독과는 DeLong 검정으로 비교한다.
- 이분화 기준값: LORIS 0.5(훈련 자료에서 Youden 지수 최대), TMB 10 mut/Mb.
- **맞춰볼 수:** LLR6의 AUC는 TMB보다 15~68%, RF6보다 1~39% 높다. 점수 고/저 사이 반응 오즈비는 1.4~4.1. 집단별 AUC 값은 본문에 없고 그림 2a에만 있으므로 그림에서 읽거나 Source data를 쓴다.

### 6. 생존 (개념 02 · 00)
- 분석 대상: Chowell 시험 + MSK1(원문 그림 3·4).
- LORIS 0.5로 나눠 Kaplan–Meier 곡선을 그리고, 단변량 콕스로 HR을 낸다(R `survival::coxph`).
- **맞춰볼 수:** 전체생존(OS) HR 3.2 (95% CI 2.6–3.9), 무진행생존(PFS) HR 2.6 (2.2–3.0). 비교 대상인 TMB 10 기준은 OS HR 1.3 (1.1–1.6).
- 암종별 다변량 콕스: 나이, 약 종류, 투여 시작 연도로 보정한다. 이때 LORIS는 암종 안 50백분위, TMB는 암종 안 상위 20%로 나눈다.
- 단조성: LORIS 값 $x$마다 $x\pm0.05$ 구간의 반응률을 부트스트랩 1,000회로 구한다. 원문 결과는 반응률이 0%에서 100%까지 단조롭게 오른다는 것이다.
- 백분위 6구간 중 최하위(0~10%)와 최상위(90~100%) 사이 OS HR은 7.8 (4.9–12.4).

### 7. 랜덤 포레스트와 비교 (개념 08)
- RF16(Chowell 원래 설정): n_estimators 1,000, max_depth 8, min_samples_leaf 20, min_samples_split 2. 16개 지표이 다 있는 Chowell 훈련 자료에서만 돌릴 수 있다.
- RF6(지표 6개): n_estimators 900, max_depth 8, min_samples_leaf 8, min_samples_split 20. 이분화 기준값 0.27.
- 확인할 것: RF16은 훈련 AUC가 LLR6보다 높지만 시험에서 떨어지는지(원문의 과적합 주장). RF16 점수가 0~0.6 사이에 몰리는지.

### 8. 외부 검증과 예후 대조 (개념 04 · 02)
- 4단계의 고정된 식을 그대로 적용한다. 시험 자료로 다시 맞추지 않는다.
- 범암종 외부 집단: MSK2, Kato, Pradat.
- NSCLC 전용 모형: Chowell NSCLC 324명으로 학습한다(PD-L1 포함, 기준값 0.44). Shim·Vanguri·Ravi에 적용한다. Vanguri는 cBioPortal에서 받을 수 있다.
- 예후 대조: 비투여 841명에서 0.5~3년 OS AUC가 **0.60–0.61**로, 투여군의 **0.73–0.83**보다 낮은지 본다. 낮다면 점수가 "그냥 예후가 좋은 사람"이 아니라 "면역항암제가 듣는 사람"을 가린다는 원문 주장을 받쳐 준다.

### 9. 차이 기록
원문과 다른 숫자마다 원인 후보를 적는다: 전처리 순서, 결측 채움값, 난수 시드, 라이브러리 버전(원문은 scikit-learn 1.2.1, Python 3.9, R 4.1). 차이가 크면 그때 저자 GitHub 코드를 열어 해당 줄을 대조한다.

## 범위와 순서
- **핵심 (1~6단계, Chowell만):** 자료 받기 → 전처리 → 시간 분할 → LLR6 계수 → 시험 AUC → 생존. 이것만으로 "원문 식과 주요 HR이 재현되나"에 답이 나온다.
- **확장 (7~8단계):** RF 비교, 외부 집단 7곳, NSCLC 모형, 비투여 대조. 집단마다 형식이 달라 자료 정리가 대부분이다.
- 걸리는 시간은 핵심이 하루 안팎, 확장까지 2~4일로 예상한다 [추론: 자료가 정리된 표로 공개돼 있고 계산이 작은 회귀라는 사실에서. 직접 해 본 적은 없다]. 가장 오래 걸리는 계산은 10,000번 학습과 부트스트랩인데, 지표 6개 로지스틱이므로 분 단위로 끝날 것이다 [추론].

## 산출
**간결본: [capstone/loris_summary.md](capstone/loris_summary.md)** · 진행 기록(한 일·개념·핵심 값·계산 흐름): [capstone/loris_report.md](capstone/loris_report.md) · 결과: [capstone/loris_results.md](capstone/loris_results.md) · 원문과 다른 점: [capstone/diff.md](capstone/diff.md)

`resources/precision-oncology/study/capstone/` 아래에 둔다.
- `data/get_data.sh`: 내려받기 스크립트
- `01_prep.py`: 1~3단계
- `02_fit.py`: 4~5단계
- `03_survival.R`: 6단계
- `04_ext.py`: 7~8단계
- `diff.md`: 원문과 다른 점

## 다듬기 기록
- 2026-12-17: 용어 "특징"을 "지표"로 바꿨다(사용자 합의). 자료가 저자 GitHub의 한 파일(AllData.xlsx)에 다 있음을 확인하고 자료 지도를 바꿨다. 알부민·NLR 채움값 순서를 파일로 확인했다.
- 2026-12-17: 원문 Methods 전문에서 하이퍼파라미터, 전처리, 맞춰볼 수를 옮겨 단계를 구체화했다. 자료 받을 곳을 Zenodo로 바꿨다(시간 분할에 필요한 투여 연도가 거기에만 있다). Vanguri는 Synapse 말고 cBioPortal에서도 받을 수 있다.

## 확정
