# 7차 — 후보 F의 관문을 쟀다: 통과했고, 그 다음에 선점으로 죽었다

스킬: [evidence-debate](../../../../../.claude/skills/evidence-debate/SKILL.md)
대상: 6차가 세운 후보 F(정답지 셋의 불일치 — G6PD) + Claude의 6차 판정

## 재현

```bash
cd /home/neojun6007/research/.worktrees/pgx-answer-key-audit
P=/home/neojun6007/research/.venv/bin/python
S=studies/00_debates/work/scripts; R=studies/00_debates/work/results/2026-12-11_g6pd-cpic-overlap

$P $S/g6pd_dms_overlap.py --out $R                       # → overlap_out.txt, g6pd_cpic_dms_merged.tsv
$P $S/g6pd_class_separation.py $R/g6pd_cpic_dms_merged.tsv   # → class_separation_out.txt
$P $S/g6pd_class_figure.py $R/g6pd_cpic_dms_merged.tsv ../figs/g6pd_cpic_class_vs_mave.png
```

조회 5건은 `ledger.tsv`, 원본은 `raw/`. 그림은 `../../figs/g6pd_cpic_class_vs_mave.png`.

---

## 1. 관문: 통과 (117 ≥ 20)

사전 기준(6차에 적어 둔 것): Geck 2026의 점수와 CPIC G6PD 관문의 겹침이 **20개 미만이면 F 폐기**.

MaveDB의 Geck score set 3종을 받아 CPIC 관문 변이와 단백질 변화로 1:1 대조했다
[근거: `overlap_out.txt`]. 관문 = 등급 확정 ∧ 정의 변이 1개 ∧ 미스센스(종결 제외), **133개**.

| score set | 점수표 행 | 미스센스 1:1 키 | 관문 겹침 |
|---|---|---|---|
| `urn:mavedb:00001266-a-1` 활성(yeast growth) | 10,675 | 8,217 | **117 / 133** |
| `urn:mavedb:00001266-b-1` 발현(VAMP-seq) | 10,674 | 9,676 | **132 / 133** |
| `urn:mavedb:00001266-0-1` 결합(combined) | 9,504 | 8,570 | 118 / 133 |
| | | **활성 ∧ 발현** | **117 / 133** |

**5차 후보 C가 CYP2C9에서 막혔던 두 가지가 여기서는 풀린다**: 겹침이 18개가 아니라 117개이고,
정상 기능 쪽 표본이 0개가 아니라 **3개**다(`A` p.N126D, `Insuli` p.R330H, `Sao Borja` p.D113N).
등급별 양 축 겹침: I **57** · II **34** · III **23** · IV **3**.

---

## 2. 측정 결과 — 측정은 CPIC의 등급 구조를 복원하지 못한다

CPIC 등급을 집단으로 놓고 점수 분포를 비교했다. 정규성을 가정하지 않았다
(Kruskal-Wallis → 쌍별 Mann-Whitney U, Holm 보정 6개 비교, 효과크기 rank-biserial)
[근거: `class_separation_out.txt`].

### 활성 축 (yeast growth)

| CPIC 등급 | n | 중위 | IQR |
|---|---|---|---|
| I/Deficient with CNSHA | 57 | 0.281 | [0.059, 0.775] |
| II/Deficient | 34 | 0.507 | [−0.010, 0.831] |
| III/Deficient | 23 | 0.688 | [0.461, 0.892] |
| IV/Normal | 3 | 0.997 | [0.932, 1.009] |

중위값은 **등급 순서대로 단조 증가**한다. 그런데 집단 간 차이는 거의 남지 않는다.

- Kruskal-Wallis(결핍 3집단, n=114): H=6.885, **p=0.032**, ε²=**0.044** (작다)
- Holm 보정 후 유의한 쌍은 **I vs IV 하나뿐**(p=0.043, rb=−0.848) — **그 쌍의 n은 3이다**
- **I vs II: p=1.0, rb=0.000** — 순위 분리가 **정확히 0**이다
- II vs III: 보정 전 p=0.037 → **보정 후 p=0.095** (rb=−0.330)
- I vs III: 보정 전 p=0.010 → **보정 후 p=0.050**

### 발현 축 (VAMP-seq)

