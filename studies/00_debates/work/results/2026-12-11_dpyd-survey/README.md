# 8차 — DPYD도 막혔고, 감사의 논지가 선점됐다. 이 연구를 종료한다

스킬: [evidence-debate](../../../../../.claude/skills/evidence-debate/SKILL.md)
대상: 7차가 남긴 마지막 후보 G(DPYD) + 이 연구선 전체

## 재현

```bash
cd /home/neojun6007/research/.worktrees/pgx-answer-key-audit
P=/home/neojun6007/research/.venv/bin/python
S=studies/00_debates/work/scripts/evidence_query.py; R=2026-12-11_dpyd-survey

$P $S --run $R --claim Q23 --role 지지 --url 'https://api.mavedb.org/api/v1/score-sets/search' --data '{"text": "DPYD"}'
$P $S --run $R --claim Q25 --role 지지 --url 'https://www.ebi.ac.uk/europepmc/webservices/rest/PMC12971486/fullTextXML'
```

조회 8건은 `ledger.tsv`, 원본은 `raw/`.
**Europe PMC가 이 회차 중간에 다시 503을 냈고, PubMed `efetch`로 우회했다** — 6차의 교훈을 적용한 자리다.

---

## 1. DPYD: 측정이 없다 (후보 G 폐기)

| 질문 | 결과 |
|---|---|
| Q23. DPYD에 MaveDB score set이 있는가 | **0건** [근거: `raw/Q23_지지_40b3e71d.txt`, `numScoreSets: 0`] |
| Q24. DPYD 다중화 측정 문헌이 있는가 | Europe PMC 176건 중 상위 18 읽음, 해당 없음 — **미발견** |

**판정: 후보 G 폐기** — [근거]. 이유는 선점이 아니라 **자료 부재**다.
"답지 × 측정" 틀 자체가 DPYD에서는 성립하지 않는다. 다중화 측정이 예탁돼 있지 않다.

