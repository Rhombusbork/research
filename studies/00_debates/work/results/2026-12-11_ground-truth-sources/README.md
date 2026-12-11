# 6차 — Q1을 풀었다: 선행연구는 무엇을 정답지로 썼나

스킬: [evidence-debate](../../../../../.claude/skills/evidence-debate/SKILL.md)
대상: 후보 A~D 전부가 올라서 있던 미검증 전제 + **Claude 자신의 3~5차 판정**

## 재현

```bash
cd /home/neojun6007/research/.worktrees/pgx-answer-key-audit
P=/home/neojun6007/research/.venv/bin/python
S=studies/00_debates/work/scripts/evidence_query.py; R=2026-12-11_ground-truth-sources

# 예: CPIC 자신의 기능배정 프레임워크 본문
$P $S --run $R --claim Q3 --role 반증 \
  --url 'https://www.ebi.ac.uk/europepmc/webservices/rest/PMC12766749/fullTextXML'

# G6PD 등급 구조·근거 강도 (diplotype는 페이지 전부 수신)
$P studies/00_debates/work/scripts/g6pd_who_class.py

# APF2 보충표의 Set 1 유전자 구성.
# 내려받은 파일은 확장자가 .txt지만 내용은 xlsx다 — openpyxl이 .txt를 거부하므로 복사해서 넘긴다.
cp studies/00_debates/work/results/$R/raw/Q16_지지_3ecf3369.txt /tmp/apf2_supp.xlsx
$P studies/00_debates/work/scripts/apf2_set1_genes.py /tmp/apf2_supp.xlsx

# G6PD 구 WHO class가 실제 권고를 가르는지
$P studies/00_debates/work/scripts/g6pd_who_class.py
```

조회 **40건**(재시도 포함) 전부 `ledger.tsv`, 원본은 `raw/`.
HTTP: 200 ×31 · timeout ×4 · 400 ×2 · 403 ×1 · 500 ×1 · 503 ×1.
Europe PMC가 이번에는 응답했다 — 3~5차의 503 ×7이 풀려 교차 축 하나가 복구됐다.

---

## 요약: 전제는 **절반만 참이었다**

| 선행연구 | 등급 | 무엇을 정답지로 썼나 | CPIC를 썼나 |
|---|---|---|---|
| **APF2** (Zhou·Pirmann·Lauschke, Pharmacogenomics J 2024) | 동료심사 | **CPIC 표현형 주석 145변이/10유전자**(Set 1) + in vitro 385(Set 2) | **썼다** |
| **Geck 2026** (Genome Biol, PMC13455394) | 동료심사 | ClinVar 해석(2025-09-25 접근) + 자체 큐레이션 G6PDcat + **2024 WHO** class | 안 썼다 |
| **G3 2026** (`jkag248`, PMID 42667690) | 동료심사 | MaveDB의 DMS 5종, 미스센스 26,198 | 안 썼다 |
| **Altman 원고** (bioRxiv 2026-08-05) | 프리프린트 | CYP2C9 DMS 활성 | **[모름]** — "clinical annotations"의 출처가 초록에 없다 |
| **Pucci 원고** (bioRxiv 2026-08-09) | 프리프린트 | "clinical annotations 또는 DMS, 문헌에서 수집" | **[모름]** |

**판정: 약하게 지지됨** — [근거]. 동료심사 3편 중 1편만 CPIC를 라벨로 썼다.
"이 분야가 CPIC 등급을 정답지로 쓴다"는 **그대로는 거짓**이고, 범위를 좁히면 참이다:
**약물유전자 전용 지도학습 앙상블(APF 계열)이 CPIC를 라벨로 쓴다.** DMS 기반 연구는 자기 측정과 ClinVar를 쓴다.

