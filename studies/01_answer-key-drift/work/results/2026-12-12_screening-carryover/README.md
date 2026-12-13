# 다음 연구 후보 선별 — 네 후보에 관문 A·B를 걸고, 남은 하나를 권고 층까지 밀어 봤다

절차: `prior-art-first.md` (종료한 감사가 남긴 절차. 이 저장소의 `study/free-topics` 브랜치에 있고
이 브랜치에는 없어서 링크를 걸지 않는다). 후보마다 **관문 A(자료)와 관문 B(선점)를 따로** 적는다.

자리 선택: 이 선별은 `studies/00_debates`(주제 선정 공간)에 둔다. 이 폴더의
`evidence_query.py`·`ledger.tsv`를 재사용하기 때문이다. 후보가 연구로 승격되면
`study/<약칭>` 브랜치와 워크트리를 새로 만든다.

이 문서는 `reviewer` 검토(지적 24건)를 받아 전면 수정한 판이다. 무엇이 어떻게 바뀌었는지는 §5.

## 재현

```bash
cd /home/neojun6007/research/.worktrees/pgx-answer-key-audit
P=/home/neojun6007/research/.venv/bin/python
S=studies/00_debates/work/scripts; R=studies/00_debates/work/results/2026-12-12_next-candidates
C=<스크래치패드의 빈 폴더>        # 기능 배정 표를 날짜별로 받는 곳
DIP=<또 다른 빈 폴더>            # 유전형-표현형 표
REC=<또 다른 빈 폴더>            # 권고 표
# 세 캐시를 반드시 **다른 폴더**로 둔다: 세 스크립트가 모두 <cache>/<날짜>/<이름>.xlsx 를 쓰고
# fetch()는 파일 존재·크기만 보므로, 같은 폴더를 주면 조용히 엉뚱한 파일을 재사용한다.

# 1) CPIC 변경 이력이 기계로 읽히나 (후보 C1 관문 A, 1차 경로)
$P $S/cpic_revision_history.py  --out $R > $R/cpic_revision_history_out.txt
# 2) 과거 버전 파일이 남아 있나 (2·3차 경로)
$P $S/cpic_file_history.py      --out $R > $R/cpic_file_history_out.txt
$P $S/cpic_snapshot_probe.py    --out $R > $R/cpic_snapshot_probe_out.txt
$P $S/cpic_snapshot_scope.py    --out $R > $R/cpic_snapshot_scope_out.txt
# 3) 기능 배정 표 74개 버전 x 17유전자 diff (관문 A 본 측정)
$P -I -W ignore $S/cpic_version_diff.py --cache $C --out $R > $R/cpic_version_diff_out.txt
# 4) 유전형->표현형 드리프트와 원인 분해
$P -I -W ignore $S/cpic_phenotype_drift_pilot.py --cache $DIP --out $R > $R/cpic_phenotype_drift_pilot_out.txt
$P -I -W ignore $S/cpic_phenotype_drift_pilot.py --cache $DIP --out $R --audit DPYD CYP2B6 TPMT > $R/cpic_phenotype_drift_audit_out.txt
# 5) 적응증별 권고 분기 (후보 E1) — 5번이 받아 둔 최신판 권고 파일을 읽는다
$P -I -W ignore $S/cpic_indication_divergence.py --cache $REC --date <최신 릴리스 날짜> --out $R
# 5) 투약 권고 층까지의 전파 (A부 권고표 드리프트 / B부 합성 / C부 전이 전수)
$P -I -W ignore $S/cpic_recommendation_drift.py --cache $REC --dip-cache $DIP --out $R > $R/cpic_recommendation_drift_out.txt
# 6) 사건의 시간 분포와 종류x유전자 분해 (3번의 사건 표만 읽는다 — 내려받는 것이 없다)
$P $S/cpic_drift_timeline.py --out $R > $R/cpic_drift_timeline_out.txt
# 7) 인구 빈도 가중 (3번의 사건 표를 입력으로 쓴다 — 3번 뒤에 돌려야 한다)
$P $S/cpic_drift_frequency_weight.py --out $R > $R/cpic_drift_frequency_weight_out.txt
```

출력 표: `cpic_version_events.tsv`(사건 977건), `cpic_phenotype_drift_pilot.tsv`(1,640행),
`cpic_recommendation_drift_A.tsv`(약물별), `cpic_recommendation_transitions.tsv`(전이 79개, 권고문 전문),
`cpic_recommendation_drift_B.tsv`(유전형별, 전이 id 참조), `cpic_indication_divergence.tsv`,
`cpic_drift_frequency_weight.tsv`,
`cpic_function_change_events.tsv`.
선행연구 조회 **27건**은 `ledger.tsv`(HTTP 200 22건 · timeout 4건 · 500 1건), 원본은 `raw/`.
**Europe PMC가 이번에도 간헐적으로 죽었고(timeout 4건), PubMed eutils로 우회했다** — 절차 1단계를 쓴 자리다.

---

## 0. 이번에 찾은 자료 — 답지의 과거판이 공개 경로에 남아 있다

CPIC `file_artifact.url`은 `https://files.cpicpgx.org/data/report/<릴리스날짜>/...` 꼴이고,
릴리스 날짜는 API `file_artifact_history.changedate`로 나온다. **그 날짜의 파일이 실제로 받힌다.**

| 답지의 층 | 파일 수 | 버전 날짜 | 어디까지 실증했나 |
|---|---|---|---|
| 대립유전자 정의 ALLELE_DEFINITION | 20 | 73 | 표본 1파일 × 최근 8날짜 (8/8) |
| 기능 배정 ALLELE_FUNCTION_REFERENCE | 17 | 74 | **전 범위 전수**: 17유전자 × 74날짜 중 1,199개 수신, 미수신 59 |
| 유전형→표현형 DIPLOTYPE_PHENOTYPE | 16 | 76 | **양 끝점 전수**: 16파일 중 2022-01-28판 13개·최신판 16개 |
| 표현형 정의 GENE_PHENOTYPE | 17 | 71 | 표본 1파일 × 최근 8날짜 (8/8) |
| 투약 권고 RECOMMENDATION | 109 | 90 | **양 끝점 전수**: 109파일 중 2022-01-28판 **63개**·최신판 109개 |
| 집단 빈도 FREQUENCY | 20 | 76 | 표본 1파일 × 최근 8날짜 (7/8, 404 하나) |

[근거: `cpic_snapshot_scope_out.txt`, `cpic_snapshot_probe_out.txt`, `cpic_version_missing.json`,
`cpic_recommendation_drift_missing.json`, `cpic_phenotype_drift_pilot_out.txt`]

