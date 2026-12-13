# cpic-drift — CPIC 답지의 버전 드리프트가 환자 처방 지시를 바꾸는 크기와 원인

브랜치 `study/cpic-answer-key-drift`. 약칭 `cpic-drift`. 시작 2026-12-13.
앞선 선별 기록: [screening-carryover](work/results/2026-12-12_screening-carryover/README.md)
(후보 14개 중 이 하나가 남았다). 풀어쓴 판: [cpic-drift_explainer.md](cpic-drift_explainer.md).

---

## 현재 판정 (2026-12-13)

**답지의 드리프트는 드물지만 집중돼 있다. 환자에게 닿는 경로는 유전형 해석이 아니라 투약 권고표다.**

세 문장으로 쓰면:

1. CPIC는 **확정된 기능 배정을 거의 뒤집지 않는다** — 2022-01-28 ~ 2026-12-11에 대립유전자 추가 487건
   대 실질 재배정 64건이고, 재배정은 74개 릴리스 중 **8개**에만 있다.
2. 그런데 **같은 유전형의 처방 지시는 바뀐다** — (유전형×약물×적응증) 161,814건 중 **11.54%**,
   CPIC 권고등급까지 바뀐 것은 **6.19%**다. 원인의 **58.6%가 권고표 개정**이고 표현형 변경은 36.2%다.
3. 인구 빈도로 가중하면 **드물지만 집중돼 있다** — 22개 (약물×적응증) 조합 중 **3개**가 환자의 10% 이상을
   건드리고(citalopram·escitalopram·paroxetine), 나머지 19개는 집단별 중앙값 **0.0~0.8%**다.
4. 그리고 그 셋의 권고등급 변경은 **90개 릴리스 중 단 하나(2023-04-12)에 전부 들어 있다.**

### 핵심 수치

| 층 | 측정 | 값 | 출처 |
|---|---|---|---|
| 기능 배정 | 추가 : 실질 재배정 | **487 : 64** (약 8:1) | `cpic_version_diff_out.txt` |
| 기능 배정 | 재배정이 들어 있는 릴리스 | **74개 중 8개**, 절반이 2개에 | `cpic_drift_timeline_out.txt` |
| 유전형→표현형 | 공통 유전형 중 판정 변경 | 20,140개 중 **1,640개 (8.14%)** | `cpic_phenotype_drift_pilot_out.txt` |
| 유전형→표현형 | 그중 **새 판정**(indeterminate→확정) | **1,180 (72.0%)** · 번복 382 (23.3%) · 단정 철회 78 (4.8%) | 같음 |
| 투약 권고 | 지시가 달라진 (유전형×약물×적응증) | 161,814건 중 **18,676 (11.54%)** | `cpic_recommendation_drift_out.txt` |
| 투약 권고 | 그중 **권고등급**까지 바뀐 것 | **10,020 (6.19%)** | 같음 |
| 투약 권고 | 원인 분해 | 권고표 10,935 · 표현형 6,765 · 활성점수 949 · 복합 27 | 같음 |
| **환자 비율** | 권고등급이 바뀐 환자 — citalopram·escitalopram | **37.2 ~ 96.5%** (집단별) | `patient_level_impact_out.txt` |
| **환자 비율** | 같음 — paroxetine | **27.7 ~ 45.9%** | 같음 |
| **환자 비율** | 나머지 19개 조합의 집단별 중앙값 | **0.00 ~ 0.78%** | 같음 |

### 가장 선명한 사례 — citalopram / escitalopram

네 개의 전이가 모두 **권고등급 변경**이고, 양쪽 모두 **표현형은 바뀌지 않았다**
(intermediate→intermediate, poor→poor). 같은 환자, 같은 유전형, 같은 표현형인데 지시가 달라진다.

