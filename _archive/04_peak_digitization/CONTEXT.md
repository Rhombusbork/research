# 주제 04 — 맥락 (세션 시작 시 먼저 읽는다)

브랜치: `study/free-topics` (세 주제가 같은 브랜치에 있다. 자기 폴더 밖은 건드리지 않는다)

## 공통 — 확정된 사실 (다시 조사하지 않는다)

### PK-DB 규모 (2026-12-05~06 실측)

| 단위 | 수 |
|---|---|
| studies | **803** |
| groups | 2,418 |
| individuals | **17,242** |
| `pkdata/groups` 평면 행 | **20,727** |
| 물질 | **800종** |
| output 합 | **132,170** (물질 통계 기준) |
| output 300건 이상 물질 | **81종** |

### PK-DB 유전형·표현형 재고 (전량 집계)

원자료: `resources/lit-sweep/round2/pkdb_genotype_rows.tsv` · 스크립트: `resources/lit-sweep/scripts/pkdb_count.py`

**476행 / 고유 연구 85개 / group_count 합 11,059명**

| 측정유형 | 행 | 연구 |
|---|---|---|
| cyp2d6 phenotype (em/pm/um 범주) | 137 | 31 |
| **cyp2d6 genotype (디플로타입)** | **85** | **13** |
| SLCO1B1 genotype | 61 | 11 |
| cyp2c9 genotype | 50 | 14 |
| metabolic phenotype | 24 | 8 |
| nat2 phenotype | 24 | 2 |
| ABCB1 genotype | 17 | 3 |
| cyp3a5 genotype | 17 | 4 |
| cyp2c19 phenotype | 16 | 7 |
| cyp2c19 genotype | 12 | 5 |
| cyp3a4 genotype | 8 | 2 |
| ABCC2 / ABCG2 / CYP1A2 / CYP2B6 / cyp2d6 variant | 13 | — |

### ★ 공통 장애물 — 관측 PK 값에 접근할 수 없다

`resources/pkdb-dump/README.md`에 전문. 요약:
- `pkdata/outputs`·`pkdata/timecourses`가 **모든 필터에서 count=0**
- `studies/<sid>/`는 `output_count`는 주지만 `outputs` 필드는 **null**
- Zenodo 24585241은 **소스 코드**(데이터 아님)
- **남은 경로:** zip의 `frontend/` 코드에서 웹 UI의 실제 호출을 찾는다 → `backend/` 뷰셋 필터 정의 → 웹 UI 네트워크 관찰 → 저자 문의

### 열려 있는 API (키 불필요, 실측)

```
PK-DB            https://pk-db.com/api/v1/            (studies, groups, individuals,
                                                       info_nodes, statistics/substances,
                                                       pkdata/groups 는 동작)
Europe PMC 전문   https://www.ebi.ac.uk/europepmc/webservices/rest/PMC<id>/fullTextXML
Europe PMC 검색   https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=...&format=json
PubMed           https://eutils.ncbi.nlm.nih.gov/entrez/eutils/
bioRxiv/medRxiv  https://api.biorxiv.org/details/<server>/<doi>
CPIC             https://api.cpicpgx.org/v1/
ClinPGx          https://api.clinpgx.org/v1/
Crossref         https://api.crossref.org/works
Zenodo           https://zenodo.org/api/records/<id>
```

**막힘:** bioRxiv 전문(403) · Wiley(403) · Springer(303) · **PharmVar API(401, 키 필요)** · GWAS Catalog REST(410 폐지) · OpenAlex·Semantic Scholar(429)

전체 실측표: `resources/lit-sweep/round1/db_access_2026-12-05.md`

### 작업 규칙

- 근거 꼬리표를 항상 붙인다: **[근거]** 출처 직결 / **[추론]** 근거 있는 사실에서 추론 / **[모름]**
- 비판은 사용자가 요청할 때만. 단 **전제를 깨는 사실은 한 줄로 즉시 보고**한다
- 긴 수집 작업은 **증분 저장**한다. 끝에 한 번 출력하면 시간 초과로 전부 잃는다 (이 저장소에서 3번 반복된 실수)
- 결과를 보고 분류·판정 규칙을 바꾸지 않는다. 규칙을 먼저 파일에 고정한다

---

## 주제 04 전용 — 확정된 사실

### ★ 이 주제는 "$0"이 아닐 수 있다

PEAK는 **캡션과 본문을 LLM으로 읽어 그림을 분류한다.** 그 비용을 아직 세지 않았다 [모름].
S1에서 비용을 센 뒤에야 무료라고 말할 수 있다.

### ★ 공통 장애물이 S3·S4를 막는다

관측 PK 값(`outputs`·`timecourses`)이 리스트 API로 나오지 않는다.
**S1에서 이 문제를 먼저 풀어야 S3·S4가 성립한다.**
가장 유망한 경로는 `resources/pkdb-dump/` zip의 `frontend/` 코드에서
웹 UI가 outputs를 받는 실제 호출을 찾는 것이다 (Vue 103개 / TS 298개 파일).

### PEAK 보고값 (재현 대조용)