중위값이 전부 0.82~0.84에 몰린다(I 0.826 · II 0.815 · III 0.836 · IV 1.002).
Kruskal-Wallis(n=128): H=0.618, **p=0.734**, ε²=−0.011. 쌍별로 보정 후 유의한 것은 **없다**.
→ **발현 축은 CPIC 등급에 대해 정보가 없다.**

### 읽을 수 있는 것과 읽을 수 없는 것

**[근거]** 활성 점수는 CPIC 등급을 순서대로 늘어놓지만, 인접한 어느 등급도 보정 후 가르지 못한다.
가장 심한 class I과 그 다음 class II의 순위 분리는 0이다. 발현 점수는 등급과 무관하다.

**[추론]** 이것이 답지의 결함인지 측정의 한계인지는 이 검정이 가르지 못한다.
class I은 CNSHA(만성 비구형적혈구 용혈빈혈)로 정의되고, CNSHA는 적혈구 수명 동안
단백질 재합성 없이 효소가 버티는지에 달려 있다. 효모 성장 보완 측정은 그 조건을 재지 않는다.
출발점이 되는 근거는 WHO 2024가 class I을 "특이한 임상 양상"으로 정의해 유지했다는 것이다(PMID 39070600).

**[모름]** II vs III가 갈리지 않은 것을 "차이가 없다"로 쓸 수 없다. n=34 vs 23이고
보정 후 p=0.095다. 검정력 계산은 하지 않았다.

---

## 3. 그리고 F는 선점으로 죽었다

**판정: 반대됨** — [근거]. 근거 등급: **동료심사 논문(AJHG 2023), 같은 연구그룹**.

유도:
```
자료: Geck RC 외, "Functional interpretation, cataloging, and analysis of 1,341
      glucose-6-phosphate dehydrogenase variants", Am J Hum Genet 2023,
      PMID 36681081 / PMC9943724. 본문·그림 설명 원문:
      "(C–F) Average G6PD variant activity by **1985 (C)** and 2022 (D) WHO classification,
       ClinVar interpretation (E), and by our application of ACMG guidelines (F).
       … p value by one-way ANOVA with Tukey's HSD"
      "Using the **1985 WHO classification** scheme, we found that G6PD variant activity
       increases as class levels increase (Figure 2C), but our data corroborate known issues
       with the 1985 WHO classification method. **Several class I variants associated with
       CNSHA have over 10% activity**, and for some reported as class I we were unable to find
       clinical reports to support the diagnosis of CNSHA."
      대상: 기능·임상 데이터가 있는 변이 414개. 변이 수집 출처에 **CPIC(2021-02-25 기준)** 포함.
  ↓ CPIC의 `clinicalfunctionalstatus`가 담고 있는 class 번호가 바로 그 1985 WHO class다
    (6차에 확인: `II/Deficient`, `III/Deficient` — `g6pd_who_class_out.txt`)
중간: 내가 2절에서 한 비교(활성 × CPIC 등급)는 **그들의 Figure 2C와 같은 비교**다.
      결론도 같다 — 단조 증가하지만 class 구조가 버티지 않고, class I이 특히 문제다.
  ↓ 무엇이 다른가를 센다
결론: 다른 것은 **데이터 출처뿐**이다. 그들은 문헌의 적혈구 활성 측정을,
      나는 2026년 다중화 측정 점수를 썼다. 주장은 같다. → **F 폐기.**
```

반증 조회(2026-12-11, Europe PMC·OpenAlex):
`(G6PD AND ("multiplexed" OR "deep mutational" OR VAMP-seq) AND (CPIC OR "allele function" OR "clinical function"))`
39건 중 상위 20 읽음 — 이 비교를 한 문헌으로 **G6PDcat 2023이 걸렸다**.
OpenAlex `G6PD AND functional assay AND classification` 2건(둘 다 Geck 2026).

교차 확인: 2차에 G6PD를 죽인 것도 같은 그룹의 Genome Biology 2026이었다.
**같은 그룹이 같은 질문의 네 변형을 이미 채웠다** — 2023(문헌 활성 × 분류체계),
2026(다중화 측정 × 표현형·2024 WHO class·ClinVar). **일치.**

### 내 측정에 남는 것

그들이 안 한 조합이 하나 있다: **다중화 측정의 발현 축 × 1985 class**.
2023은 활성만 썼고(적혈구 추출물), 2026은 새 WHO class·ClinVar·표현형과 대조했다.
2절의 "발현 축은 등급과 무관"(KW p=0.734)은 그 빈칸에 들어간다.
**[추론]** 그러나 이것만으로 연구가 서지 않는다 — 결론이 "한 축이 무정보"라는 음성 결과이고,
G6PD 결핍이 주로 안정성 문제라는 기존 서술과 어긋나지도 않는다.