| 유전형 조합 수 | 등급 | 권고문 |
|---|---|---|
| 165 | **strong → moderate** | "initiate therapy with recommended starting dose" → "…**consider a slower titration schedule and lower maintenance dose** than normal metabolizers." |
| 150 | **moderate → strong** | "consider a 50% reduction of recommended starting dose…" → "**consider a clinically appropriate antidepressant not predominantly metabolized by CYP2C19.** if citalopram or escitalopram are clinically appropriate, consider a lower starting dose, slower titration…" |
| 7 | moderate → optional | 대체 약물 권고 → 표준 용량으로 시작 후 반응에 따라 증량 |
| 1 | moderate → strong | — |

[근거: `work/results/2026-12-12_screening-carryover/cpic_recommendation_transitions.tsv` 전이 10~13]

이 변화가 인구의 **37~97%**에 해당한다. CYP2C19 intermediate·poor·likely intermediate·likely poor가
대부분의 사람을 덮기 때문이다.

### 언제 — 90개 릴리스 중 하나

[근거: `work/results/2026-12-13_change-dates/rec_change_dates_out.txt`,
권고 릴리스 90개 전부를 약물별로 훑어 인접 버전을 비교했다. 수신 실패 0개]

| 릴리스 | 권고등급이 바뀐 (표현형×활성점수) 키 |
|---|---|
| **2023-04-12** | citalopram 6 · escitalopram 6 · paroxetine 16 |

**다른 릴리스에는 없다.** 2022-01-28 ~ 2026-12-11의 90개 릴리스 가운데, 환자 10% 이상에 닿는
권고등급 변경은 **전부 이 하루에 들어 있다.** 나머지 릴리스의 변화는 키 추가·삭제이거나 문구 손질이다.

그 릴리스는 CPIC의 SSRI 가이드라인 개정과 맞물린다 —
`CPIC Guideline for CYP2D6, CYP2C19, CYP2B6, SLC6A4, and HTR2A Genotypes and Serotonin Reuptake
Inhibitor Antidepressants` (Clin Pharmacol Ther, PMID 37032427): **accepted 2023-03-29,
PubMed 등재 2023-04-10, 저널 최종 전자출판 2023-05-30.**
CPIC의 표는 **PubMed 등재 이틀 뒤에 움직였고, 저널 전자출판보다 7주 앞섰다.** [근거: efetch 레코드]

→ 답지를 추적하려면 **저널이 아니라 CPIC의 릴리스**를 봐야 한다. **[추론]** — 한 사건으로 일반화하는 것이므로,
다른 가이드라인 개정에서도 같은 순서인지는 확인하지 않았다.

### 반대 사례 — simvastatin (넓은 기준을 쓰면 안 되는 이유)

넓은 기준으로는 **100%**지만 엄격 기준으로는 **0.00~0.11%**다. 다수인 normal function 환자에게 간 변화는
`"adjust doses of simvastatin"` → `"adjust doses"` 하나뿐이다. 진짜 등급 변경
(`no recommendation → strong`, 243 유전형)은 희귀 대립유전자 보유자에게만 간다.
→ **머리 숫자는 항상 엄격 기준(CPIC 권고등급 변경)으로 쓴다.**

---

## 한계 (결론에 붙여야 하는 것)

1. **관측 창이 2022-01-28에서 시작한다.** `files.cpicpgx.org`의 가장 이른 스냅샷이 그 날짜다.
   임상 문헌이 재해석의 동인으로 지목한 두 변경 — CYP2C19 \*1/\*17의 `rapid metabolizer` 신설
   (2016년 voriconazole 가이드라인)과 CYP2D6 \*10 활성점수 0.5→0.25 (2019) — 은 **창 밖**이다
   [근거: Cung 외, Pharmacogenomics 2025, PMID 40109143, Discussion].
   → 이 연구의 11.54%는 **2022~2026 구간의 값**이고, 임상 문헌의 57%(Cung)·21%(PREDICT)와
   직접 비교할 수 없다.
2. **단일 유전자 약물 43개**만 합성했다. 다중 유전자 약물 20개와 적응증 시트가 빠져 있다.
3. 빈도 가중은 **HWE와 유전자 간 독립**을 가정하고, CPIC 수록 빈도를 쓴다.
   Σp가 1보다 작은 유전자·집단(DPYD·RYR1·MT-RNR1·HLA 등)에서는 **하한**이다.
