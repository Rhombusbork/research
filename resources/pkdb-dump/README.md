# PK-DB 소스 저장소 사본

## 받는 법

```bash
curl -sL -o pkdb.zip \
  "https://zenodo.org/api/records/24585241/files/matthiaskoenig/pkdb-v0.12.20.zip/content"
```

Zenodo record 24585241 · v0.12.20 · 2026-11-27 · MIT · 20.1 MB · 3,862 파일
**zip은 커밋하지 않는다**(.gitignore). 필요하면 위 명령으로 다시 받는다.

## 들어 있는 것 — **데이터 덤프가 아니라 소스 코드다**

| 내용 | 수 | 쓸모 |
|---|---|---|
| `backend/info_nodes/*.json` | **2,410** | **통제 어휘 전체.** 주제 03의 분류 체계 원본 |
| `backend/*.py`, `python/src/pkdb/` | 511 py | API 구현. **엔드포인트 쿼리 문법의 정답이 여기 있다** |
| `frontend/**/*.vue`, `*.ts` | 103 vue / 298 ts | **웹 UI가 실제로 호출하는 API 경로.** outputs 조회 문법을 여기서 찾는다 |
| `tools/curation_testing/fixture/caffeine/*/` | TSV 11개 | **큐레이션 입력 형식 실물**: `characteristica.tsv`, `interventions.tsv`, `outputs_Tab2.tsv`, `subjects.tsv`, `timecourses_Fig1.tsv` → 주제 03의 "큐레이터가 형식을 바꾸는가"에 직접 답할 자료 |
| `python/src/pkdb/importers/datasets/releases.py` | — | PK-DB가 **외부 공개 데이터셋을 수입**한다: NCATS drugs.io, invivoPKfit(CRAN), nlmixr2data |

## 공통 장애물 — 관측 PK 값에 접근할 수 없다 (2026-12-06 실측)

| 시도 | 결과 |
|---|---|
| `pkdata/outputs/?page_size=1` | HTTP 200, **count=0** |
| `pkdata/timecourses/?page_size=1` | HTTP 200, **count=0** |
| 위 둘에 `study_sid` / `study` / `study_name` / `studies` / `sid` / `study_pk` 필터 | 전부 **count=0** |
| `outputs/?page_size=1` | **count=0** |
| `studies/PKDB00111/?format=json` | `outputs`·`timecourses`·`groups` 전부 **null**. 단 `output_count`·`timecourse_count`·`substances`·`groupset`·`individualset` 키는 존재 |
| Zenodo 24585241 | **소스 코드.** 데이터 아님 |

**즉 건수는 공개되는데 값은 리스트 API로 나오지 않는다.**

**남은 경로 (우선순위):**
1. **zip의 `frontend/` 코드에서 웹 UI가 outputs를 받는 실제 호출을 찾는다** ← 가장 확실
2. `backend/` 파이썬 뷰셋에서 필터 파라미터 정의를 읽는다
3. PK-DB 웹 UI를 직접 열어 네트워크 호출을 본다 (사용자 작업 필요)
4. 저자(matthiaskoenig)에게 문의
5. PK-DB가 수입하는 외부 공개 데이터셋(invivoPKfit, nlmixr2data)으로 우회

**영향:** 주제 02의 S4(실측 노출 대조), 주제 04의 S3·S4(일치도·파라미터 전파)가 여기 걸려 있다.
주제 03은 영향받지 않는다(보고 형식만 세므로 `groups`만 필요하고, 그건 열려 있다).