유도:
```
자료: APF2 Methods 원문 — "All missense variants with phenotypic annotations by the Clinical
      Pharmacogenetics Implementation Consortium (CPIC) were extracted as high evidence set
      (n = 145 variants across 10 genes). Variants with decreased function or loss-of-function
      were considered as deleterious, all other variants as functionally neutral."
      Set 2 = in vitro 385. 합 530을 5-fold CV로 학습·검증.
  ↓ Geck·G3의 방법 절을 같은 질문으로 읽는다
중간: Geck는 ClinVar + 자체 G6PDcat, G3는 MaveDB DMS. 둘 다 CPIC가 아니다.
  ↓ 셋을 "이 분야"로 묶을 수 있는지 본다
결론: 묶을 수 없다. 정답지가 셋으로 갈린다 — CPIC 라벨 / ClinVar / DMS.
```
반증 조회: `(CPIC AND ("gold standard" OR "ground truth") AND (benchmark* OR "variant effect predict*"))`
Europe PMC 63건. 상위 25건 읽음 — APF2와 G3 2026이 걸렸고, CPIC를 정답지로 쓴 **다른** 벤치마크는 미발견.
교차 확인: 원자료 재계산 축 — APF 2019(APF2의 전신, 참조 29)는 **CPIC를 안 썼다**(in vitro 337변이,
"suggested as gold standard sets"). → 고리는 2024년 APF2에서 처음 들어왔다. **일치**.

---

## Q3도 풀렸다 — 그리고 후보 B를 죽인다

**CPIC가 자기 절차를 이미 출판했다.** 두 편 다 OA다.

| 논문 | 무엇이 들어 있나 |
|---|---|
| Tibben 외, **AJHG 2025-10-31**, PMID 41175864 (PMC12766749) | 기능배정 프레임워크 전체 |
| Tibben 외, **Clin Pharmacol Ther 2026-08-06**, PMID 42560154 (PMC13446156) | TPMT·NUDT15 배정 |

**예측기 10종의 실명**(프레임워크 본문): PolyPhen-2, AlphaMissense, PROVEAN, MutationAssessor,
VEST, CADD, SIFT, REVEL, Likelihood Ratio Test, PhD-SNPg. OpenCRAVAT로 모아 돌린다.
**투표 규칙도 적혀 있다**: *damaging ≥6 / conflicting 4–5 / neutral ≤3*.

→ 후보 B의 첫 관문("CPIC 예측기 10종 목록 찾기")은 통과하지만, **B는 연구로서 폐기된다.**
목록·규칙·TPMT·NUDT15 배정 근거가 전부 CPIC 자신의 출판물에 있다. 5차에서 "새로 잰 것"이라고
쓴 TPMT 26/26·NUDT15 6/6의 예측기 인용은 **CPIC가 문서화한 절차의 관측치**다.

---

## 살아남은 발견: 라벨 의존 고리 (닫혀 있다)

**판정: 지지됨** — [근거]. 근거 등급: **양쪽 끝이 동료심사 논문**.

유도:
```
자료 ①: APF2(Pharmacogenomics J 2024) Methods — 고근거 라벨 Set 1 = CPIC 주석 145변이/10유전자.
         합 530(Set1 145 + Set2 385)을 5-fold CV로 학습. 결과절: "개선은 CPIC 주석이 있는
         임상적으로 중요한 변이에서 특히 뚜렷했다."
자료 ②: CPIC 프레임워크(AJHG 2025) 본문 — "CPIC utilizes variant effect prediction (VEP) tools
         that have been specifically evaluated for their performance in predicting pharmacogene
         variant function.28,29,30" 참조 28·29·30은 **전부 Lauschke 그룹**이고,
         **참조 30 = APF2**(Zhou·Pirmann·Lauschke 2024)다.
  ↓ ②가 도구 타당성의 근거로 든 것 중 하나가 ①이고, ①의 고근거 라벨이 CPIC 자신이다
중간: CPIC 라벨 → APF2의 평가 → CPIC의 예측기 선정 정당화 → CPIC의 새 라벨(2026 TPMT·NUDT15).
       시간 순서도 맞는다: 2024 APF2 → 2025-10 프레임워크 → 2026-08 TPMT·NUDT15 배정.
  ↓ 고리의 폭을 깎는다
결론: 고리는 있다. 단 **APF2를 통해서만** 들어오고(APF 2019는 in vitro 337로 깨끗하다),
       라벨 비중은 **145/530 = 27%**이며, **고리에 도는 것은 예측기의 점수가 아니라
       "이 예측기들이 약물유전자에서 타당하다"는 주장이다.** 10종 중 CPIC 라벨로 학습된 것은 없다.
```

