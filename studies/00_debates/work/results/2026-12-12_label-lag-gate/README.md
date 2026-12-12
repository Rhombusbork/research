# E2 관문 A — CPIC→FDA 라벨 반영 지연: **미달, 후보 폐기**

후보 E2는 2026-12-12 2차 탐색에서 1순위로 남은 것이다(선별 기록: `../2026-12-12_next-candidates/README.md`).
질문: **CPIC가 권고를 바꾼 뒤 미국 라벨은 언제, 얼마나 따라오는가.**

## 사전 등록한 관문 (결과를 보기 전에 적었다)

> 약물 **5개 이상**에서 DailyMed SPL 버전 **3개 이상**을 받고, **PGx 문장 변경을 날짜와 함께**
> 잡아내야 한다. 약물 3개 미만에서만 잡히면 폐기한다.
> 라벨 PGx 절의 변경을 버전 간 diff로 **안정적으로** 잡지 못하면 폐기한다.

## 재현

```bash
cd /home/neojun6007/research/.worktrees/pgx-answer-key-audit
P=/home/neojun6007/research/.venv/bin/python
S=studies/00_debates/work/scripts; R=studies/00_debates/work/results/2026-12-12_label-lag-gate
REC=<cpic_recommendation_drift.py가 권고 파일을 받아 둔 폴더>
C=<스크래치패드의 빈 폴더>      # 내려받은 SPL XML

# 1부. CPIC 쪽 날짜 (새로 받는 것이 없다 — 권고 xlsx 안의 Change log 시트를 읽는다)
$P -I -W ignore $S/cpic_rec_changelog_dates.py --cache $REC --date 2026-10-26 --out $R \
   > $R/cpic_rec_changelog_dates_out.txt
# 2부. 라벨 쪽 (openFDA -> drugsfda -> DailyMed 버전 이력 -> 버전별 본문 diff)
$P -I -W ignore $S/label_pgx_history.py --cache $C --out $R --max-versions 30 \
   --drugs clopidogrel azathioprine mercaptopurine atomoxetine citalopram escitalopram \
           simvastatin capecitabine voriconazole codeine tamoxifen warfarin \
   > $R/label_pgx_history_out.txt
```

---

## 1. CPIC 쪽은 확보됐다

[근거: `cpic_rec_changelog_dates_out.txt`, `cpic_rec_changelog_dates.tsv`]

- 권고 xlsx 안의 `Change log` 시트에서 **날짜 붙은 변경 사건 90건**. 권고 파일 109개 중
  **변경 기록이 있는 약물 36개**. 2022-01-28 이후 **56건·약물 33개**.
- CPIC API `change_log?type=eq.RECOMMENDATION`도 **90행**이고 연도 분포가 완전히 일치한다
  (2020: 29 · 2021: 5 · 2022: 6 · 2023: 40 · 2024: 4 · 2025: 1 · 2026: 5). **두 출처가 서로를 확인한다.**
- 최근 사건의 사유가 명시돼 있다: "Updated for the guideline update 2025-2026"(2026-02-03/04),
  "Implications and recommendation text updated based on the CPIC guideline update"(2026-03-16).

→ 지연 측정의 **시작점은 문제가 없다.**

## 2. 라벨 쪽에서 막혔다

[근거: `label_pgx_history_out.txt`, `label_pgx_history.tsv`]

약물 12개에 대해 openFDA → (NDA가 안 보이면) `drugsfda`로 브랜드 조회 → DailyMed 버전 이력 →
버전별 본문을 받아, 태그를 벗기고 **약물유전자 이름·대사자 표현이 들어간 문장 집합**을 인접 버전 간에 비교했다.

| 약물 | 고른 라벨 | 버전 수신 | 구간 | PGx 문장 수 | 내용변경 |
|---|---|---|---|---|---|
| clopidogrel | PLAVIX [NDA020839] | 5 | 2020-07 ~ 2025-06 | 33 (불변) | 0 |
| azathioprine | IMURAN [NDA016324] | 5 | 2017-12 ~ 2025-11 | 27→34→27 | 2 |
| mercaptopurine | MERCAPTOPURINE [NDA] | 3 | 2025-09 ~ 2026-07 | 26→25 | 1 |
| atomoxetine | Strattera [NDA] | **30** | 2011-04 ~ 2026-07 | **54 (불변)** | 0 |
| citalopram | Celexa [NDA] | 25 | 2007-11 ~ 2026-08 | 22→21 | 1 |
| escitalopram | (ANDA 대체) | 24 | 2012-09 ~ 2026-02 | 13 (불변) | 0 |
| simvastatin | ZOCOR [NDA] | 8 | 2021-06 ~ 2025-04 | 17 (불변) | 0 (재배열 2) |
| capecitabine | XELODA [NDA] | 6 | 2023-04 ~ 2026-12 | 41 (불변) | 0 |
| voriconazole | VFEND [NDA] | **30** | 2016-02 ~ 2026-12 | **80 (불변)** | 0 |
| codeine | Codeine sulfate [NDA] | 9 | 2017-09 ~ 2025-12 | 39↔41 | 3 |
| tamoxifen | SOLTAMOX [NDA] | 2 | 2021-06 ~ 2021-12 | 14 (불변) | 0 |
| warfarin | (ANDA 대체) | 21 | 2017-02 ~ 2026-06 | 30 (불변) | 0 |

**판정: 관문 A 미달.** 두 가지가 모두 걸렸다.