- 404가 섞이고 층마다 파일 크기가 날짜별로 달라지는 것(크기 3~6종)에서, 날짜 경로가 **현재판 리다이렉트가 아니라 실제 스냅샷**이라고 본다. **[추론]**
- 범위는 층마다 다르다. 기능 배정은 NAT2가 **74날짜 중 16개**(최근 등재), ABCG2가 73개뿐이다.
  권고는 2022-01-28에 63/109파일만 있다(나머지 46개는 그때 없던 약물).
- 따라서 "답지 전체를 70~90개 시점으로 복원할 수 있다"는 **전 범위를 실증한 층이 하나(기능 배정)**이고
  나머지는 양 끝점 또는 최근 8시점만 확인한 상태에서의 **[추론]**이다. 중간 시점을 쓰려면 층별로 다시 받아야 한다.

이 자료는 이 저장소가 이번에 처음 확인했다 — 선행연구가 이 아카이브를 쓴 사례는 **미발견**이다
(PubMed `CPIC AND (archive* OR "version history" OR release OR longitudinal)` 12건, 2026-12-12. "없다"가 아니다).

---

## 1. 후보별 판정

### C1. CPIC의 근거 강도 라벨은 교정되어 있는가 — **폐기(조건부 재개)**

질문: Limited 강도로 단정한 기능 배정이 Definitive보다 나중에 더 자주 번복되는가.

**관문을 바꿨다는 사실을 먼저 적는다.** 사전 등록한 관문 A는 `cpic_version_diff.py` docstring의
"2개 이상 유전자에서 기능 배정 변경 30건 이상"이었고, 실측 **64건·7유전자로 통과**했다
(출력 파일의 판정도 "통과"다). 그 뒤 "설명변수가 존재하는가"라는 **다른 기준으로 폐기**했다.
`prior-art-first.md` 2단계의 "바꿨으면 바꿨다고 쓴다"에 따라 그 사실을 여기 남긴다.

- **관문 B(선점): 통과.** 같은 구조의 질문은 **생식세포 변이 쪽에 이미 있다** —
  "Distinct rates of VUS reclassification are observed when subclassifying VUS by evidence level"
  (Genet Med 2025, PMID 40035215), "Is 'likely pathogenic' really 90% likely? Reclassification data
  in ClinVar" (Genome Med 2019, PMID 31752965). 약물유전자에서 같은 것을 한 문헌은 **미발견**
  (PubMed `("strength of evidence"[tiab] OR "level of evidence"[tiab]) AND pharmacogen*[tiab] AND
  (revision OR reclassification OR change*)` 7건, 2026-12-12).
- **폐기 사유(설명변수 부재).** [근거: `cpic_version_diff_out.txt`]
  - 실질 재배정 64건 중 **61건이 변경 직전 강도가 빈값**이고, 값이 있는 3건은 **전부 `inadequate`**다.
    즉 **Limited 대 Definitive 대비는 n = 0이다.** 분석 대상이 아예 없다.
  - **47/64건은 재배정과 동시에 강도도 바뀌었다** — 사후에 덮어써진 값이라 "배정 당시 강도"로 쓸 수 없다.
  - 위 둘은 한 원인의 두 표현이다: 강도 열은 유전자별로 특정 릴리스에서 **처음 채워지고**(강도최초기입 181건),
    TPMT·NUDT15는 그 릴리스가 재배정 릴리스와 같다.
  - 최신판 강도 충족률은 793/1279(62%)이고 CFTR·RYR1·CYP3A5·UGT1A1·CACNA1S는 **0%**다.
- **뒤집히는 조건**: 강도 라벨이 채워진 뒤의 배정에서 재배정이 쌓이면 열린다. 다만 재배정은
  **8개 (유전자, 릴리스쌍) 묶음에 전부 몰려** 있어(TPMT 22 / RYR1 11·4·2 / CYP2D6 9 / NUDT15 5 /
  CYP2B6 4 / SLCO1B1 3) 연간 비율로 외삽할 수 없다. 언제 열릴지는 **[모름]** — 판단에는 다음 몇 개
  릴리스에서 재배정이 어떤 간격으로 나오는지가 필요하다.

### C2. FDA 표와 CPIC 권고의 불일치 — **관문 B 미달, 폐기**

[근거: PubMed, 2026-12-12] "Comparison of FDA Table of Pharmacogenetic Associations and
Clinical Pharmacogenetics Implementation Consortium..." (Am J Health Syst Pharm 2022, PMID 35230418).
같은 축에 PMID 33425802(CPIC·DPWG vs 약품 라벨), 31830522(규제기관 간 지침 이질성),
31715018(PGx 라벨 규제 평가)이 더 있다. **선점.**

### C3. 약물유전체 밖의 답지(DILI 인과성 RUCAM, DDI 등급표) — **관문 B 미달, 폐기**

- RUCAM: Europe PMC 746건. 이미 **후속 도구(RECAM)와의 비교 평가**가 나와 있다
  (Liver Int, PMID 43128185). 운영 공동체가 자기 답지를 스스로 감사·교체하는 중이고,
  이는 `prior-art-first.md` 0단계 **축 ②(자원 관리자의 자기 방법 논문)**에서 걸리는 경우다.
- DDI: Europe PMC 547건. "Computational approaches for drug-drug interaction prediction:
  a systematic review of data sources, modeling strategies, and evaluation frameworks"(PMID 42137320)가
  자료 출처·평가틀을 이미 정리했다.
- 둘 다 이 저장소에 축적이 없어 0단계 비용도 가장 크다 — 1차부터 다시 시작해야 한다. **[추론]**

### C4. 답지 버전 드리프트를 **원인별로 분해**한다 — **관문 A·B 통과. 남는 후보**

질문: 같은 유전형을 가진 사람의 **처방 지시**가 답지 판이 바뀌면서 얼마나 달라지는가, 그리고
그 변화는 **(i) 기능 재배정 (ii) 커버리지 확대 (iii) 용어·분류체계 이주 (iv) 유전형→표현형 사상 변경
(v) 활성점수 구간 재정의 (vi) 권고표 개정** 중 무엇에서 오는가.

**관문 B(선점): 통과하되 여유가 좁다.** 환자 수준 **총량**은 이미 두 편이 쟀다.
- PREDICT(J Pers Med 2021, PMID 34834403 / PMC8617828): 15,619명 재처리, 비사망자 중
  **21%가 CYP2C19\*1/\*17 재해석**. **전문을 읽었다**(44,198자). 원인을 **정성적으로 지목한다** —
  "consistent with term standardization efforts", "CYP2D6 activity score ranges have been redefined
  for phenotype definitions". 그러나 각 원인의 **몫을 수치로 나누지 않았고**, 한 기관의 환자 집합이다.