반증 조회(2026-12-11, Europe PMC·OpenAlex): `"CPIC" AND circular*` 85건(상위 25 읽음),
`"data circularity" AND (pharmacogen* OR CPIC)` 4건, OpenAlex `pharmacogen AND circularity` 0건.
**이 고리를 지적한 문헌은 미발견이다 — "없다"가 아니다.** 개념 자체(data circularity)는
Livesey & Marsh가 확립했다(PPR574277 / Mol Syst Biol 2023).

교차 확인: **CPIC 자신의 두 문장이 어긋난다. 어긋남이 결과다.**

| 출처 | 문장 |
|---|---|
| TPMT/NUDT15 논문 (2026-08) | "Computational data were used to support assertions made from in vitro and clinical data **but did not override any functional assignments**." |
| 프레임워크 (2025-10), NAT2\*10 예시 | in vitro는 활성 감소를 보였으나 "the majority of VEPs predict that the defining variant is neutral" → 패널은 **uncertain function**을 배정했다. "In this manner, **VEPs have the potential to influence whether an actionable function is assigned** to an allele." |

→ "덮어쓰지 않는다"는 TPMT·NUDT15에 한정된 서술이고, 프레임워크는 VEP가 결과를 가른 사례를 스스로 든다.

**CPIC가 적어 둔 다음 계획이 고리를 더 조인다** (프레임워크 Limitations):
축적된 배정이 "will serve as a valuable training set for building and refining a scalable
semi-automated approach"라고 썼다. 즉 **VEP 투표를 근거에 포함한 배정으로 분류기를 학습시킬 계획**이다.

---

## 이번 회차에 죽은 축: G6PD × 2024 WHO 재분류

착수할 때는 가장 싼 축으로 봤다. **죽었다.**

자료: WHO는 1985년 분류(class I~V)를 2022년 기술자문단 권고로 개정했고
(Luzzatto 외, *Bull World Health Organ* 102:615-7, PMID 39070600, PMC11276151),
**class II와 III를 단일 class B로 합쳤다.** 이유는 두 class를 가르던 활성 10% 문턱을
개인 간 변이가 넘나들고, 두 class의 임상 양상이 같다는 것이다.
(초판은 여기에 "class V는 단일 증례라 폐기했다"를 덧붙였으나, **인용한 WHO 논문에 그 문장이 없다** —
reviewer 지적으로 삭제했다. 그 논문에 "class V"라는 문자열은 0회 등장한다.)

CPIC의 `clinicalfunctionalstatus`는 그 구 class 번호를 담는다 — `II/Deficient`, `III/Deficient`.
**그러나 번호는 권고를 가르지 않는다** [근거: `g6pd_who_class_out.txt`]:

| 구 class | 개수 | CPIC 표현형 |
|---|---|---|
| I | 86 | Deficient with CNSHA |
| II | **53** | **Deficient** |
| III | **37** | **Deficient** |
| IV | 5 | Normal |
| Uncertain function | 6 | Uncertain function |

