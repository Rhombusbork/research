# S1 판정 — 주제 02

**판정: 통과. 주제 생존.** 다만 **다른 벽**을 만났다.

## 설계된 죽는 조건: 통과

기준은 "같은 기질로 묶이는 연구가 5개 미만이면 폐기"였다.

| 기질 | 연구 수 | 연구 |
|---|---|---|
| **덱스트로메토르판** | **7** | Streetman1999 · Abduljalil2010 · Chen2017 · Dorado2017 · Gaedigk2013 · Schoedel2012 · Qiu2016 |
| 코데인 | 3 | Tseng1996 · Molanaei2010 · Wu2014 |
| 메토프롤롤 | 3 | Bae2014 · Jin2008 · Donzelli2014 |

**덱스트로메토르판 7개 ≥ 5개 → 통과** [근거, `s1_13studies.tsv`].

덱스트로메토르판은 **CYP2D6 표준 탐침 약물**이므로 묶이는 것이 우연이 아니다 [추론].
그리고 Gaedigk2013은 **활성점수 체계를 만든 저자 본인의 연구**다 [근거, 연구명].

보조 군집 둘(코데인 3, 메토프롤롤 3)이 **민감도 분석의 재료**가 된다.

## 그러나: 라이선스 게이트

**13개 연구 전부 `licence: "closed"`다** (`access`는 `"public"`) [근거].

| study_sid | 연구 | output_count | timecourse_count |
|---|---|---|---|
| PKDB00574 | Abduljalil2010 | **1,139** | 0 |
| PKDB00953 | Donzelli2014 | 765 | 24 |
| PKDB00111 | Wu2014 | 508 | 12 |
| PKDB00577 | Chen2017 | 442 | 0 |
| PKDB00103 | Molanaei2010 | 258 | 25 |
| PKDB00580 | Dorado2017 | 254 | 0 |
| PKDB00600 | Qiu2016 | 234 | 6 |
| PKDB00533 | Jin2008 | 166 | 9 |
| PKDB00583 | Gaedigk2013 | 108 | 0 |
| 8823235 | Tseng1996 | 101 | 3 |
| PKDB00529 | Bae2014 | 98 | 4 |
| 10579482 | Streetman1999 | 12 | 0 |
| PKDB00594 | Schoedel2012 | **0** | 0 |
| **합** | | **4,085** | **83** |

**건수는 4,085개가 공개되는데 값은 나오지 않는다.**

진단한 것 [근거, 직접 호출]:
- `studies/<sid>/`의 `outputset.outputs`는 **output PK 목록을 준다** (Wu2014은 508개: 242266, 242267, …)
- 그 PK로 `outputs/<pk>/` 개별 조회 → **404**
- `pkdata/outputs/?ids=<pk>` · `?pk=<pk>` · `?study_sid=` · `?search=` → 전부 **count=0**
- `studies/<sid>/`의 `files` → **빈 배열**
- `pkdata/data`, `subsets` → count=0. 단 `pkdata/studies`는 count=803로 정상

→ **쿼리 문법 문제가 아니라 `licence: closed`에 따른 게이트로 보인다** [추론].
PK 값은 비공개이고 메타데이터만 공개된다는 뜻이다. 전체 803개 연구의 licence 분포 스캔이 돌고 있다.

## 뜻밖의 수확: 메타데이터가 생각보다 풍부하다

`groupset.descriptions`에 **원 논문의 군 정의 문장이 그대로 들어 있다** [근거].

> Wu2014: "Twenty-nine healthy **Mongolian Chinese** subjects (15 males, 14 females, aged 20–24 years,
> BMI 18–24) were recruited after prescreening for CYP2D6 genotypes. The subjects were classified into
> three groups as follows: Group I, CYP2D6*1/*1, n=10; group II, CYP2D6*1/*10, n=10;
> and group III, CYP2D6 *10/*10, n=9."

- Wu2014가 **몽골계 중국인** 코호트임이 확인됐다 → 동아시아 축(S5)의 실물 근거
- 군별 n이 정확히 적혀 있다

`outputset.comments`에 **큐레이터의 교정 기록**이 있다 [근거].

> "timecourse and cmax units ng/ml -> ng/µl. Wrong units reported"
> "image 3: Auc units typo in Morphine-3-glucuronide and Morphine-6-glucuronide"

→ **큐레이터가 원 논문의 오류를 고치고 기록한다.** 주제 03의 S1 질문에 직접 걸리는 사실이므로
주제 03 폴더에도 전달했다.

## 다음 세션(S2)이 알아야 할 것

1. **S4(실측 노출 대조)가 라이선스 게이트에 막혀 있다.** S2·S3(활성표 디지털화, 두 체계 적용)는
   PK 값이 필요 없으므로 **그대로 진행할 수 있다**
2. 라이선스 우회 경로 세 가지가 남았다:
   - 전체 803개 중 `licence != closed`인 연구가 있는지 (스캔 진행 중)
   - **원 논문에서 직접 노출값을 읽는다.** 13개 중 오픈액세스가 몇 편인지 세야 한다.
     이쪽이 더 확실할 수 있다 [추론] — PK-DB는 어차피 그 논문들에서 큐레이션했으므로
   - 저자(matthiaskoenig)에게 공개 범위를 문의한다
3. **주력 기질은 덱스트로메토르판(7개 연구)으로 고정한다.** 코데인·메토프롤롤은 민감도 분석용
4. Schoedel2012(PKDB00594)는 output_count=0이므로 **12개로 센다**