**[추론]** DPYD에서 측정에 해당하는 것은 DMS가 아니라 **환자 체내 표현형**이다
(말초혈 DPD 활성, 혈장 우라실/디하이드로우라실 비). 출발점은 Q24 검색에 걸린
Clin Pharmacol Ther 2026(PMID 42839587, "DPD Genotype-Phenotype Correlations in Plasma and
Peripheral Blood…")과 Pharmaceuticals 2026(PMID 42943248, "Genotype-Phenotype Predictive Gap in
Pre-Emptive Screening of DPD Deficiency")이다. 그 틀은 이 저장소가 설계한 감사가 아니고,
이미 그 분야의 주된 연구 주제다 — 조사하지 않았다. [모름]

---

## 2. 감사의 논지가 선점됐다 (결정적)

DPYD를 찾다가 다른 것이 걸렸다.

**Hajto 외, *The Pharmacogenomics Journal*, 2026, PMID 41803106 / PMC12971486,
`10.1038/s41397-026-00399-0`** — "Computational variant predictors for pharmacogenomics:
from evaluation of single alleles to assessment of adverse drug reactions to antidepressants."
공저자에 **Fowler**(다중화 측정 분야)와 Boyle이 있다.

**판정: 이 연구선의 논지는 반대됨(선점)** — [근거]. 근거 등급: 동료심사 논문.

유도:
```
자료: 본문 전수 검색 결과 [raw/Q25_지지_26c38768.txt, 133,397자]
      ① 평가 대상: CADD·FATHMM-XF·PROVEAN·MutationAssessor·SIFT·PhyloP100·**APF·APF2**
         + 신규 PharmGScore·PharmMLScore
      ② 정답지를 **세 층**으로 썼다 —
         · PharmVar v6.0.10의 star allele 정의와 **배정된 임상 기능** (541 대립유전자)
         · CYP2C9·CYP2C19 **다중화 측정** (활성 1,329 · 발현 1,459 변이, >0.8 vs <0.2로 이분)
         · **UK Biobank 전장엑솜 200,642건** + 항우울제 치료결과 기록
      ③ 순환을 명시적으로 다뤘다: "this analysis **circumvented the issue of circularity
         between training and evaluation processes** by testing the tools on previously
         unseen variants"
      ④ 결론: 예측기가 "star allele 분류를 따라잡거나 능가한다"
         (ROC-AUC 최대 0.85 대립유전자 정의 / 0.95 in vitro, TPR 최대 0.99 엑솜)
      ⑤ 제안: "moving beyond the traditional discretized classification into metabolizer classes"
  ↓ 이 저장소가 1~7차에 세운 논지와 겹치는지 센다
중간: 겹친다. 이 연구의 논지는 "답지가 약한 고리이고, 답지가 무엇에 기대는지가
      어떤 평가가 가능한지를 정한다"였다. ④는 그 결론을 **답지보다 예측기가 낫다**는
      형태로 이미 말하고, ③은 이 저장소가 "순환"으로 공격하려던 지점을 설계로 막았고,
      ⑤는 3차에 폐기한 "보정" 방향의 대안까지 제시한다.
  ↓ 남은 차이를 깎는다
결론: 남는 차이는 **정답지의 출처 감사**뿐이다. Hajto는 답지를 **채점 기준으로 쓰되
      그 근거를 세지 않았고**(본문에 CPIC 언급 **0회**, PharmVar 기능 배정을 그대로 씀),
      이 저장소는 그 근거를 셌다(G6PD 187/187이 집계물 1편, limited 92% 등).
      그러나 그 셈만으로는 연구 단위가 되지 않는다 — **CPIC가 절차를 스스로 출판했기 때문이다**(6차).
```

교차 확인: 같은 검색에 Tremmel·Lauschke 외 리뷰(*Pharmacogenomics* 2025, PMID 40401639)가
걸렸다 — ML 기반 PGx 예측기 전반과 기질 특이성·엡피스타시스까지 전망으로 다룬다. **일치**(분야가 이미 이 질문을 정리하고 있다).

**유보**: Hajto가 쓴 정답지는 **PharmVar**의 기능 배정이고 CPIC가 아니다(본문 CPIC 0회).
PharmVar 기능 배정과 CPIC 기능 등급이 같은 값인지는 **확인하지 않았다** — [모름].
다만 이 유보는 선점 판정을 뒤집지 않는다. 겹치는 것은 답지의 *정체*가 아니라 *논지*다.

---

## 3. Claude의 1~7차 판정 비판 — 반복된 실패 하나

7차가 "선점 검색을 저자·그룹 단위로 돌린다"고 교훈을 적었다. **8차는 그 교훈대로 하지 않아도
걸렸다** — DPYD 검색의 부수 결과였다. 즉 **1~7차 동안 분야 전체를 겨눈 검색을 한 번도 돌리지 않았다.**

세어 보면 선점 발견의 경로가 전부 우연이다.

| 회차 | 무엇이 선점을 알려줬나 |
|---|---|
| 1차 | 원안 제목으로 Crossref 검색 (의도한 검색) |
| 2차 | MaveDB 레코드의 `primaryPublicationIdentifiers` (스키마를 다시 보다가) |
| 6차 | `"variant effect predictors" AND "CPIC" AND "allele functionality"` (Q3를 풀려다가) |
| 7차 | `G6PD AND (multiplexed OR …) AND (CPIC OR …)` (F의 반증 쿼리) |
| **8차** | **DPYD 검색의 부수 결과** |

**연구 주제를 고르기 전에 "이 분야에서 지난 24개월 무엇이 나왔는가"를 먼저 돌려야 했다.**
1차에서 원안의 제목만 검색하고 인접 공간을 훑지 않은 것이 7회차에 걸쳐 비용을 만들었다.
[근거: 위 표의 각 회차 판정문]

---

## 4. 종합: **이 연구를 종료한다**

원칙 1에 따라 적는다.

- **왜 불가인가**: 자료 부재가 아니라 **선점**이다. 감사의 논지(답지가 약한 고리),
  그 공격 방법(순환), 대안(연속 점수)이 모두 2024~2026 동료심사 문헌에 있다.
  유전자별로도 남은 칸이 없다 — G6PD(Geck 2023·2026), CYP2C9·CYP2C19·NUDT15(G3 2026,
  Hajto 2026), TPMT·NUDT15(CPIC 2026), DPYD(측정 부재), CYP2D6(Perevozchikov 2026).
- **무엇이 있으면 가능한가**: 셋 중 하나다.
  ① **CPIC가 예고한 반자동 분류기**가 실제로 나오면, 그 학습셋이 VEP 투표를 인용한 배정을
     포함하는지가 검증 가능한 질문이 된다(6차의 고리가 그때 하중을 얻는다). **계획 단계다.**
  ② Hajto가 쓰지 않은 답지 — **CPIC 기능 등급 자체**와 PharmVar 기능 배정의 불일치.
     먼저 두 값이 실제로 다른지부터 세야 한다. [모름]
  ③ 약물유전자가 아닌 주제.

**이 저장소가 남기는 것**(선점과 무관한 실행 출력이고, 배경 자료로 쓸 수 있다):

| 사실 | 수치 | 파일 |
|---|---|---|
| CPIC G6PD 등급의 출처 집중 | 187/187이 PMID 22293322 인용, limited 172/187 (92%) | `../2026-12-11_ground-truth-sources/g6pd_who_class_out.txt` |
| CPIC↔APF2 라벨 의존 고리 | 참조 30 = APF2, 라벨 145/530, TPMT·NUDT15 겹침 8/145 | `../2026-12-11_ground-truth-sources/apf2_set1_genes_out.txt` |
| 다중화 측정이 CPIC G6PD class의 **인접 등급**을 가르지 못함 | 4집단 KW 활성 p=0.0051·ε²=0.110(가른다) / 쌍별 Holm 18개 보정 후 유의 **0개**, I vs II rb=0.000, 발현 4집단 p=0.528 | `../2026-12-11_g6pd-cpic-overlap/class_separation_out.txt` |
| CYP2C9 관문의 근거 유형 | in vitro 전용 13/26, 사람 n>1은 7개 | `../2026-12-11_mave-vep-benchmark/findings_manual.md` |

**뒤집히는 조건**: ① Hajto의 PharmVar 기능 배정이 CPIC 등급과 **체계적으로 다르다**는 것이
확인되면 ②가 열린다. ② CPIC의 반자동 분류기가 출판되면 6차의 고리가 검증 가능해진다.

## 검토 상태

6·7차는 reviewer 검토 중(커밋 `5e40435` 기준). 8차는 측정이 없고 조회뿐이어서
검토 대상은 2절의 인용 정확성 하나다.