II와 III가 같은 표현형으로 간다. `diplotype` 레코드 **17,765건 전체**(페이지 전부 수신) 중
구 class 번호로 시작하는 `generesult`는 **0건**이다.
전체 분포는 Deficient 11,925 · Deficient with CNSHA 3,827 · Indeterminate 1,113 ·
Variable 880 · Normal 20이다.
(초판은 `limit=2000`으로 잘린 1페이지를 "2,000건 중"으로 썼다 — 질의 artifact를 데이터로 쓴 것이고,
그 2,000건은 전부 `Deficient`여서 분포도 비대표였다. reviewer 지적으로 고쳤다. 결론은 유지된다.) → WHO의 II·III 병합은 CPIC의 실행 가능한 배정을 **바꾸지 않는다.**
남는 것은 표기뿐이다. 연구가 되지 않는다.

**부수로 확정된 수치 둘** (관문 133개가 아니라 **187개 전체**):
- `citations` 배열에 PMID 22293322이 있는 대립유전자 **187/187 (100%)**, `findings` 본문이
  그 PMID를 지목하는 것 **184/187 (98%)**.
- 근거 강도: limited **172/187 (92%)**, Inadequate 9, strong 3, Moderate 2, moderate 1
  (대소문자가 섞여 있다 — CPIC 레코드의 표기 불일치).
- `version` 집합 {217, 366, 367, 368}.

그리고 **그 출처의 정체가 확정됐다** (Q4 해소): PMID 22293322 =
Minucci 외, *Blood Cells Mol Dis* 48(3):154-65, 2012,
"Glucose-6-phosphate dehydrogenase (G6PD) mutations database: **review of the "old" and update
of the new mutations**" — **1차 연구가 아니라 변이 데이터베이스 리뷰**다. 비OA(`inEPMC: N`).
→ 4차의 "사실상 문헌 한 편"은 "**집계물 한 편**"으로 고쳐 써야 한다. 다른 주장이다.

---

## Claude 자신의 3~5차 판정 비판

사용자가 "비판적으로 공격하며 진행"을 요청했다. 가장 치명적인 것부터.

**① 가장 치명적 — "CPIC가 예측기를 인용한다"를 폭로처럼 썼다.**
4차는 이것을 "읽다가 나온 더 센 것"으로, 5차는 후보 B의 핵심으로 세웠다.
CPIC는 **2025-10에 절차를, 2026-08에 TPMT·NUDT15 배정을 스스로 출판했다**(둘 다 OA).
내가 잰 TPMT 26/26·NUDT15 6/6은 숨은 결함이 아니라 공개된 절차의 관측치다.
4·5차는 이 두 논문을 찾지 않았다 — Europe PMC가 503이었고, **PubMed로 같은 질문을 돌리지 않았다.**
접근 실패를 "자료 없음"처럼 끌고 간 것이 1차(MaveDB 빈 필드)·4차(미분류→공백)에 이어 **세 번째**다.

**② "순환"의 대상을 틀리게 지목했다.**
3~5차는 "예측기를 CPIC 등급으로 채점하면 순환"이라고 썼다. 정확히는
**CPIC 등급 배정에 그 예측기의 출력이 근거 파일로 들어가 있다**는 것이고, CPIC는
"덮어쓰지 않았다"고 명시한다. 측정한 것은 **인용 빈도**였고, 쓴 것은 **결정력**이었다.
둘은 다르다. 꼬리표가 [근거]일 수 없는 자리에 [근거]가 붙어 있었다.

**③ TPMT\*8을 반대로 읽었다.**
5차는 "예측기 10/10이 손상 없음인데 CPIC는 Decreased"를 답지의 결함으로 제시했다.
CPIC의 명시 정책은 "임상·in vitro가 in silico를 덮는다"이므로, 이 사례는 **정책이 지켜진 증거**다.
결함의 예로 든 것이 규정 준수의 예였다.

**④ 후보 C는 이미 수행됐다.**
5차의 C("DMS 두 축 × 등급 대조")가 노린 두 축 분석은 G3 2026이
**미스센스 26,198개**로 했다: CYP2C9 활성·발현 비동조 **1,236/4,421 (28%)**,
NUDT15 **1,364/2,844 (48%)**, AlphaMissense가 "안정하지만 활성 없는" CYP2C9 **195개 중 38개**를
likely-benign으로, "불안정하지만 티오푸린 저항성"인 NUDT15 **222개 중 140개**를 likely-pathogenic으로 점수.
→ 5차가 "[모름], 미확인"으로 남긴 "195개 중 38개"는 **이제 확정됐고 그들의 것이다.** C는 폐기.

