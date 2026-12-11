# 첫 관문 실행 — CPIC `findings` 본문을 직접 읽고 근거 유형을 확정했다

2026-12-11. 원문은 `findings_dump.md`(79 KB, 스크립트 `cpic_findings_dump.py` 출력).
분류는 **사람이 읽고 판정**했다. 문자열 분류기(`cpic_evidence_audit.py`)의 결과와 다른 곳은 표시했다.

```bash
.venv/bin/python studies/00_debates/work/scripts/cpic_findings_dump.py CYP2C9 TPMT NUDT15 CYP2C19 G6PD
```

---

## 0. 먼저 — 지난 회차의 틀린 서술을 거둔다

판정문과 explainer에 **"G6PD는 `findings`가 133개 전부 공백"**이라고 썼다. **틀렸다.**
`findings`는 다섯 유전자의 관문 집합 **전부**에 있다(26/26 · 26/26 · 6/6 · 2/2 · 133/133).
문자열 분류기가 `in vitro`·`patient`·`subject`·`in vivo` 중 어느 것도 없는 본문을
"판별 불가"로 떨어뜨렸고, 내가 그 칸을 "공백"으로 옮겨 적었다.
**분류기의 미분류를 데이터 부재로 읽은 것이다** — 1차 라운드에서 MaveDB 빈 필드를 출판 부재로
읽은 것과 같은 실수를 하루에 두 번 했다.

---

## 1. CYP2C9 26개 — 한 줄씩 읽은 결과

| 대립유전자 | 치환 | 등급 | strength | 사람 근거 | 사람 n | **확정 분류** |
|---|---|---|---|---|---|---|
| \*2 | R144C | Decreased | Definitive | 동형·이형접합 환자, 20년 축적 | 다수 | 둘 다 |
| \*3 | I359L | No function | Definitive | 동형·이형접합 환자 | 다수 | 둘 다 |
| \*13 | L90P | No function | Definitive | 다수 기질 PK(클리어런스·AUC) | 다수 | 둘 다 |
| \*11 | R335W | Decreased | Definitive | 페니토인 소변 대사체 4명, 와파린 용량 3명 | 7 | 둘 다 |
| \*5 | D360E | Decreased | Strong | 로사르탄 3명, 페니토인 4명, 아세노쿠마롤 1명, 인디설람 1명 | 9 | 둘 다 |
| \*9 | H251R | **Normal** | Strong | 페니토인 24명, 아세노쿠마롤 7명, 와파린 7명 | 38 | 둘 다 |
| \*12 | P489S | Decreased | Limited | 와파린 유지용량 4명 | 4 | 둘 다 |
| \*16 | T299A | Decreased | Limited | 톨부타미드 단회 1명 | **1** | 둘 다 |
| \*24 | E354K | No function | Limited | 와파린 1명(\*2/\*24 복합) | **1** | 둘 다 |
| \*4 | I359T | Decreased | Limited | 와파린 유지용량 1명 | **1** | 둘 다 |
| \*42 | R124Q | No function | Limited | 톨부타미드 단회 1명 | **1** | 둘 다 |
| \*45 | R132W | No function | Limited | 톨부타미드 단회 1명 | **1** | 둘 다 |
| \*46 | A149T | Decreased | Limited | 톨부타미드 단회 1명 | **1** | 둘 다 |
| \*23 | V76M | Decreased | Limited | 없음 | 0 | **in vitro만** |
| \*28 | Q214L | Decreased | Limited | 없음 | 0 | **in vitro만** |
| \*29 | P279T | Decreased | Limited | 없음 | 0 | **in vitro만** |
| \*30 | A477T | Decreased | Limited | 없음 | 0 | **in vitro만** |
| \*31 | I327T | Decreased | Limited | 없음 | 0 | **in vitro만** |
| \*33 | R132Q | No function | Limited | 로사르탄 1명 — **전문가가 표본 크기로 기각** | 0 | **in vitro만** ※분류기와 다름 |
| \*37 | D49G | Decreased | Limited | 없음 | 0 | **in vitro만** |
| \*38 | G96A | Decreased | Limited | 없음 | 0 | **in vitro만** |
| \*39 | G98V | No function | Limited | 없음 | 0 | **in vitro만** |
| \*43 | R124W | No function | Limited | 없음 | 0 | **in vitro만** |
| \*50 | P227S | Decreased | Limited | 없음 | 0 | **in vitro만** |
| \*52 | T299R | No function | Limited | 없음 | 0 | **in vitro만** |
| \*55 | L361I | Decreased | Limited | 없음 | 0 | **in vitro만** |

**집계.** in vitro 전용 **13/26 = 50%** · 사람 근거 포함 13/26.
문자열 분류기는 12개(46%)로 셌다. 차이는 \*33 하나이고, 사람 근거가 **있으나 기각된** 경우를
분류기가 "사람 근거 포함"으로 센 탓이다. **수동 판정이 맞다.**

**더 중요한 것.** 사람 근거가 있는 13개 중 **6개가 피험자 1명**이고, 그중 4개는
**톨부타미드 단회 투여 소변·혈장 1명**이다. 사람 n이 2명 이상인 것은 **7개**뿐이다
(\*2 · \*3 · \*5 · \*9 · \*11 · \*12 · \*13).