bioRxiv 2026-11-28, doi `10.64898/2026.11.28.769914`
- 테노포비르 함유 처방 오픈액세스 논문 **153편 → 곡선 수준 PK 기록 217건**
- 디지타이즈 정확도: 선형 **95.1%** / 로그 **87.3%** / 전체 **85.7%**
- 반감기·AUC·Cmax 대 문헌값 **Pearson r > 0.93**
- 라이선스: 오픈소스 · FAIR · **CC0**
- **저장소 주소를 아직 찾지 못했다** [모름]. bioRxiv 전문은 403이므로 API로 초록만 받을 수 있다:
  `https://api.biorxiv.org/details/biorxiv/10.64898/2026.11.28.769914`

### 교집합 설계는 0이다

**테노포비르가 PK-DB에 없다** (물질 통계 직접 조회. 엠트리시타빈도 없다).
따라서 "두 데이터셋 교집합"이 아니라 **PEAK를 PK-DB 약물에 새로 돌려야 한다**.

### 후보 약물 (PK-DB output 수)

| 물질 | output | intervention |
|---|---|---|
| caffeine (137X) | 9,396 | 150 |
| paracetamol | 7,695 | — |
| midazolam | 4,201 | — |
| omeprazole | 2,683 | 99 |
| dextromethorphan | 2,472 | 47 |
| codeine | 2,462 | 18 |
| simvastatin | 1,938 | 48 |
| glimepiride | 1,584 | 44 |
| metoprolol | 1,087 | 47 |

전체: `resources/lit-sweep/combos/pkdb_substances_2026-12-05.tsv` (물질 800종)

### 엔진은 변수가 아니다 — S4에서 도구를 하나만 쓰는 근거

mapbayr 대 NONMEM: 모델당 프로파일 4,000개 시뮬레이션에서 **98% 동일**,
불일치(Δθ>10%) **1% 미만**. 공개 모델에서는 차이 0.1% 미만이 100%.
nlmixr2 대 NONMEM도 비교 가능한 MAP 추정값과 동일한 해석.
→ **엔진 비교는 하지 않는다.** 입력 데이터가 변수다.

### 질문 1·2는 포화 장르다

2026년에 나온 디지타이저 벤치마크:
- **DigitizerBench / LinePilot** (arXiv 2609.19377) — FPC-NRMSE(낮을수록 좋음):
  WebPlotDigitizer **0.164** · PlotDigitizer Pro 0.097 · LinePilot 표준 0.101 ·
  **LinePilot 확장 0.081** · Engauge 0.790. 저장소 `github.com/RayanA07/LinePilot`.
  **단 선 그래프 벤치마크이고 약동학 곡선이 아니다**
- **PlotGround** (arXiv 2610.06825) — 실제 과학 그림과 **그 원자료**를 연결한 문항 약 1,100개.
  검증 시 사람이 WebPlotDigitizer로 참조값을 만들었다
- 멀티모달 LLM 차트 추출 벤치마크 (arXiv 2606.29808)
- WebPlotDigitizer 검증 전통은 **단일사례·막대·선 그래프**에서 왔다.
  **약동학 농도-시간 곡선(로그 축·희소 표본)은 비어 있다**

→ **질문 3(디지타이즈 오차의 파라미터 전파)만 독립 기여다. 제목에 그것을 둔다.**

### 하류 전파를 재는 도구

**TenQSP** (bioRxiv 2026-11-25, doi `10.64898/2026.11.25.769345`)
- 약동학 모델을 PDE로 직접 쓰는 오픈소스 Python. 동반 `TenQSP-fit`이 NONMEM 포맷에 적합
- 참조 모델 12개에서 검사 **78개 전부 통과**
- 고정 transit 체인이 총 지연을 **최대 39% 과대추정**. 분산을 추정하면 회복

대안: **mapbayr** (CRAN, mrgsolve 기반 MAP-BE) · posologyr (AGPLv3) · HMCtdm · AdDS

---

## 2026-12-07 갱신 — 관측값 접근 경로를 해부했다

**전문: [../../resources/pkdb-dump/pkdb_api_route.md](../../resources/pkdb-dump/pkdb_api_route.md)**

요약:
- PK-DB는 **2단계 검색**이다. `GET /api/v1/filter/?format=json&concise=false&<필터>` → `uuid`
  → `GET /api/v1/<endpoint>/?uuid=<uuid>&page=1&page_size=N`
- endpoint 매핑: measurements→`outputs`, timecourses→`subsets`(+`data_type=timecourse`)
- 필터는 Django 중첩, 값은 `__`로 연결: `studies__licence__in=open`,
  `studies__pkdb_id__in=PKDB00811`, `outputs__measurement_type_sid__in=thalf`
- **바로 호출하면 0이 나오는 이유는 `uuid`가 없어서였다**
- 실측: 전체 `outputs` **137,480** · `timecourses` **6,024**. open 라이선스만 하면 연구 88개 / outputs 14,853
- `groups/?uuid=…`는 **행이 정상 수신된다**(2,417건) ✓
- **그런데 `outputs/`·`subsets/`는 uuid를 줘도 count=0이다** ✗
- **라이선스 가설은 기각됐다**: `licence: open` 연구에서도 0이다
- 유력한 설명: **로그인 필요** [추론]. 프론트엔드에 `api/v1/auth/*`, `api/v1/me/*` 체계가 있다
- 다음 동작: pk-db.com 계정 생성(무료 여부 [모름]) 또는 저자 문의 또는 **원 논문에서 직접 읽기**