**⑤ "측정 : 답지" 비교를 2차에서 수사로 썼다.**
5차가 이미 자진 교정했으나, 같은 종류의 과장이 "G6PD 답지가 5배 크다"(2차)에서
"사실상 문헌 한 편"(4차)으로 **반대 방향으로 한 번 더** 튀었다. 둘 다 질을 안 보거나 양을 안 봤다.
확정된 형태는 "집계물 한 편에 100% 의존, 강도 92% limited"다.

**버티는 것**: 관문 정의(등급 확정 ∧ 정의 변이 1개 ∧ 미스센스)와 정지코돈 교정은 이번 조회로
반박되지 않았다. CYP2C9 in vitro 전용 13/26(수동)도 CPIC 프레임워크의 증거 위계 서술과 모순되지 않는다.

---

## 후보 다시 세우기

| | 연구 | 6차 후 상태 |
|---|---|---|
| A | CPIC 등급 근거 구조 감사 | **동기 축소.** "숨은 결함 폭로"는 불가(CPIC가 출판). 남은 공간: 유전자 간 정량 비교와 "그 근거 위에서 무엇이 평가 가능한가" |
| B | 예측기 투표 vs 최종 등급 | **폐기.** CPIC가 목록·규칙·배정을 출판 |
| C | DMS 두 축 × 등급 대조 | **폐기.** G3 2026이 26,198변이로 수행. CPIC 등급 교차는 n=18·정상 0 |
| D | G6PD 등급 출처 추적 | **약화.** 출처 확정(Minucci 2012 집계물, 비OA). WHO 2024 축은 죽음 |
| **E** | CPIC↔APF2 라벨 의존 고리의 정량화 | **A의 한 절로 축소.** 고리는 증명되지만 겹침이 8/145 |
| **F** | **정답지 셋(CPIC 기능 / ClinVar / DMS)의 불일치 — G6PD** | **새로 생겼다.** 아래 |

### F — 정답지가 셋으로 갈린 것이 이 회차의 실제 결과다

6차가 확정한 것은 "분야가 CPIC를 쓴다/안 쓴다"가 아니라 **같은 질문(약물유전자 변이의 기능)에
서로 다른 정답지 셋이 교체 가능한 것처럼 쓰인다**는 것이다.

| 정답지 | 무엇을 재나 | 단위 | 약점 (이 저장소 측정) |
|---|---|---|---|
| CPIC 기능 등급 | **임상 투약**에 쓰는 기능 | haplotype | G6PD 강도 limited 172/187(92%), 집계물 1편 100% 인용 |
| ClinVar | 질병 병원성 | variant | Geck의 보정 기준이지만 투약과 다른 질문 |
| DMS | 생화학 축(활성·발현) | variant | 축이 갈린다: CYP2C9 28%, NUDT15 48% 비동조 (G3 2026) |

**빈 칸**: Geck 2026은 자기 점수를 **표현형·2024 WHO class·ClinVar**와 대조했고,
**CPIC 기능 등급과는 대조하지 않았다** — 본문에서 CPIC는 **단 1회, 참고문헌(Gammal 2022)으로만**
나온다 [근거: `raw/Q1_지지_90752cf8.txt` 본문 59,341자 전수 검색].
즉 **투약이 실제로 쓰는 답지와 다중화 측정이 맞는지는 측정되지 않았다.**

**F의 첫 관문**(5차 후보 C의 관문을 이 틀로 되살린 것): Geck의 활성 8,228 · 발현 점수와
CPIC G6PD 관문 133개의 겹침을 센다. **20개 미만이면 폐기.**
Geck가 가능한 미스센스를 거의 모두 쟀으므로 겹침은 크다고 본다 [추론 — 출발점: 초록의 8,570 미스센스].