- Pharmacogenomics 2025(PMID 40109143, Cung 외, doi 10.1080/14622416.2025.2479409):
  **전문을 읽었다**(2026-12-13, 사용자가 PDF 제공. 비OA라 API로는 받히지 않았다).
  Johns Hopkins 단일 기관, 정신과 환자 **143명**, 2014~2021년에 **GeneSight(Myriad) 조합형 패널**로
  검사받은 결과를 **2024년 10월자 CPIC 정의 한 판**과 대조했다. 유전자는 CYP2B6·CYP2C19·CYP2C9·CYP2D6 **4개**.
  81/143(57%)이 1개 이상 변경, 유전형→표현형 번역 572건 중 재해석 93건(16.3%).
  CYP2C19 rapid가 0→38명(27%), CYP2D6 poor+ultrarapid가 34/143→16/143(p=0.005).
  재해석 확률은 검사 후 경과 연수와 **무관**했다(p=0.71).

  **원인 분해는 하지 않았다.** Discussion이 원인 **셋을 이름으로만** 든다 —
  "inconsistency between the laboratory interpretations and CPIC at the time of reporting,
  inconsistent genotype-to-phenotype translations from the laboratory, and updated
  genotype-to-phenotype translations by CPIC during the study period."
  각 몫을 수치로 나누지 않았고, Limitations에서 "검사소에 따라 달라진다"고 분리 불가를 인정한다.
  권고 층은 **정성 서술만** 있다(escitalopram·PPI·voriconazole·codeine/tramadol 예시).
  CPIC은 **2024년 한 시점의 스냅샷**으로 쓰였고 버전 계열로 쓰이지 않았다.
- PHARMWATCH(Clin Transl Sci 2026, PMID 42876374)는 star allele 해석의 **분석층 보강 틀** 제안이다
  (초록 확인). 시간축을 다룬다는 서술은 초록에 없다 — 전문 미확인.
- 답지의 릴리스 아카이브를 써서 원인별 몫을 센 연구는 **미발견**이다(§0의 조회 + 위 조회, 2026-12-12).

**관문 B 확정(2026-12-13): 통과.** 가장 가까운 두 편의 전문을 모두 읽었다
(PREDICT PMC8617828, Cung 외 PMID 40109143). 둘 다 **총량을 재고 원인을 이름으로만 들며,
각 원인의 몫을 수치로 나누지 않았다.** 둘 다 CPIC을 **한 시점의 스냅샷**으로 쓰고 버전 계열로 쓰지 않았으며,
권고 층을 정량화하지 않았다. 보충자료는 Cung 외 쪽이 비OA라 열지 못했으나, 본문에 분해가 없으므로
보충자료가 판정을 바꿀 여지는 작다. **[추론]**

**관문 A(자료): 통과.** §2가 실측값이다.

---

## 2. C4 파일럿 실측

### 2-1. 기능 배정 층: 74개 버전 × 17유전자

[근거: `cpic_version_diff_out.txt`, `cpic_drift_timeline_out.txt`, `cpic_version_events.tsv`.
미수신 59건 = NAT2 58 + ABCG2 1. 유전자별 분해는 `cpic_drift_timeline_out.txt`의 "종류 x 유전자"에서 왔다]

| 사건 | 건수 | 유전자 |
|---|---|---|
| **추가**(새 대립유전자) | **487** | RYR1 298 · CFTR 65 · CYP2D6 39 · MT-RNR1 25 · NUDT15 15 · CYP2C9 14 · CYP2B6 11 · NAT2 7 · 그 외 13 |
| 삭제 | 44 | MT-RNR1 25 · SLCO1B1 6 · CYP2D6 4 · G6PD 4 · CYP3A5 3 · CFTR 1 · NUDT15 1 |
| **강도 최초 기입**(빈 칸 → 값) | **181** | CYP2D6 122 · CYP2B6 30 · TPMT 20 · G6PD 6 · NUDT15 3 |
| 근거 강도 **변경**(값 → 다른 값) | **4** | CYP2D6 2 · SLCO1B1 2 |
| **실질 재배정**(확정 라벨이 걸린 변경) | **64** | TPMT 22 · RYR1 17 · CYP2D6 9 · NUDT15 5 · CYP2B6 4 · G6PD 4 · SLCO1B1 3 |
| 불확실 상태 간 재분류(unknown ↔ uncertain) | 18 | CYP2D6 15 · CYP2B6 2 · TPMT 1 |
| 분류체계 이주(G6PD 확정 라벨 → 1985 WHO 로마숫자) | 176 | G6PD |
| 표기 정정 / 분류체계 내 변경 | 1 / 2 | G6PD |

분류 기준은 코드(`classify()`)에 있고, 그 근거는 CPIC `term` 표를 스크립트가 직접 조회해 출력에 남긴다:
`Unknown function` = "No literature describing function or the allele is novel",
`Uncertain function` = "Literature supporting function is conflicting or weak".
**둘은 다른 상태이므로 '용어 통일'로 묶지 않고 따로 센다.** 넓은 정의의 재배정은 64 + 18 = **82건**이다.

가르지 않으면 재배정이 64 + 176 + 18 + 1 + 2 = **261건**으로 보인다. 그 대부분이 G6PD 한 유전자의
한 릴리스(2022-08-25 → 2022-09-14)에서 일어난 분류체계 교체다.

**유보 셋.**
- G6PD 이주 176건 중 `no function` 136개가 `i/deficient with cnsha`와 `ii/deficient`로 **쪼개졌다**.
  CNSHA 동반 여부라는 **새 정보가 들어온 것**이므로 "판단 변화가 아니다"는 절반만 맞다.
  반대로 `uncertain function` → 결핍 등급 4건은 새 어휘에도 uncertain이 남아 있어 **실질 재배정으로 셌다**.
- RYR1 17건 중 2건은 `c.14582G>A`와 `c.1589G>A`가 **하루 사이에 서로 반대 방향으로** 바뀐 것이어서
  입력 오기의 익일 정정일 가능성이 높다. **[추론]** 그 2건을 빼면 62건이다.
- `classify()`의 WHO 등급 정규식은 G6PD 어휘에 맞춰 쓴 것이다. 자기 어휘를 쓰는 유전자가
  새로 들어오면 조용히 `기능변경`으로 집계된다. RYR1의 `malignant hyperthermia associated`를
  재배정으로 센 것은 그 라벨이 `uncertain function`과 **같은 표에 공존**하기 때문이다.

