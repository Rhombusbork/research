# 주제 04. PEAK 디지타이즈 검증과 파라미터 전파 — 실행 계획

토대 논문과 배경: [../../topics/03_peak_digitization_validation.md](../../topics/03_peak_digitization_validation.md)
브랜치: `study/peak-digitization` · 비용: $0 + LLM 사용료(PEAK가 그림 분류에 LLM을 쓴다, 액수 미확인) · 조건 통과 7/8

## 질문

1. PEAK를 PK-DB 수록 약물에 돌리면 사람 큐레이션 값과 얼마나 일치하는가
2. 로그 축에서 정확도가 떨어지는 이유에 규칙이 있는가
3. **디지타이즈 오차가 적합된 CL·Vd·반감기를 얼마나 바꾸는가** ← 이 주제의 유일한 독립 기여

질문 1·2는 디지타이저 벤치마크라는 **포화된 장르**에 들어간다
(DigitizerBench·PlotGround·멀티모달 LLM 차트 추출 벤치마크가 모두 2026년에 나왔다).
**질문 3을 제목에 둔다.**

## 세션 분할

---

### S1. 생사 판정 — PEAK가 도는가 (하루)

할 일:
1. PEAK 저장소를 찾는다. 논문에 "오픈소스·FAIR·CC0"라고만 적혀 있고 **주소를 아직 확인하지 못했다**
   - bioRxiv 초록·전문에서 Data/Code Availability를 찾는다.
     ※ bioRxiv 전문 페이지는 HTTP 403이다. API로 초록만 받을 수 있다:
     `https://api.biorxiv.org/details/biorxiv/10.64898/2026.11.28.769914`
   - GitHub 검색, Zenodo 검색, 저자명 검색을 순서대로 시도한다
2. 환경을 만들고 **테노포비르 코퍼스를 그대로 재현**한다. 논문 보고값과 대조:
   - 논문 153편 → 곡선 수준 기록 **217건**
   - 정확도 선형 **95.1%** / 로그 **87.3%** / 전체 **85.7%**
   - 반감기·AUC·Cmax 대 문헌값 **Pearson r > 0.93**
3. **LLM 호출 비용을 센다.** PEAK는 캡션·본문으로 그림을 분류하는 데 LLM을 쓴다

**완료 기준.** 재현 결과가 위 네 수치와 대조된 표로 있다.

**죽는 조건.** 저장소를 찾지 못하거나, 돌지 않거나, 217건 대비 **절반 미만**만 재현되면 멈춘다.
멈출 때는 사유를 [../../research-topics.md](../../research-topics.md)에 적는다.

4. **추가 과제 (S3·S4의 전제):** `resources/pkdb-dump/` zip의 `frontend/` 코드에서
   웹 UI가 outputs·timecourses를 받는 실제 API 호출을 찾는다.
   `pkdata/outputs`가 모든 필터에서 count=0이므로 (CONTEXT.md), 이 경로가 없으면 S3·S4가 성립하지 않는다.
   찾으면 `work/results/s1_outputs_route.md`에 문법과 예시 응답을 적는다

**산출물.** `work/results/s1_reproduce.md` · `work/results/s1_cost.md` · `work/results/s1_outputs_route.md`

---

### S2. 대상 논문 집합 만들기 (하루)

**교집합이 아니라 새로 돌린다.** 테노포비르는 PK-DB에 없으므로 교집합이 0이다.

할 일:
1. PK-DB에서 **그림과 수치 데이터가 둘 다 있는 오픈액세스 논문**을 고른다
   (PlotGround의 설계를 따름: 그림과 원자료가 둘 다 있는 것을 정답지로 삼는다)
2. 후보 약물 (output 수): 카페인 9,396 · 파라세타몰 7,695 · 미다졸람 4,201 ·
   오메프라졸 2,683 · 덱스트로메토르판 2,472 · 코데인 2,462 · 심바스타틴 1,938 · 글리메피리드 1,584
3. **축 종류로 층을 나눈다.** 로그 축이 흔한 약물과 선형 축이 흔한 약물.
   질문 2가 로그 축 열화이므로 이 층이 필수다
4. 각 논문 PMID로 PMC 오픈액세스 여부를 확인한다.
   Europe PMC `fullTextXML`과 그림 접근 가능성을 함께 본다
5. 목표 규모: **논문 40편 이상.** 20편 미만이면 질문 3의 추정이 불안정하다 [추론]

**완료 기준.** 논문 목록에 PMID·약물·축 종류·PK-DB study_sid가 채워졌다.

**죽는 조건.** 그림·수치가 둘 다 있는 오픈액세스 논문이 **20편 미만**.

**산출물.** `work/data/target_papers.tsv` · `work/results/s2_verdict.md`

---

### S3. 추출과 일치도 (이틀)