**① 개수.** 내용변경이 잡힌 약물 **4개**(azathioprine 2 · codeine 3 · mercaptopurine 1 · citalopram 1).
사전 등록 기준은 5개다. **한 개 차이로 미달이고, 기준을 바꾸지 않는다.**

**② 신뢰성(이쪽이 더 치명적이다).** 잡힌 "내용변경"의 토큰 차이가 **±1로 왕복한다.**

```
azathioprine  TPMT 33 -> 40 -> 33        (2018-12 → 2019-03 → 2024-07)
codeine       CYP2D6 21 -> 22 -> 21 -> 22, CYP3A4 17 -> 16 -> 17 -> 16
citalopram    CYP2C19 18 -> 17
mercaptopurine TPMT 33 -> 32, NUDT15 23 -> 22
```

같은 문구가 사라졌다 다시 나타나는 것은 FDA가 권고를 바꾼 것이 아니라 **라벨 변형·서식 차이**다
(한 SPL 안에 포장별 변형이 들어 있거나, 태그를 벗길 때 문장 분할이 달라진다).
재배열 판별 장치(PGx 핵심 어휘의 출현 횟수 가방 비교)는 simvastatin의 2건을 올바르게 걸러냈지만,
±1 왕복은 토큰 수가 실제로 달라지므로 통과시킨다. **즉 실질 변경과 잡음을 가르지 못한다** —
사전 등록한 폐기 조건에 정확히 해당한다.

유일하게 내용이 분명한 사례는 azathioprine 2018-12 → 2019-03에
`Consider genotyping or phenotyping patients for TPMT deficiency and genotyping for NUDT15
deficiency in patients with severe myelosuppression`가 들어온 것이다. 그러나 같은 문장이
2024-07 버전에서 다시 사라진 것으로 집계되므로, **이 한 건조차 잡음과 분리되지 않는다.**

## 3. 막힌 이유는 기술이 아니라 대상이다

이것이 이번 관문의 실질적 결과다. **미국 브랜드 라벨의 PGx 문구는 거의 변하지 않는다.**

- Strattera는 **30개 버전, 2011-04 ~ 2026-07** 동안 PGx 문장 **54개가 그대로**다.
- VFEND는 **30개 버전, 2016-02 ~ 2026-12** 동안 **80개가 그대로**다.
- PLAVIX·XELODA·ZOCOR·warfarin·escitalopram도 불변이다.
- 같은 기간에 CPIC는 권고를 **90번**(2022-01-28 이후 56번) 바꿨다.

→ **지연을 잴 대상이 거의 없다.** "라벨이 늦게 따라온다"가 아니라 "라벨이 움직이지 않는다"다.
이 서술 자체는 측정값이지만, 단면 비교로 이미 출판된 결론(CPIC와 라벨의 불일치, PMID 33425802·
41016862·40662687)과 **같은 자리**에 떨어진다. 시간축을 넣어도 새 질문이 생기지 않는다. [추론]

**앞선 회차의 제 서술 하나를 정정한다.** NDA 라벨의 버전 이력이 "얕다"고 적었는데(PLAVIX 5판,
IMURAN 5판을 보고), **Strattera 30판·Celexa 25판·VFEND 30판·warfarin 21판**이 있다. 이력이 얕은 것이
문제가 아니라 **내용이 안 변하는 것**이 문제다.

## 4. 판정과 재개 조건

**판정: 후보 E2 폐기** — [근거: 위 표와 두 출력 파일]. 사유는 선점이 아니라
**측정 대상의 부재 + 검출의 비신뢰성**이다.

**재개 조건** (둘 다 비용이 실재하고, 성공이 보장되지 않는다)
- ① **절 단위 변경 공시를 쓴다.** FDA Safety Labeling Changes는 월별로 어느 절이 바뀌었는지 공시한다.
  그것으로 변경 시점을 받고 본문 diff는 확인용으로만 쓰면 ②의 잡음을 피할 수 있다.
  공개 API가 있는지 **확인하지 않았다. [모름]**
- ② **라벨 앙상블을 쓴다.** 한 약물의 SPL 40여 개(각 5~25판)에서 어떤 PGx 문장이 **처음 나타난 날짜**를
  찾으면 해상도가 올라가고 단일 라벨의 변형 잡음이 상쇄된다. 비용은 약물당 100여 개 파일(약 20MB)이다.
  다만 §3이 맞다면 **찾을 변경 자체가 드물다.**

**이 관문에서 얻어 남기는 것**(E2와 무관하게 쓸 수 있는 자료):

| 사실 | 수치 | 파일 |
|---|---|---|
| CPIC 권고 변경에 날짜가 붙는다 | 90건 · 약물 36개 (2022-01-28 이후 56건·33개). 두 출처 일치 | `cpic_rec_changelog_dates.tsv` |
| 미국 브랜드 라벨의 PGx 문구는 사실상 정적이다 | 12약물 중 8개가 전 기간 불변. Strattera 54문장/30판, VFEND 80문장/30판 | `label_pgx_history.tsv` |
| SPL 버전 본문은 버전 단위로 받힌다 | DailyMed `spls/<setid>.xml?version=N`, 혁신자 라벨은 `drugsfda`로 브랜드를 거쳐 찾는다 | `label_pgx_history.py` |

→ **남는 후보는 좁힌 C4 하나다**(권고표 개정이 환자 수준 지시 변화의 지배적 원인인가.
수치는 이미 `../2026-12-12_next-candidates/README.md` §2-3에 있다).