→ **추가 487건 대 실질 재배정 64건.** 답지는 주로 자라고 드물게 뒤집는다. 다만 추가의 61%가
RYR1 한 유전자의 일회성 대량 등재여서, RYR1을 빼면 189 대 43이다. 이 비는 **대립유전자 개수비이고
환자 수와는 다른 양**이다 — 환자 쪽은 2-3·2-4가 센다.

### 2-2. 유전형→표현형 층: 2022-01-28판 대 2026-12-11판

[근거: `cpic_phenotype_drift_pilot_out.txt`, `cpic_phenotype_drift_pilot.tsv`]

분모에 들어간 유전자 **12/16개**. 2022-01-28판이 없거나 유전형 표가 읽히지 않아 빠진 것:
ABCG2 · G6PD · MT-RNR1 · NAT2. **분류체계를 전면 교체한 G6PD가 분모에서 빠져 있다**는 점에 주의한다.

양쪽 판에 모두 있는 유전형 **20,140개 중 표현형 판정이 바뀐 것 1,640개 (8.14%)**.
새로 들어온 유전형 **67,650개**(RYR1 59,153 · CYP2D6 6,396 · CYP2C9 959 · CYP2B6 473).
사라진 유전형: CYP2D6 586 · SLCO1B1 237 · CYP3A5 24.

**원인 분해** — `indeterminate`(CPIC가 판정을 내리지 않은 상태)를 기준으로 가른다:

| 방향 | 건수 | 뜻 |
|---|---|---|
| `indeterminate` → 확정 | **1,180 (72.0%)** | **새 판정**(커버리지 확대) |
| 확정 → 다른 확정 | **382 (23.3%)** | **번복** |
| 확정 → `indeterminate` | **78 (4.8%)** | **단정 철회** (전부 CYP2B6) |

유전자별로 방향이 갈린다: TPMT 706건 = 새 판정 464 + 번복 242, SLCO1B1 246건 = 새 판정 243 + 번복 3,
CYP2D6 547건 = 새 판정 453 + 번복 94, RYR1 28건은 전부 번복, CYP2B6 78건은 전부 단정 철회.

두 유전자의 원인을 추적했다.
- **TPMT 706/946**: 22개 대립유전자가 `uncertain → no function`으로 재배정된 직접 귀결이다
  (2025-10-27 → 2026-02-03). 2022판 `indeterminate` 527개가 2026판 63개로 줄었다 —
  **TPMT는 단정을 거둬들인 것이 아니라 새로 내렸다.**
- **SLCO1B1 903 → 741**: `*3,*7,*12,*13,*38,*46` 6개가 2025-09~10에 표에서 삭제되어 유전형 237개가
  사라지고, `*48,*49` 추가로 75개가 들어왔다. 표현형 변경 246건은 `*39/*41/*45`가
  `uncertain|unknown → no function`으로 바뀐 결과다. 2022판 SLCO1B1은 903개 중 **837개(93%)가 indeterminate**였다.

검증(`--audit`)으로 세 artifact를 걸러냈다:
- DPYD의 "활성점수 변경 3,024건"은 **전부 서식**(`'2'` → `'2.0'`)이었다 → 숫자 비교로 바꾸자 0건.
  CYP2D6도 2,501 → **803건**, CYP2C9는 351 → **0건**이 됐다.
- `indeterminate`는 2022판에도 있던 라벨이다 → 라벨 신설 artifact가 아니다.
- 2026판은 표현형 문자열에 유전자 접두어를 붙인다(`CYP2C19 Normal Metabolizer`) → 정규화했다.

### 2-2-b. 시간 분포 — 드리프트는 **지속적이지 않고 몇 번의 개정이다**

[근거: `cpic_drift_timeline_out.txt`. 사건 표만 읽으므로 새로 내려받는 것이 없다]

| 종류 | 건수 | 몇 개 릴리스에 분포 | 절반이 들어 있는 릴리스 수 (전체 74개 중) |
|---|---|---|---|
| 실질 재배정 | 64 | **8개** | **2개** |
| 추가 | 487 | 18개 | **1개** |
| 강도 최초 기입 | 181 | 4개 | 1개 |
| 분류체계 이주 | 176 | 1개 | 1개 |
| 불확실 상태 간 변경 | 18 | 3개 | 1개 |

실질 재배정 64건이 들어 있는 릴리스 8개:
`2026-02-03` TPMT 22 + NUDT15 5 (27건) · `2026-06-17` RYR1 11 · `2023-03-09` CYP2D6 9 ·
`2024-07-25` CYP2B6 4 · `2022-09-14` G6PD 4 · `2023-12-15` RYR1 4 · `2025-09-25` SLCO1B1 3 ·
`2023-07-14` RYR1 2.
추가 487건의 절반은 `2023-12-15` 한 릴리스의 RYR1 291건이다.

**이것이 §3의 뒤집히는 조건 ③을 직접 때린다.** 답지는 달마다 조금씩 흐르는 것이 아니라
**특정 가이드라인 발표에 붙어 계단식으로 움직인다**(2026-02-03은 CPIC TPMT/NUDT15 기능배정 논문
PMID 42560154 시기와 맞고, 2026-06-17은 CPIC change_log의 RYR1 기능 변경 항목과 맞는다. **[추론]** —
릴리스 날짜와 출판 날짜를 변이별로 대조하지는 않았다).

따라서 **"주기적으로 재해석하라"는 권고는 "이 8개(또는 그에 상당하는) 릴리스 뒤에 재해석하라"로
좁혀진다.** 이 서술이 §3 결론 5의 실제 내용이다. 동시에 연구의 크기도 줄어든다 —
5년간의 실질 사건이 **8개 릴리스**다.

### 2-3. 투약 권고 층 — 드리프트는 여기까지 전파되고, 여기서 가장 커진다

[근거: `cpic_recommendation_drift_out.txt`, `cpic_recommendation_drift_A.tsv`·`_B.tsv`]

**A부. 권고표 자체의 변경.** 2022-01-28판이 있는 약물 63/109개를 비교했다.
공통 (표현형 키) **1,407개 중 권고문 변경 155개, 권고등급 변경 30개**. 권고가 하나라도 바뀐 약물 **17/63개**
(azathioprine·mercaptopurine·thioguanine 각 34, paroxetine 12, citalopram·escitalopram 각 6,
ondansetron·tropisetron 각 5, clopidogrel·rasburicase·simvastatin 각 4 …).

**B부. 합성.** 단일 유전자 약물 43개로 (유전형 × 약물 × 적응증) **161,814건**을 2022 답지와 최신 답지로
각각 끝까지 통과시켰다: `rec(pheno(diplotype))`.

