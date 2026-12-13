# 폐기 조건 1·2 확인 (2026-12-13)

보고서 "연구 가능성 판정"에 적어 둔 폐기 조건 둘을 직접 확인했다. **둘 다 발동하지 않는다.**

## 재현

```bash
cd /home/neojun6007/research/.worktrees/cpic-answer-key-drift
P=/home/neojun6007/research/.venv/bin/python; W=studies/01_answer-key-drift/work
R=$W/results/2026-12-13_discard-conditions
# 조건 2 — 가이드라인 개정인가 오류 수정인가
$P -I $W/scripts/guideline_provenance.py --out $R > $R/guideline_provenance_out.txt
# 조건 1 — 등급이 바뀐 각 릴리스가 환자 몇 %에 닿는가
$P -I -W ignore $W/scripts/release_patient_weight.py \
    --out-txt $W/results/2026-12-13_change-dates-all/rec_change_dates_all_out.txt \
    --rec-cache $W/data/rec_xlsx_cache --dip-cache $W/data/dip_xlsx_cache \
    --out $R > $R/release_patient_weight_out.txt
```

## 조건 2 — "2023-04-12가 오류 수정이었다면 가치가 떨어진다" → **아니다**

| 확인 | 결과 |
|---|---|
| 권고 xlsx의 Change log | 쓸 수 없다. citalopram은 비어 있고, 2023-04-12 스냅샷 권고 파일 71개 중 47개가 비어 있으며 내용이 있는 24개에도 2023 기록이 없다 |
| 대응 논문 유형 | PMID 37032427, *Clin Pharmacol Ther* 2023, doi 10.1002/cpt.2903 — PubMed 출판유형에 **Practice Guideline** |
| 2015년판과의 관계 | 2015 가이드라인(PMID 25974703)은 CYP2D6·CYP2C19 × SSRI였고, 2023년판은 **CYP2B6·SLC6A4·HTR2A와 SNRI를 추가**한 개정판이다 |
| 정정·철회 | **0건.** PubMed 3개 질의(`37032427[pmid] AND erratum[pt]` 등) 전부 0 |
| 결정적 확인 | 2023-04-12 표에 새로 들어간 문구가 **가이드라인 본문에 그대로 있다** — PMC10564324 본문 79,036자에서 `"consider a clinically appropriate alternative antidepressant not predominantly metabolized by CYP2C19"`, `"slower titration"`, `"lower maintenance dose"` 모두 확인 |

→ 2023-04-12의 표 변경은 **가이드라인 개정의 반영**이다. 오류 수정이 아니다. 조건 2 미발동.

## 조건 1 — "환자 10% 이상에 닿는 릴리스가 여럿이면 결론이 바뀐다" → **아직 하나다**

약물 76/109까지 훑은 중간 출력문을 입력으로, 등급이 바뀐 (릴리스 × 약물) 전부에
환자 비율을 붙였다.

| | 건수 | 릴리스 |
|---|---|---|
| 환자 10% 이상 (원시) | 7 | 2021-06-14, 2023-04-12 |
| 깃발 제외 후 | **3** | **2023-04-12** (citalopram 96.50% · escitalopram 96.50% · paroxetine 47.09%, 최대 집단 기준) |

**2021-06-14을 뺀 이유 — 이 확인에서 새로 찾은 결함이다.**
그 릴리스에서 phenytoin·fosphenytoin의 `pht use >3mos` 시트는 키가 그대로인데 **내용이 통째로
교체됐다**: ('normal metabolizer','2.0')의 권고가 HLA-B\*15:02 재사용 권고
(`"if the patient has previously used phenytoin continuously for longer than three months…"`)에서
CYP2C9 용량 권고(`"no adjustments needed from typical dosing strategies…"`)로 바뀌었다.
같은 이름의 시트가 **다른 적응증을 담게 된 것**이므로, 그 '등급 변경'은 권고의 변경이 아니다.
→ 공통 키의 권고문이 **100% 교체**된 릴리스를 `구조 개편 의심`으로 깃발 처리한다.
76약물 범위에서 깃발 8건(구조 개편 6, 환산 불가 2).

**환산 불가 2건:** azathioprine·mercaptopurine 2026-02-05. 바뀐 키가 전부 NUDT15 `indeterminate`
조합이고, 현재 이배체형표에는 그 칸이 없어 빈도를 붙일 수 없다. 0%가 아니라 **재지 못한 것**이다.

## 함께 고친 것 — 첫 실행의 116.92%

키 단위로 빈도를 더했더니 paroxetine이 **116.92%**가 나왔다. 권고표가 (표현형) 키와
(표현형×활성점수) 키를 섞어 쓰기 때문에 같은 환자가 두 키에 들어간다. 그래서
(표현형, 활성점수) **칸**으로 뭉쳐 — 칸은 서로 배타적이다 — 칸 빈도를 더하는 방식으로 바꿨다.
고친 뒤 paroxetine 47.09%, 모든 값이 100% 이하.

## 남은 가정

최신판 표현형 분포를 쓴다(그 릴리스 시점 분포가 아니다). HWE·유전자 간 독립. Σp<1인 유전자에서 하한.
전 약물 훑기(109개)가 끝나면 같은 명령으로 다시 돌려 표를 갱신한다.
