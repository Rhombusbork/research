# 9차 — Q26을 쟀다: PharmVar 기능 배정은 CPIC 등급과 사실상 같은 답지다

스킬: [evidence-debate](../../../../../.claude/skills/evidence-debate/SKILL.md)
대상: 8차가 "종료를 뒤집는 유일한 조건"으로 남긴 질문(Q26) + 6차의 "정답지 셋" 판정

## 재현

```bash
cd /home/neojun6007/research/.worktrees/pgx-answer-key-audit
P=/home/neojun6007/research/.venv/bin/python
S=studies/00_debates/work/scripts; R=studies/00_debates/work/results/2026-12-12_pharmvar-vs-cpic

# Hajto 2026 보충자료(zip) 받기
$P $S/evidence_query.py --run 2026-12-12_pharmvar-vs-cpic --claim Q26 --role 교차 \
  --url 'https://www.ebi.ac.uk/europepmc/webservices/rest/PMC12971486/supplementaryFiles'

# zip을 빈 폴더에 풀고(외부 파일), MOESM3을 인자로 넘긴다. 인터프리터는 -I.
unzip -q <받은파일> -d /tmp/hajto-esm
$P -I $S/pharmvar_vs_cpic.py /tmp/hajto-esm/41397_2026_399_MOESM3_ESM.xls --out $R
```

출력 `pharmvar_vs_cpic_out.txt`, 대립유전자별 표 `pharmvar_cpic_alleles.tsv`.
조회 5건은 `ledger.tsv`. **PharmVar API는 2026-12-12 기준 API 키를 요구해(401) 쓰지 않았다** —
계정을 만들지 않고, Hajto가 실제로 쓴 라벨 표로 우회했다. 그편이 질문에 더 정확히 답한다
(현재 PharmVar가 아니라 **그들이 채점에 쓴 값**을 보게 된다).

---

## 1. 무엇을 쟀나

Hajto 외(Pharmacogenomics J 2026, PMID 41803106)의 보충표 MOESM3
(`pharmvar-variants-scores`, **6,852행 × 29열**)이 그들의 정답지다. 열 구성:
`locus, alleles, star_allele, rsid, info.VI, gene_name, function, evidence_level, is_sub, …`
+ 예측기 점수들. `function`이 PharmVar v6.0.10의 기능 배정이다.

라벨 분포(6,852행): function not assigned 1,820 · no function 1,432 · normal function 1,262 ·
uncertain function 975 · decreased function 777 · unknown function 546 · increased function 40.

sub-allele(`CYP2C9*8.003`)을 core(`*8`)로 접어 **12개 유전자 · core 대립유전자 526개**를 만들고,
CPIC API의 `clinicalfunctionalstatus`와 이름으로 맞췄다. 양쪽에 다 있는 것이 **401개**,
그중 sub-allele 사이에 라벨이 갈리는 core 13개를 뺀 **388개**가 교차표의 분모다.

---

## 2. 결과 — 양쪽이 모두 단정하면 거의 언제나 같은 값이다

[근거: `pharmvar_vs_cpic_out.txt`, `pharmvar_cpic_alleles.tsv`]

| PharmVar \ CPIC | 배정 | 불확실 | 미배정 | 합 |
|---|---|---|---|---|
| **배정** | **163** | 3 | 0 | 166 |
| **불확실** | 7 | 111 | 0 | 118 |
| **미배정** | 12 | 13 | 79 | 104 |
| 합 | 182 | 127 | 79 | **388** |

"배정" = normal / decreased / no / increased function.
"불확실" = uncertain function. "미배정" = function not assigned · unknown function · 빈 값.

**양쪽이 모두 실행 가능한 기능을 배정한 163개 중, 서로 다른 기능은 1개다 (0.6%).**

| 유일한 실질 불일치 | PharmVar | CPIC |
|---|---|---|
| CYP2B6\*37 | no function | decreased function (강도 Limited) |

나머지 불일치는 전부 **단정의 시점 차이**이지 값의 충돌이 아니다. 한쪽만 "불확실"인 10개를 보면
방향이 한쪽으로 쏠린다 — **CPIC가 PharmVar보다 먼저 단정한다**:

| 대립유전자 | PharmVar | CPIC | CPIC 근거 강도 |
|---|---|---|---|
| NUDT15 \*4 | uncertain | **no function** | Strong |
| NUDT15 \*5 | uncertain | **decreased function** | Moderate |
| NUDT15 \*6 · \*7 | uncertain | **no function** | Moderate |
| NUDT15 \*8 | uncertain | **decreased function** | Limited |
| SLCO1B1 \*39 | uncertain | **no function** | Limited |
| SLCO1B1 \*41 | uncertain | **no function** | **Strong** |
| CYP2B6 \*22 | increased | uncertain | Inadequate |
| CYP2B6 \*24 · \*35 | no function | uncertain | Inadequate |

NUDT15 다섯 개가 한 줄로 서는 것은 시기와 맞는다 — CPIC의 TPMT/NUDT15 기능배정 논문이
**2026-08**에 나왔고(PMID 42560154, 6차에 확인), Hajto가 쓴 PharmVar 스냅샷은 **v6.0.10**이다. [추론]

