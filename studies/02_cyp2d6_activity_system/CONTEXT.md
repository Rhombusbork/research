# 주제 02 — 맥락 (세션 시작 시 먼저 읽는다)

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

## 주제 02 전용 — 확정된 사실

### 이 주제의 n은 **연구 13개**다

`cyp2d6 genotype`(실제 디플로타입) 보유 연구만 활성 계산이 가능하다.
`cyp2d6 phenotype`(em/pm/um) 31개 연구는 **논문이 이미 범주로 보고한 것이라 입력이 못 된다**.

확인된 디플로타입 보유 연구 3건 (원자료에서 직접 읽음):

| study_sid | 연구 | group_count | 디플로타입 |
|---|---|---|---|
| PKDB00103 | Molanaei2010 | 9 / 9 / 2 | *1/*4, *1/*1, *4/*4 |
| 8823235 | **Tseng1996** | 8 / 12 / 12 | ***1/*1, *1/*10, *10/*10** |
| PKDB00111 | **Wu2014** | 10 / 10 / 9 | ***1/*1, *1/*10, *10/*10** |

나머지 10개는 `pkdb_genotype_rows.tsv`에서 `$6=="cyp2d6 genotype"`으로 뽑는다.

### 두 활성체계의 값 (Klima et al. 2026, PMC13755603 전문에서 직접 읽음)

| 대립유전자 | n | 빈도% | APA [95% CI] (주 추정치) | APA, 제한적 유전형 미고려 | **CPIC AV** |
|---|---|---|---|---|---|
| *9 | 313 | 2.21 | 52.1 [44.2–60.9] | 59.6 [50.0–68.8] | **0.25** |
| *10 | 1,038 | 7.31 | 23.2 [18.8–28.2] | 25.2 [20.3–30.1] | **0.25** |
| *41 | 1,076 | 7.58 | **16.2** [13.0–19.4] | 18.0 [14.4–21.6] | **0.25** |
| *17 | 170 | 1.20 | 29.4 [20.0–38.6] | 31.4 [21.9–42.4] | **0.5** |
| *29 | 69 | 0.486 | 29.1 [13.5–44.1] | 31.4 [14.6–48.8] | **0.5** |
| *7 | 48 | 0.338 | **16.2** [8.10–24.6] | 17.1 [3.40–36.2] | **0 (무기능)** |
| *3 | 143 | 1.01 | 0 | 0 | 0 |
| *4 | 2,171 | 15.3 | 0 | 0 | 0 |
| *5 | 543 | 3.83 | 0 | 0 | 0 |
| *6 | 119 | 0.838 | 0 | 0 | 0 |

본문 서술:
- ***2의 APA가 64.2%, *35가 68.3%** (AV=1인데)
- **복제 1개 추가는 첫 복제의 68% 활성.** AV가 가정하는 2배가 아니다
- 제한적 유전형 판정(대립유전자를 *1로 오분류)을 무시하면 APA가 **1.1배 과대추정**된다
- CEPAM = 타목시펜 치료 환자 **>7,000명 / 31개 연구**. 기질은 타목시펜과 Z-엔독시펜

### 비순환이 성립하는 이유

**타목시펜은 PK-DB에 없다** (물질 통계 직접 조회). APA가 타목시펜에서 추정됐으므로,
PK-DB의 다른 기질(덱스트로메토르판·코데인·메토프롤롤)에 적용하는 것은 **약물을 바꾼 외부 검증**이다.

### 조건 ③은 하향됐다

Europe PMC 건수: CYP2D6 활성값 **재배정·재보정 제안 논문 139편** · 코데인+활성점수 219편 ·
덱스트로메토르판+활성점수 131편 · 메토프롤롤+활성점수 106편 · **"CEPAM" 5편**

→ 질문의 종류는 활발히 연구되고 있다. 비어 있는 것은 **"이 특정 2026년 표를 다른 기질로 검증한 것"**뿐이다.
**발견이 아니라 재현·확장이다.** 글을 쓸 때 이 위치를 정확히 잡는다.

### 참고: 활성점수의 원안이 미뤄둔 것

Gaedigk et al. 2008이 활성점수를 도입할 때 검증 규모는 대립유전자 25종 이상·피험자 672명
(주로 백인과 아프리카계 미국인)이었고, 저자들이 **"다른 CYP2D6 기질과 추가 인종집단에서
전향적 평가가 필요하다"**고 적었다. 이 주제가 18년 뒤 그것을 시도한다.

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

---

## 2026-12-07 S2 갱신 — 내 기록의 오류 둘을 고쳤다

전문: [work/results/s2_tables.md](work/results/s2_tables.md)

1. **열 이름 오류.** CEPAM Table 2의 두 번째 추정 열은 **"편향보정"이 아니다.**
   `Considering limited genotyping`(주 추정치)과 `Not considering limited genotyping`(괄호=RSE) 두 열이다
2. **가장 큰 불일치 대립유전자를 잘못 짚었다.** "*41과 *9에서 차이가 온다"고 반복했는데,
   실제로는 ***2가 −35.8%p로 가장 크다**(AV 1.0인데 APA 64.2%). *2는 CEPAM 코호트 빈도 13.4%로 두 번째로 흔하다

전체 비교표(27종)와 차이 계산: [work/data/activity_tables.tsv](work/data/activity_tables.tsv)

**방향이 거의 전부 음수다** → CPIC가 활성을 체계적으로 과대평가한다 [추론]. 예외는 *9(+27.1)와 *7(+16.2).

**CPIC 번역표를 API가 완성품으로 준다**: `work/data/cpic_cyp2d6_diplotype.tsv` 16,836행에
`totalactivityscore`·`generesult` 포함. 손으로 계산하지 않는다.

**S3 전제 통과:** 13개 연구가 쓴 대립유전자 16종 **전부** CEPAM 27종 안에 있다.
그리고 **불일치 1위 *2가 이 데이터셋에서 3번째로 흔하다**(23회).
단 CEPAM은 CPIC 208종 중 **13.0%**만 다룬다 — 일반화 제약으로 보고한다.