| | 건수 | 비율 |
|---|---|---|
| 처방 지시가 달라짐 (문구 변경 포함, 넓은 기준) | **18,676** | **11.54%** |
| 그중 **CPIC 권고등급 자체가 바뀜** (엄격 기준) | **10,020** | **6.19%** |

**원인 분해**(넓은 기준 18,676건):

| 원인 | 건수 |
|---|---|
| 권고표 개정만 | 10,935 |
| 표현형 판정 변경만 | 6,765 |
| 활성점수 구간 재정의 + 권고표 | 561 |
| 활성점수 구간 재정의만 | 388 |
| 표현형 + 권고표 | 27 |

→ **처방 지시가 달라지는 가장 큰 원인은 유전형 해석(답지)이 아니라 권고표 개정이다**(58.6%).
PREDICT 전문이 정성적으로 지목한 두 원인 중 활성점수 구간 재정의의 몫이 **949건(5.1%)**으로 분리된다.

**C부. 실질과 문구를 가른다.** 서로 다른 전이 **79개**가 18,676건 전부를 덮는다.
CPIC 자신의 통제어휘(`Classification of Recommendation`)가 바뀐 전이 **59개 → 10,020건**은 실질 변경이고,
등급이 같고 문구만 바뀐 전이 **20개 → 8,656건**은 사람이 읽어야 한다. 전수를 출력에 남겼다.
- 실질 쪽 예: `codeine`·`tramadol`·`hydrocodone`·`desipramine`의 `no recommendation → 실제 용량 지시`,
  `atomoxetine`의 `no recommendation → "initiate with 40 mg/day…"`, `fosphenytoin`의 `optional → n/a`(권고 철회),
  `paroxetine`의 `moderate → optional` 및 `optional → moderate`.
- 문구 쪽 예: `ondansetron`·`tropisetron`의 "insufficient evidence demonstrating clinical impact…" →
  "no recommendation based on insufficient evidence" (뜻이 같은 손질).

**유보.** 권고문을 90자로 잘라 저장했던 판에서는 capecitabine·fluorouracil 전이가 "문구동일"로 찍혔다.
그것은 절단 artifact였고, 전문 비교로 고쳤다. `판별불가`로 분류됐던 388건도 원인이 **활성점수 변경**임을
찾아 별도 범주로 옮겼다.

### 2-4. 인구 빈도 가중 — 실제로 몇 %의 사람에게 닿는가

[근거: `cpic_drift_frequency_weight_out.txt`·`.tsv`. CPIC `population_frequency_view`의
`freq_weighted_avg`를 유전자 안에서 합해 $p_g$를 만들고, HWE로 $1-(1-p_g)^2$, 유전자 간 독립으로
$1-\prod_g (1-p_g)^2$. 여기서 $p$는 **빈도 합**이며 유의확률이 아니다]

| 집단 | 실질 재배정된 대립유전자 **보유** 기대 비율 | 상위 기여 대립유전자 (빈도, 표본 수) |
|---|---|---|
| Sub-Saharan African | **10.98%** | CYP2B6 \*22 (0.031, **n=1,860**) · TPMT \*8 (0.024, **n=1,752**) |
| East Asian | **6.28%** | NUDT15 \*5 (0.011, n=32,727) · \*6 (0.013, n=32,727) |
| European | 5.07% | CYP2B6 \*22 (0.014, n=69,572) |
| Latino | 4.23% | NUDT15 \*4 (0.018, n=60,324) |
| African American/Afro-Caribbean | 3.60% | CYP2B6 \*22 (0.011, n=549) · TPMT \*8 (0.0065, n=2,563) |
| Central/South Asian | 1.31% | CYP2D6 외, 모두 0.005 미만 |
| Near Eastern | 0.94% | 같음 |
| American · Oceanian | 0.00% | 재배정 대립유전자의 빈도 레코드가 있으나 값이 0이다 |

**유보 넷.**
1. **집단 간 순위를 주장할 정밀도가 없다.** Sub-Saharan African의 10.98%는 각각 **단일 연구**
   (n≈1,800, freq_min = freq_max)인 두 레코드에 거의 전부 기댄다. European·East Asian 쪽은
   n이 3만~7만이다. 표본 규모가 두 자리 다른 값을 같은 표에서 비교하는 것이므로,
   "부담이 가장 크다"가 아니라 **"현재 CPIC가 수록한 빈도로는 이렇게 계산된다"**로만 읽어야 한다.
2. 이 값은 "해당 대립유전자를 하나 이상 **보유**할 기대 비율"이고 **"판정이 바뀔 비율"이 아니다**.
   이형접합 보유자는 판정이 안 바뀌는 경우가 많으므로, 판정 변경자 비율로 읽으면 **상한** 쪽이다.
3. 집단별 빈도가 없는 대립유전자를 0으로 셌다 — 그 방향으로는 **하한**이다.
   재배정 64개 중 빈도 값이 있는 것은 집단에 따라 Oceanian 1개 ~ European 33개다.
4. "추가" 열(집단에 따라 0.41~100%)은 G6PD 참조 대립유전자 등 **흔한 정상 대립유전자가 빈도를 지배**해
   거의 전원이 해당한다. 기술적으로 맞지만 임상적으로는 "흔한 정상 대립유전자가 표에 들어왔다"는 뜻이어서
   위 표에 넣지 않았다. **[추론]**

---

## 3. 종합 판정

**판정: 후보 C4를 다음 연구로 올린다. 관문 B는 잠정 통과다** —
[근거: §0 자료 확인 + §2 실측(공개 API·공개 파일 직접 조회와 이 저장소의 실행 출력) + 선행연구 조회 27건].
선행연구 쪽 등급은 **미발견**이며, 동료심사 2편이 인접한다(한 편 전문 확인, 한 편 접근 불가).

C4가 수치로 말할 수 있는 것 — 파일럿이 이미 전부 계산했다:
1. 같은 유전형을 가진 사람의 처방 지시가 2022→2026 사이에 **6.19%(엄격) ~ 11.54%(넓게)** 달라진다.
2. 그 변화의 가장 큰 원인은 유전형 해석이 아니라 **권고표 개정**(58.6%)이고, 표현형 판정 변경은 36.2%,
   활성점수 구간 재정의는 5.1%다.
3. 표현형 판정 변경 1,640건 자체도 **번복(23.3%)보다 새 판정(72.0%)이 많다** — 답지는 주로 자란다.
4. 답지는 확정 라벨을 거의 뒤집지 않는다: 추가 487 대 실질 재배정 64.
5. 구현 문헌의 권고("주기적으로 재해석하라")를 **언제·어디를 재해석해야 하는지**로 좁힐 수 있다 —
   시간축으로는 실질 사건이 릴리스 **8개**에 몰려 있고(§2-2-b), 대상으로는 약물·적응증별로
   극단적으로 갈린다(fosphenytoin 64.8% vs codeine 5.2%).