---

## 4. Claude의 6차 판정 비판

**① F를 "살아 있는 유일한 후보"로 세울 때 선점 검색을 덜 했다.**
6차는 Geck **2026** 본문만 전수 검색해 "CPIC 대조 없음"을 확인하고 F를 세웠다.
같은 그룹의 **2023년 AJHG 논문**은 찾지 않았다. 그 논문이 바로 분류체계 × 활성 대조다.
**한 논문의 본문을 다 읽은 것을 그 그룹의 선행연구를 다 본 것으로 착각했다.**
2차에서 "데이터 생산자들이 직접 수행해 출판했다"고 적어 두고도 같은 실수를 반복했다 —
이번에는 **생산자의 더 오래된 논문**을 놓쳤다.

**② "투약이 쓰는 답지와 측정이 맞는지는 아무도 보지 않았다"는 과장이었다.**
정확히는 "다중화 측정과 1985 class의 대조는 발현 축만 비어 있었다"다.
6차 판정문 F 절의 그 문장은 [근거]를 붙일 수 없는 자리였다.

**③ 관문 기준을 "20개"로 잡은 것이 느슨했다.**
117개가 겹친다고 연구가 서는 것이 아니다. 관문은 **데이터 가용성**만 재고
**선점**은 재지 않았다. 6차가 F에 붙인 폐기 조건 ②("Geck 보충자료에 CPIC 대조가 있으면 폐기")는
대상을 2026 논문의 보충자료로 좁혀 놓았고, 그래서 2023 논문을 걸러내지 못했다.

**버티는 것**: 2절의 측정값 자체는 선점과 무관하게 이 저장소의 실행 출력이고,
CYP2C9에서 불가능했던 비교(겹침 117, 정상 3)가 G6PD에서 가능하다는 사실도 그대로다.

---

## 5. 종합: **판별 불가 → 이 연구선은 닫는다**

G6PD에서 시도한 네 가지 틀이 모두 같은 그룹의 출판물에 이미 있다.

| 틀 | 누가 했나 |
|---|---|
| 두 축 측정 × 임상 등급으로 분류 | Geck 2026, Genome Biol (2차에 확인) |
| 문헌 활성 × 분류체계(1985·2022 WHO·ClinVar·ACMG) | **Geck 2023, AJHG (7차에 확인)** |
| 다중화 측정 × 2024 WHO class·표현형·ClinVar | Geck 2026 |
| 다중화 측정 × 1985 class(=CPIC) 활성 축 | 2023과 같은 주장 |

**원칙 1에 따라 판별 불가로 쓴다.**
- **왜 불가인가**: 자료가 없어서가 아니라 **같은 질문이 이미 답해져 있어서**다(선점).
  남은 빈칸(발현 축 × 1985 class)은 음성 결과 하나뿐이어서 연구 단위가 되지 않는다.
- **무엇이 있으면 가능한가**: G6PD가 아닌 유전자. 구체적으로 **DPYD**다 —
  APF2가 CPIC에서 가져온 라벨 145개의 **52%(76개)**가 DPYD인데
  [근거: `../2026-12-11_ground-truth-sources/apf2_set1_genes_out.txt`],
  이 저장소는 1~7차 동안 DPYD를 한 번도 보지 않았다. DPYD는 활성 점수 체계가 있고
  (CPIC 활성값), 치명적 독성(5-FU)에 직결된다. 선행연구 조사부터 해야 한다 — [모름].

**가장 위험한 가정**(다음 회차로 넘긴다): DPYD에도 같은 선점이 있다.
**검증 실험**: DPYD에 대해 ① MaveDB score set 유무 ② 기능측정 × CPIC 등급 대조 논문 유무를
Europe PMC·PubMed·OpenAlex 세 축으로 조회한다. 2차·7차의 실패를 피하려면
**검색을 논문 단위가 아니라 그룹·저자 단위로** 돌린다(Lauschke, Offer/Diasio, Schwab 등).

## 검토 상태

6차 판정문의 reviewer 검토가 **중단됐다**(세션 종료). 7차와 함께 다시 띄운다.