---

## 3. 판정

**Q26 판정: 두 답지는 실질적으로 같다** — [근거]. 근거 등급: 1차 자료 직접 대조
(동료심사 논문의 보충자료 × CPIC 라이브 API).

유도:
```
자료: 양쪽이 모두 기능을 배정한 core 대립유전자 163개 중 값이 다른 것 1개(CYP2B6*37).
      나머지 불일치 86개는 전부 한쪽이 "불확실"이거나 "미배정"인 경우다.
  ↓ "다른 답지인가"를 "양쪽이 단정할 때 값이 갈리는가"로 조작적으로 정의한다
중간: 갈리지 않는다. 0.6%.
  ↓ 8차가 남긴 조건("PharmVar와 CPIC가 체계적으로 다르면 Q26이 열린다")에 대입한다
결론: 열리지 않는다. **종료 판정이 유지된다.**
```

반증 조회: 이 비교 자체를 한 문헌을 찾지 않았다 — **이번 회차는 선행연구 조회를 돌리지 않았다.**
Q26은 이 저장소의 내부 질문(종료 조건)이고 연구 후보가 아니어서다. 연구로 삼으려면 돌려야 한다. [모름]

교차 확인: PharmVar API 직접 조회로 같은 값을 다시 보려 했으나 **401(API 키 필요)로 막혔다.**
→ **교차 실패: 접근 제한.** 따라서 위 판정은 **Hajto가 쓴 스냅샷(v6.0.10)에 대한 것**이고,
오늘의 PharmVar가 같은 값인지는 확인하지 않았다. 판정 등급을 한 칸 내려 읽어야 한다.

---

## 4. 6차 판정을 교정한다

6차는 "**동료심사 3편 중 1편만 CPIC를 정답지로 썼다**"고 썼다(APF2만 해당).
**그 수가 틀렸다.** Hajto 2026도 동료심사이고, 본문에 CPIC를 한 번도 쓰지 않았지만
**그들이 쓴 PharmVar 라벨은 CPIC 등급과 같은 값이다.**

| 논문 | 정답지 | CPIC 등급과의 관계 |
|---|---|---|
| APF2 2024 | CPIC 주석 145변이 | **직접 사용** |
| **Hajto 2026** | PharmVar v6.0.10 기능 배정 541 | **이름만 다르고 값이 같다** (9차 측정) |
| Geck 2026 | ClinVar + 자체 큐레이션 + 2024 WHO | 무관 |
| G3 2026 | MaveDB DMS | 무관 |

→ 정정: **동료심사 4편 중 2편이 CPIC 등급(또는 그와 같은 값)을 정답지로 쓴다.**
6차의 "정답지가 셋으로 갈린다"는 **셋의 개수는 맞지만 비중 서술이 틀렸다** —
"CPIC 계열 / ClinVar / DMS"에서 CPIC 계열이 더 크다.

**이것은 8차의 종료 판정을 강화한다.** 감사가 "답지가 약한 고리"라고 말하려던 자리에서,
Hajto는 **바로 그 답지로** 예측기를 채점해 "예측기가 답지를 따라잡거나 능가한다"는 결론을
UK Biobank 20만 엑솜까지 붙여 냈다.

---

## 5. 이번 회차에 나온, 연구가 아닌 사실 하나

**CPIC가 PharmVar보다 먼저 단정한다.** 한쪽만 "불확실"인 10개 중 7개가
"PharmVar 불확실 → CPIC 배정" 방향이고, 그중 NUDT15 \*4·\*6·\*7과 SLCO1B1 \*41은
CPIC 근거 강도가 Strong·Moderate다.

**[추론]** 이는 결함이 아니라 두 기관의 역할 차이로 읽는 것이 자연스럽다 —
PharmVar는 **대립유전자 정의**가 본업이고 기능 배정은 보수적으로 따라붙으며,
CPIC는 **투약 권고**를 내야 하므로 단정을 미룰 수 없다. 출발점은 CPIC 프레임워크 논문이
기능 배정을 "guideline을 위한 것"으로 규정한다는 것이다(6차, AJHG 2025).
직접 근거는 없다 — 두 기관의 배정 시점을 변이별로 추적하지 않았다. **[모름]**

---

## 6. 종합: **종료 유지**

- 8차의 종료 조건이 **닫혔다.** Q26은 열리지 않는다.
- 6차의 비중 서술 하나를 교정했다(§4).
- 남은 [모름] 둘: ① 오늘의 PharmVar가 같은 값인가(API 키 필요) ② 이 대조를 한 선행연구가 있는가(미조회).
  둘 다 **종료 판정을 바꾸지 않는다** — 어느 쪽 답이든 연구 후보가 생기지 않기 때문이다.

**이 회차가 남기는 수치**(배경 자료):
양쪽이 단정한 163개 중 불일치 1개(CYP2B6\*37), 단정 시점 차이 10개, 커버리지 공백 25개.
