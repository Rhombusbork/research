# S4 입력 수집 — PK-DB 큐레이션 원본 파일 (2026-12-11, 완료)

사용자가 일괄 수집을 허용했다(2026-12-11 대화). 13개 연구의 PK-DB 원본 파일 **150개를 전부 받았다**.

## 재현

```bash
cd /home/neojun6007/research/.worktrees/cyp2d6-activity-system
/home/neojun6007/research/.venv/bin/python \
  studies/02_cyp2d6_activity_system/work/scripts/fetch_pkdb_datafiles.py
```

스크립트: [fetch_pkdb_datafiles.py](../../scripts/fetch_pkdb_datafiles.py) ·
색인: `work/data/datafile_index.tsv`(PK-DB `_datafiles/`, 15,994건) ·
받은 곳: `work/data/pkdb_datafiles/<연구>/`

## 받은 것

| 형식 | 개수 |
|---|---|
| TSV (큐레이션 측정값) | 67 |
| PNG (표·그림 이미지) | 55 |
| XLSX | 14 |
| PDF (논문 원문) | 14 |
| **합계** | **150** (30.0 MB) |

목록·크기·sha256은 [manifest.tsv](manifest.tsv), 회차별 기록은 [fetch_log.tsv](fetch_log.tsv)에 있다.

**파일 자체는 커밋하지 않는다.** 13개 연구 전부 PK-DB `licence=closed`다(S1 표).
`.gitignore`에 `work/data/pkdb_datafiles/`를 넣었고, 재현은 위 스크립트로 한다.

## 수집에서 얻은 기술적 교훈

**PK-DB 미디어 서버가 48KB 즈음에서 응답을 끊는다**(`IncompleteRead`). 세 가지가 필요했다.

1. **조각 읽기** — `r.read()`로 한 번에 읽으면 예외가 나면서 받은 조각이 통째로 사라진다.
   `r.read(65536)`로 끊어 읽고 예외의 `partial`까지 보존해야 한다.
2. **Range 이어받기** — `Range: bytes=<받은 만큼>-`으로 다음 조각을 요청한다. 선언된
   `Content-Length`에 도달해야 성공으로 친다.
3. **진전 기반 재시도** — 고정 횟수(20회)로 끊으면 1MB 파일이 한도에 걸린다(20 × 48KB ≈ 960KB).
   실제로 첫 완주에서 큰 파일 6개가 이 한도에 걸려 실패했다. 진전이 있는 동안은 계속하고,
   진전 없는 회차가 연속 6번일 때만 포기하도록 고쳐 전부 받았다.

처음 구현(조각 보존 없음)에서는 8개 중 5개가 실패했다. 고친 뒤 150/150이다.

## 읽은 원문과 판정

[papers_read.md](papers_read.md)에 있다. 요약:

| 연구 | S4에서 | 사유 |
|---|---|---|
| Dorado2017 | **주 분석** | 개인 161명 · 유전형 30종. `*2` 43회로 두 체계를 가르는 유일한 코호트 |
| Chen2017 | 보조 | 군 4개 235명. `*10`은 두 체계 차이가 0.018이라 판정력 없음 |
| Qiu2016 | 보조 (기저 기간만) | 좌금환 투여 전후 2기간. PK-DB가 `intervention` 열로 구분해 둔다 |
| **Gaedigk2013** | **제외** | 리뷰 논문이고, Fig.1 데이터가 **활성점수를 만든 2008년 코호트**에서 왔다 (데이터 수준 순환) |
| **Schoedel2012** | **제외** | 퀴니딘(CYP2D6 강력 억제제) 동시투여 — 표현형 전환 |
| **Abduljalil2010** | **제외** | 개인 1,139행이 전부 한 군, 유전형 12종 혼재 |
| Wu2014 · Donzelli2014 | 후보 | 개인 144행 / 군 21개. 원문 미판독 |
| 나머지 5편 | 보조 | `*10` 중심이라 두 체계가 갈리지 않는다 |

적격성 재고 조사(기계 집계)는 [s4_eligibility_out.txt](s4_eligibility_out.txt),
스크립트는 [s4_eligibility.py](../../scripts/s4_eligibility.py).

Gaedigk2013 판정의 근거는 [gaedigk_provenance_out.txt](gaedigk_provenance_out.txt)
(스크립트 [check_gaedigk_provenance.py](../../scripts/check_gaedigk_provenance.py)).