**F가 CPIC 쪽에서 갖는 하중**: CPIC G6PD 등급은 rasburicase·primaquine·tafenoquine 회피 권고로
직결되고(Gammal 2022), 그 등급의 92%가 limited 강도다. 측정이 등급과 어긋나는 지점이 있으면
그것은 투약 권고에 걸린 불일치다 [추론 — 어긋남의 유무는 아직 안 쟀다].

### E의 첫 관문을 같은 회차에 실행했다 — **통과했으나 정량적으로 느슨하다**

사전 기준: TPMT·NUDT15가 APF2의 CPIC 라벨 10유전자에 들어 있으면 고리가 조인다.
Springer 정적 링크로 보충표를 받아 셌다
[근거: `apf2_set1_genes_out.txt`, 스크립트 `apf2_set1_genes.py`, 원본 `raw/Q16_지지_3ecf3369.txt`].

Set 1 = **145행 / 10유전자** (APF2 본문의 "145 variants across 10 genes"와 일치).
열은 `gene, chr, start_grch37, stop_grch37, ref, alt, allele, rsid, protein_exchange,
activity_score, function, function_category` — 라벨이 **CPIC 활성값·기능 범주** 그대로다.

| 유전자 | 변이 수 | CPIC가 등급 근거에 VEP 투표를 인용하는 비율 |
|---|---|---|
| **DPYD** | **76 (52%)** | — |
| CYP2C9 | 26 | 1/26 (4%) |
| CYP2B6 | 12 | — |
| CYP2C19 | 8 | 0 |
| CYP2D6 | 8 | — |
| **TPMT** | **7** | **26/26 (100%)** |
| SLCO1B1 | 4 | — |
| UGT1A1 | 2 | — |
| **NUDT15** | **1** | **6/6 (100%)** |
| ABCG2 | 1 | — |

**판정: 관문은 통과, 고리는 느슨하다** — [근거].
분모를 밝힌다: **8 = TPMT 7 + NUDT15 1**이다. 출력 파일(`apf2_set1_genes_out.txt`)이 찍는
`34 / 145`는 **CYP2C9 26을 포함한** 수이고, CYP2C9의 VEP 인용률은 1/26(4%)이라 여기서는 뺐다.
TPMT·NUDT15는 들어 있으나 **8/145 = 5.5%**뿐이고, APF2의 CPIC 라벨 집합을 지배하는 것은
**DPYD 76개(52%)**다. CPIC가 VEP 투표를 가장 많이 인용하는 두 유전자와 APF2가 CPIC에서
가져온 라벨의 겹침은 변이 8개다.

→ **E는 독립 연구로 서지 않는다.** 고리는 구조적으로 존재하고 문헌으로 증명되지만
(CPIC가 APF2를 도구 타당성 근거로 인용 ∧ APF2가 CPIC를 라벨로 사용),
"그 순환이 등급을 오염시킨다"는 **정량적 하중이 없다**. E는 A의 한 절로 축소한다.

같은 표에서 새로 보이는 것: **DPYD가 APF2의 CPIC 라벨 절반이다.** 이 저장소는 DPYD를
한 번도 보지 않았다(1~6차 전부 G6PD·CYP2C9·CYP2C19·TPMT·NUDT15). [모름]

---

## 5b. 오독·계획 점검

- **계획을 사실로 쓰지 않았는지**: CPIC의 "semi-automated scoring system"은 프레임워크
  Limitations의 **장래 목표**다. 위에서 "계획"으로 표시했다.
- **분모 확인**: G6PD 100%·98%·92%는 **187개 전체** 분모다. 4차의 98%는 **관문 133개** 분모였다.
  섞어 쓰지 않도록 둘을 분리해 적었다.
