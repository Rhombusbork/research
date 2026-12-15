# 주제 03 — 맥락 (세션 시작 시 먼저 읽는다)

> **2026-12-15 정정(S2).** 아래 "라이선스 게이트에 안 걸린다"는 **읽기에만** 해당한다. 유전형 보유 연구 85개는 **전부 `licence: closed` · `access: public`**이다(`work/data/study_access.tsv`, 전수). S6(데이터셋 공개)은 원 행이 아니라 파생 분류표로만 설계한다.
> 또 하나: 큐레이션 스키마의 **`source` 열은 API로 나오지 않는다** — "본문/표/그림" 축은 쓸 수 없다.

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

## 주제 03 전용 — 확정된 사실

### 이 주제는 공통 장애물에 걸리지 않는다

보고 **형식**만 세므로 `groups`와 `pkdata/groups`만 필요하고, 둘 다 열려 있다.
관측 PK 값(outputs)이 막혀 있는 것은 이 주제에 영향이 없다.

### 1차 자료가 이미 수집돼 있다

`resources/lit-sweep/round2/pkdb_genotype_rows.tsv` — 476행.
열: `page · study_sid · study_name · group_pk · group_count · measurement_type · choice · value`

### 핵심 관찰 — 같은 유전자를 두 형식으로 보고한다

| 유전자 | 범주(phenotype) | 디플로타입(genotype) | 비 |
|---|---|---|---|
| CYP2D6 | **137행 / 31연구** | 85행 / 13연구 | **범주가 2.4배** |
| CYP2C19 | 16행 / 7연구 | 12행 / 5연구 | 1.3배 |
| CYP2C9 | — | 50행 / 14연구 | 디플로타입만 |
| NAT2 | 24행 / 2연구 | — | 범주만 |

### 분모

PK-DB 전체 **803 studies 중 유전형 보유 85개 = 10.6%**.
유전자별 분모는 **기질-유전자 매핑**이 필요하다. CPIC API로 유전자-약물 쌍을 받는다.

### `*-not-reported` 어휘

`info_nodes` 검색에서 `cyp2d6-phenotype-not-reported`, `cyp2d6-variant-not-reported`가 **존재**하지만,
476행 집계에 **잡히지 않았다**. 실제 사용률이 0일 가능성이 있다 [추론]. S2에서 확인한다.

### ★ S1을 위한 결정적 자료 — 큐레이션 입력 형식 실물

`resources/pkdb-dump/` 의 zip 안에 **큐레이션 fixture가 들어 있다**:

```
tools/curation_testing/fixture/caffeine/Demo2020/characteristica.tsv
tools/curation_testing/fixture/caffeine/Demo2020/interventions.tsv
tools/curation_testing/fixture/caffeine/Demo2020/outputs_Tab2.tsv
tools/curation_testing/fixture/caffeine/Demo2020/subjects.tsv
tools/curation_testing/fixture/caffeine/Demo2020/timecourses_Fig1.tsv
tools/curation_testing/fixture/caffeine/Draft2021/...
```

**큐레이터가 무엇을 손으로 입력하는지 여기서 직접 볼 수 있다.**
`characteristica.tsv`에 `measurement_type`을 어떻게 적는지가 S1의 질문에 직접 답한다.
또 `backend/info_nodes/*.json` **2,410개**가 통제 어휘 전체이므로, 분류 체계의 원본이다.

### 성격

**자원·메타연구다.** 가설 검정이 아니다. 결론이 "재사용성이 낮다"로 수렴할 것이
거의 확실하므로 [추론], 기여를 **분류된 공개 데이터셋과 보고 체크리스트**에 둔다.

### 선례 — 같은 형식으로 보고할 비교 수치

Thompson et al. (via Brief Bioinform 2024, PMC11533111): PBPK 모델 **7,541건** 중
전체 방정식 공개 **31%(508건)**, 모델 코드 공개 **4.1%(68건)**.
소프트웨어 미명시 18%. 상위 소프트웨어 Simcyp 13.5% · ACSL 10.4% · MATLAB 7.2%.

Tiwari et al. (같은 논문 인용): BioModels의 ODE 모델 455개 중 **49%가 직접 재현 불가**.

Silva et al. 2022 (PMC10293961): 공개된 부프레노르핀 PBPK 모델 재현 실패,
정맥 청소율을 보고값의 **70%로** 예측. 같은 팀이 베타메타손은 재현 성공.