**이 판정이 뒤집히는 조건**
- ① **해소됐다(2026-12-13).** PMID 40109143 전문을 읽었고 원인 분해가 없었다(§1).
  대신 새 한계가 드러났다 — 아래 ⑤.
- ② 2022-01-28보다 이전 스냅샷이 없다. CPIC는 2010년부터 운영됐으므로 **이력의 앞 12년을 못 본다.**
  그 구간을 본 연구가 있으면 비교 우위가 줄어든다. **[모름]**
- ③ **이 조건은 발동했다.** 기능 배정 층의 시간 분포를 직접 세어 보니(§2-2-b) 실질 재배정 64건이
  릴리스 **8개**에만 있고 절반이 **2개**에 들어 있다. "지속적 드리프트"가 아니라 "몇 번의 개정"이다.
  논지를 그에 맞게 줄였다 — 아래 §3 결론 5가 그 형태다. 권고·표현형 층을 전 릴리스로 확장하면
  같은 모양이 나올 것으로 본다. **[추론]** (아직 양 끝점만 쟀다.)
- ④ 다중 유전자 약물(63개 중 20개)과 적응증별 시트를 넣으면 분모가 달라진다. 지금 수치는
  **단일 유전자 약물 43개**에 대한 것이다.
- ⑤ **C4의 관측 창이 큰 사건 둘을 놓친다.** Cung 외가 재해석의 동인으로 지목한 두 변경은
  CYP2C19 \*1/\*17의 `rapid metabolizer` 표현형 신설(**2016년 voriconazole 가이드라인**)과
  CYP2D6 \*10 활성점수 **0.5 → 0.25**(2019년 CPIC·DPWG 합의, 활성점수 1.0 유전형이 normal에서
  intermediate로 이동)이다. 둘 다 **2022-01-28보다 앞서** 있고, `files.cpicpgx.org`의 가장 이른
  스냅샷이 2022-01-28이므로 C4는 이 둘을 볼 수 없다.
  → C4의 11.54%는 **전 기간의 드리프트가 아니라 2022~2026 구간의 값**이고, 임상 문헌의 57%·21%와
  직접 비교할 수 없다. 문서에서 그렇게 쓰지 않는다.

**폐기한 후보 셋은 다시 열지 않는다**: C1은 설명변수 부재(조건부), C2·C3는 선점.

---

## 4. 다음 연구로 올릴 때 할 일 (순서)

1. PMID 40109143 전문 확보 → 관문 B의 "잠정"을 떼거나 후보를 내린다.
2. 중간 시점 전수화: 기능 배정은 이미 74판 전수. 유전형→표현형·권고를 **전 릴리스**로 확장해
   변화가 시간에 어떻게 분포하는지 센다(③을 직접 검사한다).
3. 다중 유전자 약물과 적응증 시트를 넣어 분모를 완성한다.
4. 빈도 가중을 **유전형 단위**로 바꾼다(지금은 대립유전자 보유 기준이라 상한 쪽이다).
   gnomAD나 1000 Genomes 유전형으로 직접 세는 쪽이 CPIC 수록 빈도보다 표본이 크다.
5. G6PD를 분모에 넣는다(2022-01-28판이 없어 빠져 있다. 다른 시작 날짜를 쓰면 들어온다).

---

## 5. reviewer 검토 반영 (지적 24건)

| # | 지적 | 조치 |
|---|---|---|
| 1 | TPMT의 변경 방향을 반대로 썼다(`→ indeterminate` 0건) | §2-2에서 정정. TPMT는 새로 판정을 내린 쪽(464건이 indeterminate에서 나옴). `→ indeterminate` 78건은 CYP2B6 단독 |
| 2 | 개수비 8:1로 환자 수준 인과를 주장 | §2-1에 "개수비이고 환자 수와 다른 양"을 명시. 환자 쪽은 §2-3(권고 층 합성)이 센다. RYR1 제외 시 189:43도 적었다 |
| 3 | `unknown ↔ uncertain`을 용어 통일로 뺀 것이 CPIC 정의와 모순 | `classify()`에서 분리해 **불확실상태간변경 18건**으로 따로 센다. CPIC `term` 표 조회를 스크립트에 넣어 정의를 출력에 남긴다. 재배정 60 → **64**(+G6PD 4) |
| 4 | "강도 변경 185"의 181건은 최초 기입 | **강도최초기입 181 / 강도변경 4**로 분리. §2-4의 "강도변경 100%" artifact도 함께 사라졌다(제 원인 진단이 틀렸다) |
| 5 | C1의 관문을 통과 후 바꿨다 | §1에 **관문을 바꿨다는 사실을 먼저** 적었다. 더 날카로운 형태(Limited 대비 n=0)로 다시 썼다 |
| 6 | 8.14%를 원인별로 분해하지 않았다 | 스크립트에 분해를 넣었다: 새 판정 1,180 / 번복 382 / 단정 철회 78. SLCO1B1·TPMT 원인도 §2-2에 적었다 |
| 7 | audit 출력이 현재 코드로 재현되지 않는다 | 수정 후 코드로 다시 생성했다 |
| 8 | 8.14%의 분모가 전체 유전자가 아니다 | 스크립트가 분모 유전자 수와 빠진 유전자를 출력한다. **12/16개**(G6PD 포함 4개 제외)를 §2-2에 명시 |
| 9 | "74개 버전 × 17유전자"가 사실과 다르다 | §0·§2-1에 NAT2 16판·ABCG2 73판·미수신 59건을 적었다 |
| 10 | ledger 건수 불일치 | **27건**(200 22 / timeout 4 / 500 1)으로 정정 |
| 11 | 출력에 없는 숫자(1~33, 243, 183) | 1~33은 스크립트 출력으로 옮겼다. 261은 표의 값을 더해 산출 과정을 적었다. 176/180 혼동을 정정 |
| 12 | American·Oceanian "빈도 자료 없음"이 틀렸다 | "레코드는 있으나 값이 0"으로 정정 |
| 13 | 빈도에 표본 수가 없다 | `subjectcount`·`freq_min`·`freq_max`를 받아 대립유전자 단위로 출력. §2-4에 n을 함께 적고, 집단 순위 주장을 철회했다 |
| 14 | `p=`가 유의확률로 오독된다 | §2-4 머리글에 "빈도 합이며 유의확률이 아니다"를 적었다 |
| 15 | `prior-art-first.md` 링크가 이 브랜치에서 끊긴다 / "네 번째 조건" 오인용 | 링크를 걸지 않고 어느 브랜치에 있는지 적었다. C3 사유를 **0단계 축 ②**로 고쳤다 |
| 16 | 체크리스트 미완인데 관문 B 통과를 선언 | **"잠정 통과"**로 내렸다. 전문 1편 확보·1편 접근 불가·보충자료 미열람을 §1에 적었다 |
| 17 | 재현 블록으로 `*_out.txt`가 안 생긴다 | 리다이렉션을 넣고, 캐시 폴더를 **세 개로 분리**해야 하는 이유(조용한 재사용 위험)를 적었다 |
| 18 | `requirements.txt`에 openpyxl 없음 | `pip freeze`로 다시 고정(openpyxl 3.1.5, xlrd 2.0.2 추가) |
| 19 | G6PD 180건에 실질 판정 4건이 섞였다 | `classify()`를 고쳐 **확정 라벨에서만** 이주로 센다. 이주 **176건**, uncertain→등급 4건은 재배정. CNSHA 분할 유보도 적었다 |
| 20 | `classify()`가 G6PD 하드코딩이라 일반화 안 된다 | §2-1에 한계와 RYR1을 재배정으로 센 근거(같은 표 공존)를 적었다 |
| 21 | RYR1 2건은 익일 정정으로 보인다 | §2-1 유보에 적고 "빼면 62건"을 병기 |
| 22 | §0의 "전부 복원 가능"이 [근거]가 아니다 | 층별로 **어디까지 실증했는지**를 표에 넣고 전체 주장을 **[추론]**으로 내렸다 |
| 23 | 꼬리표 없는 평가·예측 문장 | 해당 문장에 꼬리표를 붙이거나 수치 서술로 바꿨다. PMID 42137320 제목을 전체로 고쳤다 |
| 24 | `_hub` 끊긴 링크 9개 (선존), 이 브랜치 `_hub`가 한글 폴더명 | **고치지 않았다.** 이 브랜치의 `_hub`는 `study/free-topics`의 영어 폴더명 개편 이전 상태다. 허브는 최상위 체크아웃이 정본이므로 거기서 링크를 건다 |

