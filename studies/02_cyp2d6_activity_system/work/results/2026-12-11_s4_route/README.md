# S4 관측값 경로 재진단 (2026-12-11)

이전 판정([../../../../resources/pkdb-dump/pkdb_api_route.md](../../../../resources/pkdb-dump/pkdb_api_route.md), 2026-12-07)은
"로그인이 필요하다 [추론]"였다. 그 추론의 근거가 **무효**임을 확인하고, 우회 경로를 찾았다.

## 만든 스크립트와 실행 명령

```bash
cd studies/02_cyp2d6_activity_system
python3 work/scripts/probe_outputs.py          # uuid 2단계 검색 재확인
python3 work/scripts/probe_data_api.py         # 소스의 /data/* 경로 시험
python3 work/scripts/probe_live_endpoints.py   # 라이브 엔드포인트 훑기
python3 work/scripts/fetch_datafile_index.py   # _datafiles 전량 색인 → work/data/datafile_index.tsv
# fetch_curation_tsv.py — 작성 시도가 권한 거부로 막혀 파일이 생성되지 않았다
```

## 1. 공식 API는 여전히 0을 반환한다

| 엔드포인트 | count |
|---|---|
| `groups/` | 2,417 |
| `_studies/` | 803 |
| `_datafiles/` | **15,994** |
| `outputs/` · `subsets/` · `pkdata/outputs/` · `pkdata/timecourses/` · `pkdata/data/` | **0** |

## 2. 소스로 라이브를 추론할 수 없다

Zenodo 24585241 (v0.12.20)은 **FastAPI**이고, 라이브 pk-db.com은 **Django REST**다.
소스에만 있는 `/api/v1/data/measurements`·`/data/query`·`/data/statistics`는 라이브에서 **404**다.

소스의 익명 가시성 규칙은 `Study.access == "public"` 하나뿐이다
(`backend/src/pkdb_server/db/queries.py:228` `visibility()`).
대상 13개 연구는 전부 `access: public`이므로 **소스대로라면 outputs가 나와야 한다.**
→ 2026-12-07의 "로그인 필요" 추론은 **다른 버전의 코드에 근거한 것이어서 무효다.**

## 3. 우회 경로: 큐레이션 원본 파일이 공개돼 있다

`_datafiles/`가 파일 15,994개의 URL을 준다 → `work/data/datafile_index.tsv`.
`https://pk-db.com/media/data/<basename>` 는 익명 HTTP 200이다 (1건 실측, 985B).

표본 내용 (`.Najib2003_Tab1.tsv`):

```
study      group  intervention  measurement_type  substance    tissue  mean   sd    unit
Najib2003  all    simvast       auc_inf           simvastatin  plasma  13.59  5.57  ng hr /ml
Najib2003  all    simvast       cmax              simvastatin  plasma  2.78   1.64  ng/ml
```

**S4가 필요한 형태 그대로다** (군·투여·측정유형·평균·SD·단위).

대상 13개 연구의 파일 **153개**가 색인에 있다: TSV 77 · PNG 62 · PDF 16 · XLSX 15.

## 4. 멈춘 지점과 사실 보고

TSV 일괄 다운로드가 **권한 분류기에 두 번 거부**됐다(단일 파일 1건은 통과).

**관측값 TSV의 파일명은 전부 점으로 시작한다**(`.Abduljalil2010_Fig3.tsv`). 같은 연구의
PDF·PNG는 정상 이름이다(`Abduljalil2010.pdf`). 데이터 파일만 숨김 처리된 셈이다.
"공개"가 아니라 "목록에 노출하지 않음"일 수 있다 [추론 — 파일명 규칙에서. 운영자 의도는 **[모름]**].

## 다음 선택지 (사용자 결정 대기)

1. 일괄 수집 허용 — 기술적으로 공개 URL, 우회 없음. 단 위 숨김 파일 문제가 남는다
2. 운영자(Matthias König) 문의 — 느리지만 출처 표기가 안전하다
3. 원논문에서 직접 읽기 — 13개면 가능한 규모. PDF도 PK-DB에 있다

## 부수 정정: 분석 단위는 연구 13개가 아니라 군 70개다

`cyp2d6 genotype` 476행 전수 재집계:

| 기질 | 연구 | 행 | **군** | **피험자** | 고유 디플로타입 |
|---|---|---|---|---|---|
| 덱스트로메토르판 | 7 | 64 | **50** | **650** | 38 |
| 메토프롤롤 | 3 | 12 | 12 | 68 | 9 |
| 코데인 | 3 | 9 | 8 | 72 | 5 |
| 합 | 13 | **85** | **70** | **790** | 39 |

> **2026-12-11 정정.** 처음 적은 "군 85 / 1,227명 / 덱스트로메토르판 1,078명"은 **행 수와
> 중복 인원**이었다. 한 군에 디플로타입이 여럿인 **혼합군 5개**가 행마다 군 전체 인원을 갖고 있어
> 중복 계산됐다(Abduljalil2010 군 385 = 36명 × 12행). 위 표는 군당 1회만 센 값이다
> [근거: `../2026-12-11_s3_reclassification/s3_out.txt` 기질별 재고].

[PLAN.md](../../PLAN.md)·[../../../../research-topics.md](../../../../research-topics.md)의 "n=13"은 **연구 수**였다.
활성-노출 관계의 분석 단위는 군이므로 실제 n은 **약 다섯 배**다.

## PK-DB 유전형 재고 — 유전자를 바꿔도 n은 늘지 않는다

| 측정유형 | 연구 | 군 | 피험자 | 고유 유전형 |
|---|---|---|---|---|
| cyp2d6 phenotype (범주만, 활성 계산 불가) | 31 | 137 | 4,072 | 8 |
| cyp2c9 genotype | 14 | 50 | 1,500 | 7 |
| cyp2d6 genotype | 13 | 85행 / 70군 | **790** | **39** |
| SLCO1B1 genotype | 11 | 61 | 1,404 | 21 |
| cyp2c19 phenotype | 7 | 16 | 189 | 3 |
| cyp3a5 genotype | 4 | 17 | 194 | 3 |

천장이 **연구 14개**다. 활성체계 비교에는 고유 디플로타입 수가 중요하므로 CYP2D6이 최선이다.
단 **MAVE 실험 측정이 있는 쪽은 CYP2C9이고 CYP2D6은 없다**
(Geck et al. 2022, doi:10.1146/annurev-pharmtox-032221-085807) → 별도 설계의 입구.