4. 표현형 층의 분모는 16개 유전자 중 **12개**다. 빠진 넷의 사유가 서로 다르다
   [근거: `file_artifact_history` 조회, 2026-12-13]:
   **ABCG2**(최초 2022-02-16), **G6PD**(2022-09-14), **NAT2**(2025-09-08)는 2022-01-28판이
   아예 없다. **MT-RNR1은 두 날짜 모두 있다** — 빠진 이유가 다르다. MT-RNR1은 미토콘드리아
   유전자라 표의 24행이 전부 **단일 하플로타입**(`663A>G` 등)이고 이배체형이 아니다
   [근거: 2022-09-14판 24행 중 슬래시 포함 0행]. 이배체형 규칙으로는 셀 수 없고,
   하플로타입 단위 규칙을 따로 세워야 한다. **분모에서 구조적으로 제외된다.**
   → 2022-09-14 시작 창으로 ABCG2·G6PD를 넣어 따로 측정했다 — 유전자 **14/16**,
   공통 유전형 **38,234개 중 표현형 변경 1,531개(4.00%)**
   [근거: `results/2026-12-13_phenotype-late-genes/`]. 창이 다르므로(2022-09-14 ~ 2026-12-11)
   **2022-01-28 창의 8.14%와 같은 표에 넣지 않는다.** 남은 제외는 MT-RNR1(위)과 NAT2(2025-09-08 시작).
5. **X연관 G6PD의 반접합 행은 빠진다.** 2022-09-14판 17,204행 중 183행이 슬래시 없는
   단일 대립유전자(남성 반접합)이고, 이배체형 규칙이 이를 버린다. G6PD 수치는 그만큼 **하한**이다.

---

## 선행연구와의 거리 (관문 B, 2026-12-13 확정)

| 문헌 | 한 일 | 이 연구와 겹치지 않는 지점 |
|---|---|---|
| Cung 외 2025 (PMID 40109143) | 143명, GeneSight 결과를 **2024년 CPIC 정의 한 판**과 대조. 57% 재해석 | 원인을 이름으로만 들고 **몫을 나누지 않음**. 권고 층 정성 서술만 |
| PREDICT 2021 (PMID 34834403) | 15,619명 재처리, CYP2C19 \*1/\*17 재해석 21% | 한 기관, 두 시점. 원인 분해 없음 |
| van der Maas 외 2025 (PMID 40487404) | **PharmVar 1.1.9~6.2** 정의 변천으로 GeT-RM 1,400 유전형 재호출, 19.4% 구식 | **CPIC 권고표를 현재판으로 고정**. 치료 종결점이 statin 전용. 원인 분해 없음 |
| Blazy 외 2022 (PMID 35814245) | 상용 검사소 vs CPIC 표현형 불일치 28.8%/32.2% | 시간축 없음 |

→ **셋 모두 권고표의 시간축을 고정했다.** 이 연구는 그 축을 풀었고, 거기가 가장 큰 성분이었다. **[추론]**

---

## 진행 중 — 2026-12-13 세션에서 돌린 것 (결과는 아직)

두 작업이 동시에 돌고 있다. 둘 다 네트워크 대기가 대부분이다.

| 작업 | 스크립트 | 결과 폴더 | 범위 |
|---|---|---|---|
| 전 약물 릴리스 훑기 (다음 단계 1의 잔여) | `rec_change_dates.py --drugs all` | `results/2026-12-13_change-dates-all/` | 약물 109개 × 릴리스 90개 |
| 다중 유전자 약물 합성 (다음 단계 2) | `cpic_multigene_drift.py` | `results/2026-12-13_multigene/` | 표현형 열이 2개 이상인 (약물×적응증) |