검토가 "문제 없다"고 명시한 것: 7개 스크립트의 재현(바이트 동일), `work/data/` 무변경,
금지 커밋 대상 없음, `.venv`·`-I`·빈 폴더 처리, 공개 DB 호출 코드의 파일 보존,
인용 서지 9건 역추적, G6PD 이주 판정의 타당성, TPMT 22·CYP2D6 9·RYR1 15건 재배정의 실재,
빈도 가중식, 중복 계상 없음, `git status`에 다른 연구 파일 없음.

---

## 6. 넓은 2차 탐색 — 후보 10개를 더 세우고 관문 B부터 걸었다

이번 계열(답지 감사)에만 머물지 않도록, 사용자 관심축(PGx · 정량약리 · 인과추론 · 유전체 AI)으로
후보를 다시 세워 PubMed로 관문 B를 먼저 걸었다. 조회는 `ledger.tsv`에 claim `E1`~`E10`으로 남는다
(2026-12-12. Europe PMC를 피하고 PubMed를 썼다. NCBI 요청 제한으로 429가 2건 나 재시도했다).

| 후보 | 질문 | 판정 | 결정 근거 |
|---|---|---|---|
| **E1** 적응증별 권고 분기 | 같은 유전형·같은 약물인데 적응증마다 권고가 갈리는가 | **폐기(규모)** | 적응증 시트가 2개 이상인 약물이 **109개 중 5개**뿐. 그 안에서는 52개 키 중 33개(63.5%)가 권고문, 9개가 권고등급이 갈린다 [근거: `cpic_indication_divergence.tsv`]. 현상은 실재하나 연구 단위로는 작다 |
| **E2** CPIC→FDA 라벨 반영 지연 | CPIC가 권고를 바꾼 뒤 미국 라벨은 언제, 얼마나 따라오는가 | **살아남음** | 관문 A 열림: DailyMed가 SPL **전 버전 이력**(버전 18개, 날짜 포함)과 **버전별 본문**(178,882자, CYP2C19 loss-of-function 절 포함)을 준다 [근거: `raw/E2_*`]. 관문 B: 지연을 잰 문헌 **미발견**. 가장 가까운 것은 단면 비교 PMID 33425802(2020), 국가별 라벨 조사(PMID 41016862 브라질 2026, 40662687 요르단 2025) |
| **E3** DMS 교차 실험실 재현성 | 같은 단백질을 다른 연구실이 측정하면 얼마나 일치하는가 | **폐기(선점)** | `Why variant effect predictors and multiplexed assays agree and disagree`(Nat Commun 2026, PMID 42805995) |
| **E4** phenoconversion이 권고를 무효화하는 비율 | 병용 저해제 때문에 PGx 권고가 성립하지 않는 비율 | **폐기(선점)** | `Drug-Induced CYP2D6 Phenoconversion Among Individuals with a Psychiatric Disorder: Prevalence…`(Pharmaceutics 2026, PMID 42942849), `Quantitative Bias Analysis of Drug-induced phenoconversion and signal dilution…`(PMID 42989044, 인과추론 처리까지) |
| **E5** PGx 층화 시험 설계 추세 | genotype-guided 시험의 설계·종결점이 어떻게 변해 왔나 | **폐기(장르 포화)** | landscape·prevalence 논문이 계속 나온다(PMID 42960703 등). 검색어를 바꿔도 같은 장르로 수렴 |
| **E6** CPIC 권고가 "표준치료와 동일"인 비율 | 유전형을 봐도 처방이 안 바뀌는 비율과 그 변화 | **폐기(선점 인접)** | `The Value of Clinical Pharmacogenomic Guidelines That Recommend Standard of Care Over Genotype-Based Prescribing`(Clin Pharmacol Ther 2024). 자료는 있으나 결론 자리가 겹친다 |
| **E7** 활성점수 체계의 내부 일관성 | 같은 활성점수가 약물마다 다른 표현형·권고로 사상되는가 | **폐기(붐빔 + 중복)** | 운영 기관 쪽이 체계를 **교체하는 중**이다(`A Precise Activity System for Pharmacogenetics Based on Estimation of CYP2D6 Allelic Percentage Activity`, Clin Pharmacol Ther 2026). 유전형-표현형 관계 자체도 popPK·PBPK로 다뤄진다(PMID 37221697, 36015360). 이 저장소의 `cyp2d6` 연구와도 겹친다 |
| **E8** 정의 층 버전 드리프트 | 정의 표가 바뀌면 **같은 염기서열**이 다른 대립유전자로 불리는가 | **폐기(선점)** | 아래 별도 항 |
| **E9** Project Optimus 이후 용량 선택 | 항암제 조기 용량 최적화가 설계·결과를 어떻게 바꿨나 | **폐기(붐빔 + 자산 거리)** | 통계·정책 그룹이 선점(PMID 43127946 Pharm Stat 2027, 42693294, 42806861). 이 저장소에 축적이 없다 |
| **E10** PGx 효과추정치의 설계 의존성 | RCT와 관찰연구가 왜 다른 값을 내는가 (target trial·negative control) | **폐기(자료 부재)** | 개인 수준 코호트가 필요하고 이 저장소에는 없다. 공개 API로는 닿지 않는다 |