**첫 관문 판정: 통과.** 사전에 "in vitro 전용이 40% 이상이면 진행, 20% 이하면 폐기"로 정했고,
실측 50%다.

---

## 2. TPMT · NUDT15 — 더 센 것이 나왔다

**CPIC가 기능 등급 근거에 변이효과 예측기 결과를 직접 인용한다.**

> *"Six out of ten **variant effect predictors tested by CPIC staff** predict that the
> TPMT\*10-defining SNV, c.430G>C (p.G144R), impairs protein function."*

이 문장이 **TPMT 관문 26개 전부(100%)**, **NUDT15 관문 6개 전부(100%)**에 들어 있다.
CYP2C9는 26개 중 1개(4%), CYP2C19·G6PD는 0개다.

| 유전자 | 관문 | findings가 예측기·in silico를 인용 |
|---|---|---|
| TPMT | 26 | **26 (100%)** |
| NUDT15 | 6 | **6 (100%)** |
| CYP2C9 | 26 | 1 (4%) |
| CYP2C19 | 2 | 0 |
| G6PD | 133 | 0 |

이것은 추론이 아니라 **CPIC 자신의 문장**이다. 따라서:

**예측기를 TPMT·NUDT15의 CPIC 등급으로 채점하면, 예측기가 (부분적으로) 만든 답지로 예측기를
채점하는 것이다.** Livesey & Marsh가 2023년에 피하려 한 데이터 순환이, 그들이 대안으로 삼은
축(기능 등급) 안에 들어와 있다.

한 가지 더. TPMT\*8은 **"열 개 중 열 개의 예측기가 기능을 손상하지 않는다고 예측"**했는데
CPIC는 임상 데이터를 근거로 **Decreased function**을 배정했다. 예측기와 등급이 정면으로
어긋난 사례가 답지 안에 있다.

---

## 3. G6PD — 답지 133개가 사실상 문헌 한 편이다

G6PD 관문 133개 중 **130개(98%)**의 `findings` 전문이 아래 한 문장이다.

> *"Function assigned based on the WHO recommendations included in PMID 22293322."*

`findings` 길이 중위 **77자**(최소 77 = 위 문장 그대로). PMID **22293322**가 133개 중 **131개**에 인용됐다.

즉 "G6PD는 정답지가 181개로 CYP2C9보다 5배 크다"는 2차 라운드의 서술은 **수를 셌을 뿐 질을 안 본 것**이다.
실제로는 **2012년 WHO 작업반 문헌 한 편을 전재한 등급**이고, 독립 근거가 133개 있는 것이 아니다.
`strength`가 129/133에서 `limited`인 이유가 이것이다.

---

## 4. 덤으로 나온 것 — CPIC 문서 내부 불일치 2건

| 대립유전자 | 필드의 등급 | `findings` 첫 문장 |
|---|---|---|
| CYP2C9\*24 | No function (activity 0.0) | *"CYP2C9\*24 is assigned **decreased function**…"* (결론부는 no function) |
| CYP2C19\*16 | Decreased function | *"CYP2C19\*16 is assigned **normal function**…"* (결론부는 decreased function) |

둘 다 결론 문장은 필드와 일치하므로 **등급 자체가 틀린 것은 아니고 서술 오류**로 보인다.
다만 이 필드를 자동으로 긁어 쓰는 파이프라인은 첫 문장을 집으면 틀린 등급을 얻는다 [추론].

---

## 5. 이 결과가 연구를 어떻게 바꾸는가

감사의 산출물이 "표 두 개"에서 **유전자마다 성격이 다른 세 가지 결함**으로 바뀌었다.

| 유전자 | 답지의 결함 | 그래서 불가능해지는 평가 |
|---|---|---|
| TPMT · NUDT15 | **예측기가 근거에 들어가 있다**(100%) | 예측기 성능 평가 — 순환 |
| G6PD | **단일 문헌 전재**(98%) | 독립 재현·근거 가중 — 사실상 n=1 출처 |
| CYP2C9 | **in vitro 전용 50%**, 사람 n>1은 7개 | DMS 활성과의 대조 — 절반이 같은 계열 측정 |
| CYP2C19 | 관문이 **2개** | 어떤 평가도 불가 |

결론 문장의 형태가 이미 나왔다: **"이것은 되고 저것은 안 된다."**
CYP2C9에서 사람 근거 n>1인 7개만이 예측기·DMS와 **독립**이라 부를 수 있고, 그 7개로는
순서형 분포 비교조차 검정력이 없다.

**남은 할 일**: ① TPMT 26개·NUDT15 6개의 사람 근거 유형도 같은 방식으로 수동 확정,
② G6PD의 PMID 22293322 원문을 읽어 WHO 등급이 무엇으로 매겨졌는지 한 단계 더 내려가기,
③ 이 감사 결과를 Altman·Geck·APF2가 쓴 정답지에 대입해 그들의 결론이 어느 범위까지 버티는지 보기.