할 일:
1. PEAK를 S2 논문 집합에 돌린다
2. **점 수준 일치도**: 농도·시간 쌍의 상대오차 분포. **축 종류별로 분리**해 보고
3. **파라미터 수준 일치도**: 반감기·AUC·Cmax를 PK-DB 값과 대조 (논문의 r > 0.93과 비교 가능하게)
4. 실패 사례를 버리지 말고 **분류한다**: 그림 분류 실패 / 축 인식 실패 / 곡선 분리 실패 / 단위 오류
5. DigitizerBench의 **FPC-NRMSE**와 비교 가능한 형태로 점 오차를 함께 보고한다
   (참고값: WebPlotDigitizer 0.164 · PlotDigitizer Pro 0.097 · LinePilot 확장 0.081 · Engauge 0.790)

**완료 기준.** 축 종류별 오차 분포와 실패 분류 표가 있다.

**산출물.** `work/results/s3_concordance.tsv` · `work/results/s3_failures.tsv`

---

### S4. 하류 전파 ★핵심 (이틀)

**이 주제의 독립 기여다.** 점 오차가 파라미터 오차로 얼마나 번지는가.

할 일:
1. 같은 곡선을 두 출처(PEAK 추출 / PK-DB 큐레이션)에서 받아 **각각 적합**한다
2. 도구는 **하나만** 쓴다. mapbayr(CRAN) 또는 TenQSP-fit.
   **엔진 비교는 하지 않는다** — mapbayr 대 NONMEM이 4,000 프로파일에서 98% 동일하고
   불일치 10% 초과가 1% 미만이므로, 엔진은 변수가 아니다
3. CL·Vd·ka의 상대차를 센다
4. **핵심 수치: 점 수준 오차 대 파라미터 오차의 비율.**
   로그 축의 점 오차 12.7%(=100−87.3)가 파라미터로 가면 커지는가 작아지는가
5. 파라미터 추정 불확실성(표준오차)과 **두 출처 간 차이의 크기를 비교**한다.
   차이가 불확실성보다 작으면 "구별되지 않는다"가 결과다

**완료 기준.** 파라미터별 상대차 분포와, 추정 불확실성 대비 비율이 있다.

**산출물.** `work/results/s4_propagation.tsv` · `work/results/figs/` · `work/results/s4_findings.md`

---

### S5. 로그 축 열화의 기전 (선택, 하루)

할 일:
1. 로그 축 실패 사례의 그림 특성을 코딩한다: 축 범위 자릿수, 점 밀도, 겹친 곡선 수, 오차 막대 유무
2. 어떤 특성이 오차와 같이 가는지 본다. **인과 주장은 하지 않는다**
3. PEAK 논문이 설명하지 않은 부분이므로, 설명이 되면 그 자체가 기여다

**산출물.** `work/results/s5_logaxis.md`

---

### S6. 쓰기 (이틀)

할 일:
1. **제목에 질문 3을 둔다.** 질문 1·2는 전제로만 보고한다
2. 포화된 장르(DigitizerBench·PlotGround)와의 차이를 서론에서 한 문단으로 분명히 한다
3. 결과가 "파라미터 차이가 불확실성보다 작다"여도 보고한다.
   그것은 "디지타이즈 오차는 하류에서 무해하다"는 유용한 결론이다
4. 코드와 추출 결과를 Zenodo에 올린다

**산출물.** `work/results/draft.md`

---

## 쓸 자원

| 자원 | 위치·주소 |
|---|---|
| PEAK 논문 초록 (전문은 403) | `https://api.biorxiv.org/details/biorxiv/10.64898/2026.11.28.769914` |
| PK-DB API | `https://pk-db.com/api/v1/` (키 불필요) |
| PK-DB 물질 통계 800종 | [pkdb_substances_2026-12-05.tsv](../../resources/lit-sweep/combos/pkdb_substances_2026-12-05.tsv) |
| PK-DB 논문 전문 | `https://www.ebi.ac.uk/europepmc/webservices/rest/PMC7779054/fullTextXML` |
| Europe PMC 전문 (OA 논문) | `https://www.ebi.ac.uk/europepmc/webservices/rest/PMC<id>/fullTextXML` |
| LinePilot 저장소 | `github.com/RayanA07/LinePilot` (DigitizerBench 포함) |
| 접근성 실측표 | [db_access_2026-12-05.md](../../resources/lit-sweep/round1/db_access_2026-12-05.md) |

## 미해결

- **PEAK 저장소 주소** [모름] ← S1의 첫 작업. 논문에 오픈소스라고만 적혀 있다
- PEAK 실행의 LLM 비용 [모름] ← S1에서 센다. 이 주제가 "$0"이 아닐 수 있다
- PK-DB 수록 논문 중 PMC 오픈액세스 비율 [모름] ← S2가 답한다