### E8의 선점은 C4의 여유도 좁힌다 — 방향을 흔드는 사실

**`Dynamic star allele definitions in Pharmacogenomics: impact on diplotype calls, Phenotype
predictions and statin therapy recommendations`** (Front Pharmacol 2025, PMID 40487404).

- PharmVar v6.2까지의 **정의 변천**을 축으로, GeT-RM 70샘플의 **1,400 유전형**을
  Aldy·PyPGx·StellarPGx 세 호출기로 재호출했다.
- 20개 약물유전자 중 **15개에서 불일치**, **272개(19.4%) 유전형이 구식**. SLCO1B1이 가장 심하고,
  한 샘플(NA19226)의 **statin 투약 권고가 바뀐다**.
- 즉 "정의 버전 → 유전형 호출 → 표현형 → CPIC 권고"의 사슬은 **이미 출판됐다.**

C4에 남는 차이를 깎아서 적는다.
1. 그들의 시간축은 **PharmVar 정의(명명법)**이고, C4의 시간축은 **CPIC 자신의 세 층**
   (기능 배정 · 유전형→표현형 · 권고표)이다.
2. 그들은 **CPIC 권고표를 현재판으로 고정**했다. C4의 측정에서 처방 지시 변화의 **가장 큰 원인이
   바로 그 권고표 개정(58.6%)**이었으므로, 지배적 성분이 그들 설계에 들어 있지 않다.
3. 단위가 다르다: 70샘플 1,400 유전형 대 답지의 유전형 공간 전체(161,814 유전형×약물×적응증).
4. 그들은 원인을 분해하지 않았다("구식 호출"이 한 덩어리다).

**또 하나.** 검사소 번역 차이 성분도 이미 측정돼 있다 — `Variability Between CPIC Guidelines and a
Commercial Pharmacogenetics Laboratory…`(Front Pharmacol 2022, PMID 35814245): CYP2D6 28.8%,
CYP2C19 32.2% 불일치(205명). PMID 40109143이 섞어 놓은 두 성분 중 이쪽은 따로 출판돼 있다.

→ **C4의 판정을 내린다. "다음 연구로 올린다"에서 "권고표 축으로 좁혀서만 남긴다"로 내린다.**
남는 질문은 **"CPIC가 자기 권고표를 개정하는 것이 환자 수준 지시 변화의 지배적 원인인가"** 하나이고,
그 수치는 이미 있다(§2-3). 정의층·호출기·검사소 축은 모두 닫혔다.

### 2차 탐색 뒤의 순위, 그리고 1순위를 돌려 본 결과

| 순위 | 후보 | 상태 |
|---|---|---|
| 1 | **E2** CPIC→라벨 반영 지연 | **폐기.** 관문 A를 돌렸고 미달이다 → [2026-12-12_label-lag-gate](../2026-12-12_label-lag-gate/README.md) |
| 2 | **C4(좁힌 판)** 권고표 개정의 지배성 | **유일하게 남은 후보.** 측정은 §2-3에 끝나 있다 |
| — | 나머지 12개 후보(C1·C2·C3·E1·E3~E10) | 폐기 |

**E2를 왜 버렸나** (요약. 전체는 위 링크)
- CPIC 쪽은 문제 없었다: 날짜 붙은 권고 변경 **90건·약물 36개**(2022-01-28 이후 56건·33개),
  파일 내 Change log와 API `change_log`가 연도 분포까지 일치한다.
- 라벨 쪽에서 막혔다: 약물 12개 중 내용변경이 잡힌 것이 **4개**(사전 등록 기준 5개)이고,
  그 4개의 토큰 차이가 **±1로 왕복**해(TPMT 33→40→33 등) 실질 변경과 서식 잡음을 가르지 못한다.
- 막힌 이유는 대상이다: **미국 브랜드 라벨의 PGx 문구가 거의 변하지 않는다**
  (Strattera 54문장/30판 2011~2026 불변, VFEND 80문장/30판 2016~2026 불변, 12약물 중 8개 불변).
  같은 기간 CPIC는 90번 바꿨다. 잴 지연이 없다.
- 관문을 바꾸지 않았다. 사전 등록한 두 조건(개수·신뢰성)에 모두 걸렸으므로 폐기로 적는다.

### 남은 한 걸음

후보 14개 중 **좁힌 C4 하나**가 남았다. 그 수치는 이미 다 나와 있다(§2-3):
(유전형×약물×적응증) 161,814건 중 **11.54%**가 다른 처방 지시를 받고, 엄격히 보면 **6.19%**,
원인은 **권고표 개정 58.6%** · 표현형 36.2% · 활성점수 재정의 5.1%.
그리고 §2-2-b가 그 변화가 **릴리스 8개에 몰려 있다**는 것을 보였다.

선행 조건이던 **1번(PMID 40109143 전문 확보)은 2026-12-13에 해소됐다** — 원인 분해가 없었다.
남은 것은 §4의 2~5이고, 전부 공개 자료로 된다.

**그리고 전문을 읽어서 논지가 하나 선명해졌다. [추론]**
두 임상 연구가 지목한 동인(CYP2C19 \*1/\*17 rapid 신설 2016, CYP2D6 \*10 활성점수 0.5→0.25 2019)은
**표현형 정의 층**의 변화이고 **2019년 이전**이다. 반면 2022~2026 구간을 직접 재 보면
처방 지시 변화의 지배적 원인은 **권고표 개정(58.6%)**이고 표현형 변경은 36.2%다.
즉 **드리프트의 체제가 바뀌었을 수 있다** — 정의가 흔들리던 시기에서 권고가 고쳐지는 시기로.
이것이 C4가 할 수 있는 말 중 기존 문헌과 가장 적게 겹치는 것이다.
직접 근거는 두 시기를 같은 방법으로 재지 못했다는 데서 멈춘다(2022년 이전 스냅샷이 없다).