**다중 유전자 합성 규칙 — 결과를 보기 전에 고정했다.**
유전형이 유전자별 이배체형의 조합이라 전수 열거는 폭발한다(CYP2D6 약 1,700 × CYP2C19 약 400).
그래서 유전자마다 이배체형을 **전이류** $(\text{ph}_{2022}, \text{ph}_{now}, \text{AS}_{2022}, \text{AS}_{now})$로
뭉친다. 같은 류의 이배체형은 두 답지에서 같은 권고 키를 받으므로,

$$N_{\text{genotype}} = \prod_g |C_g|, \qquad f_{\text{patient}} = \prod_g \sum_{d \in C_g} f(d)$$

가 전수 열거와 **같은 값**을 준다(근사가 아니다). 유전자 간 독립은 기존 한계 3과 같은 가정이다.
분모는 두 답지에 **모두 있는** 이배체형·권고 키뿐이고, 한쪽에만 있는 것은 따로 센다.

---

## 다음 단계

재현 환경: `P=/home/neojun6007/research/.venv/bin/python`,
`W=studies/01_answer-key-drift/work` (워크트리 `.worktrees/cpic-answer-key-drift/`).
xlsx 캐시는 **스크립트마다 다른 폴더**를 준다 — `fetch()`가 존재·크기만 보므로 같은 폴더를 주면
조용히 엉뚱한 파일을 재사용한다. 캐시는 `$W/data/` 아래에 두고 git에서 제외한다
(이전 세션은 스크래치패드에 뒀다가 전부 잃었다).

1. ~~권고 변경이 어느 릴리스에서 일어났는지~~ **6약물 완료** (`2026-12-13_change-dates`).
   **전 약물 109개는 진행 중** (`2026-12-13_change-dates-all`). 끊기면 같은 명령을 다시 돌린다 —
   받은 xlsx는 건너뛴다.
   ```bash
   $P -I -u $W/scripts/rec_change_dates.py --cache $W/data/rec_xlsx_cache \
       --out $W/results/2026-12-13_change-dates-all --drugs all
   ```
   볼 것: 2023-04-12 외의 릴리스에도 **권고등급** 변경이 있는지. 있으면 "하루에 전부 들어 있다"는
   현재 문장을 고쳐야 한다.
2. 다중 유전자 약물 — **진행 중** (`2026-12-13_multigene`, 규칙은 위 "진행 중" 절에 고정).
   ```bash
   $P -I -W ignore -u $W/scripts/cpic_multigene_drift.py \
       --rec-cache $W/data/rec_xlsx_2dates --dip-cache $W/data/dip_xlsx_cache \
       --out $W/results/2026-12-13_multigene
   ```
   볼 것: 단일 유전자 11.54%와 합친 전체 분모·비율, 그리고 등급 변경 유전형이 걸린 약물.
3. 표현형·권고 층을 **전 릴리스**로 확장해 시간 분포를 기능 배정 층과 같은 방식으로 측정.
   지금은 2022-01-28과 최신판 **두 시점**만 본다. 시간 분포가 없으면 "언제"는 1번의 권고 층만 답한다.
4. G6PD를 분모에 넣는다 (2022-01-28판이 없는 유전자 4개 중 하나. 다른 시작 날짜를 쓰면 들어온다).
   한계 4의 12/16을 올리는 일이다.
5. 결과가 나오면 스크립트·출력을 직접 다시 읽어 검토한 뒤 커밋한다
   (입력 건수, 분모, 결측 처리, 보고 숫자가 출력과 일치하는지).

## 이 연구를 다른 세션에서 이어받을 때

- 브랜치 `study/cpic-answer-key-drift`, 워크트리 `.worktrees/cpic-answer-key-drift/`에서만 작업한다.
  main으로 merge하지 않는다.
- 다른 연구(iei)는 `.worktrees/iei-structure-variant/`에 따로 있고, 그쪽 인수인계는
  그 폴더의 `iei_next-session.md`다. **두 연구를 한 세션에서 섞지 않는다.**
- 서브에이전트(Agent/Task)는 훅이 막는다. `web-fetch`만 예외다.