- **APF2의 27%**는 학습·교차검증 합집합(530) 대비 Set 1(145)이다. 벤치마크 그림(Fig 1)은
  Set 1 145와 Set 2 385를 **따로** 보고하므로, "벤치마크의 27%"로 읽으면 오독이다.
- **APF2의 "CPIC 주석 변이에서 특히 개선"은 5-fold CV 안의 값**이고, 독립 시험셋은
  PharmGKB·ClinVar 146변이(정확도 92%)다. CPIC 특이 주장은 held-out이 아니다 [근거: Methods·Fig 4].

---

## 종합: **PIVOT** (두 번째)

3차의 PIVOT은 "보정 → 감사"였다. 6차의 PIVOT은 **"답지의 결함 감사 → 답지가 셋으로 갈린 것"**(후보 F)이다.

경로는 이랬다. 전제(Q1)를 풀려고 선행연구 5편의 방법 절을 읽었더니 **정답지가 셋으로 갈려 있었다**
(CPIC 라벨 / ClinVar / DMS). 그 과정에서 감사가 겨눈 결함 대부분을 **CPIC가 먼저 출판했음**을 확인해
B를 폐기하고, 두 축 DMS 분석이 **G3 2026에 이미 있음**을 확인해 C를 폐기했다.
새로 보인 고리(E)는 같은 회차에 관문을 실행해 **정량 하중이 없음**을 확인하고 A의 한 절로 내렸다.
남은 것은 **투약이 쓰는 답지(CPIC)와 다중화 측정의 대조가 비어 있다**는 것이다.

**가장 위험한 가정**: Geck의 G6PD 점수와 CPIC 관문 133개가 충분히 겹친다.
**검증 실험**: MaveDB score set을 받아 CPIC 관문 변이와 1:1 대조한 수를 센다. 20개 미만이면 F 폐기.

**뒤집히는 조건**: ① 겹침이 20개 미만 → F 폐기, 이 연구는 종료 후보.
② Geck의 보충자료(Table S3)나 G6PDcat에 CPIC 등급 대조가 이미 있다 → F 폐기.
③ CPIC G6PD 등급이 Geck의 점수와 어긋나지 않는다 → 감사의 결론이 "답지는 버틴다"로 바뀐다.
그것도 결과다(약점 개수를 채우지 않는다).

## 검토 상태

**reviewer 미검토.** 커밋 후 띄운다(4차에서 "커밋한 뒤 reviewer"를 규칙으로 적었다).
특히 볼 것: ① "참조 30 = APF2"의 참조 번호 대조 ② 145/530 = 27%의 분모 ③ G6PD 187 vs 133 분모 분리.

---

## 증거 원장 (요약 — 원본은 `ledger.tsv` 40행, 응답은 `raw/`)

| 명제 | 쿼리/엔드포인트 | DB | 날짜 | 역할 | 쓴 근거 |
|---|---|---|---|---|---|
| Q1 | `PMC11129946/fullTextXML` | Europe PMC | 2026-12-11 | 지지 | APF2 Methods: Set 1 = CPIC 주석 145변이/10유전자, Set 2 = in vitro 385, 합 530 5-fold CV |
| Q1 | `PMC13455394/fullTextXML` | Europe PMC | 2026-12-11 | 지지 | Geck 2026: ClinVar(2025-09-25) + G6PDcat + WHO 2024 class. CPIC 본문 1회(참고문헌) |
| Q1 | `crossref /works/10.1093/g3journal/jkag248` (unixsd) | Crossref | 2026-12-11 | 지지 | G3 2026 초록 전문: MaveDB DMS 26,198, CYP2C9 1,236/4,421, NUDT15 1,364/2,844, AM 38/195·140/222 |
| Q1 | `api.biorxiv.org/details/.../741616`, `.../742561` | bioRxiv | 2026-12-11 | 교차 | Altman·Pucci 초록. 정답지 = CYP2C9 DMS / "clinical annotations"(출처 미기재) |
| Q1 | `biorxiv.org/content/early/.../source.xml` | bioRxiv | 2026-12-11 | 지지 | **403** — 원고 본문 실패 |
| Q1 | `DOI:"10.64898/..."` ×2 | Europe PMC | 2026-12-11 | 교차 | 두 원고 `inEPMC: N` — 전문 미색인 확인 |
| Q3 | `"variant effect predictors" AND "CPIC" AND "allele functionality"` | Europe PMC | 2026-12-11 | 지지 | 2건 → CPIC 자신의 방법 논문 두 편 발견 |
| Q3 | `PMC12766749/fullTextXML` | Europe PMC | 2026-12-11 | **반증** | 예측기 10종 실명 + 투표 규칙(≥6/4–5/≤3) + 참조 28·29·30(=APF2) + NAT2\*10 + Limitations의 학습셋 계획 |
| Q10 | `PMC13446156/fullTextXML` | Europe PMC | 2026-12-11 | **반증** | TPMT/NUDT15 논문: 같은 10종, "did not override any functional assignments" |
| Q11 | `PMC6462826/fullTextXML` | Europe PMC | 2026-12-11 | 교차 | APF 2019는 in vitro 337변이, CPIC 미사용 → 고리는 APF2에서 시작 |
| Q4 | `esummary pubmed 22293322` + `EXT_ID:22293322` | PubMed·Europe PMC | 2026-12-11 | 지지·교차 | Minucci 2012, *Blood Cells Mol Dis* 48(3):154-65, 변이 DB 리뷰, 비OA |
| Q7 | `(CPIC AND ("gold standard" OR "ground truth") AND (benchmark* OR "variant effect predict*"))` | Europe PMC | 2026-12-11 | 지지 | 63건, 상위 25 읽음. CPIC를 답지로 쓴 다른 벤치마크 미발견 |
| Q12 | `PMC11276151/fullTextXML` | Europe PMC | 2026-12-11 | 지지 | WHO 2024: class II+III → B 병합, V 폐기, 이유는 10% 문턱의 개인 간 변이 |
| Q12 | `api.cpicpgx.org/v1/allele?genesymbol=eq.G6PD`, `/diplotype` | CPIC | 2026-12-11 | 지지 | 187개 / 구 class 분포 / II·III 모두 `Deficient` / diplotype 2,000건 중 로마숫자 0 |
| Q13 | `(G6PD AND CPIC AND ("WHO class" OR reclassif*))` | Europe PMC | 2026-12-11 | 반증 | 35건, 해당 지적 미발견 |
| Q15 | `"CPIC" AND circular*` / `"data circularity" AND (pharmacogen* OR CPIC)` | Europe PMC | 2026-12-11 | 반증 | 85건(상위 25) / 4건 — 이 고리 지적 미발견 |
| Q15 | `title_and_abstract.search:pharmacogen AND circularity` | OpenAlex | 2026-12-11 | 교차 | 0건 |
| Q16 | `static-content.springer.com/esm/.../41397_2024_338_MOESM1_ESM.xlsx` | Springer | 2026-12-11 | 지지 | Set 1 145행·10유전자 실측: DPYD 76 · CYP2C9 26 · … · TPMT 7 · NUDT15 1 |

**실패한 조회**: bioRxiv 403 ×1, Europe PMC `supplementaryFiles` timeout·404, CPIC `change_log?genesymbol` 400
(그 열이 없다), Geck DOI 직접 질의 timeout 1회(`EXT_ID`로 우회).

**커밋하지 않은 원본**: 논문 전문 XML 6건(APF2·APF 2019·Geck 2026·CPIC 프레임워크·CPIC TPMT/NUDT15·WHO 2024)과
Springer 보충 xlsx 1건은 논문 원문이므로 제외했다(CLAUDE.md 커밋 규칙 5). 목록은 `raw/.gitignore`,
재현은 `ledger.tsv`의 URL로 다시 받는다. G3 2026 초록은 Crossref 메타데이터라 남겼다.
