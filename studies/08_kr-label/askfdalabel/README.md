# AskFDALabel DILI 분류 재현 — 6단계를 실제로 돌린 기록

Wu et al. 2025, *Drug Safety* 48:655–665 (doi:10.1007/s40264-025-01520-1)의 DILI 분류 절차를
약 네 개(abacavir, amiodarone, alendronate, atropine)로 직접 실행했다. 2027-01-01.
**모델이 하는 일은 5단계뿐이고, 분류를 정하는 것은 코드다.**

## 단계별 실제 입출력

| 단계 | 누가 | 코드 | 실제 결과 |
|---|---|---|---|
| 1 수집 | 스크립트 | `code/step1_collect.py` | DailyMed v2 API. 네 약 = SPL 233건, XML 원본 `data/xml/` |
| 2 정리 | 스크립트 | `code/step2_organize.py` | LOINC 코드로 섹션 분할 → `data/sections.tsv` 1,188행(3.2 MB) |
| 3 검색 | 스크립트 | `code/step3_retrieve.py` | 약마다 라벨 1건 선택 → `data/retrieved.json` |
| 4 증강 | 스크립트 | `code/step4_augment.py` | 논문 원문 프롬프트 + 섹션 본문 → `data/prompts.json` 10건 |
| 5 생성 | **모델** | 없음 | 키워드와 중증도 점수만 → `data/answers.json` |
| 6 점검 | 스크립트 | `code/step6_check.py` | 인용 검증 + 등급 산출 + 정답 대조 → `data/report.json` |

### 2단계 — 섹션 분할의 근거
SPL은 XML이고 섹션마다 LOINC 코드가 붙는다. 제목 문자열이 아니라 이 코드로 자른다.
`34066-1` Boxed Warning · `43685-7` Warnings and Precautions · `34084-4` Adverse Reactions.
Highlights(앞쪽 요약)는 본문과 중복되므로 `<excerpt>` 요소를 제거하고 뽑았다. 제거하지 않으면 같은 문장이 두 번 세어진다.

### 3단계 — 논문의 선택 규칙과 그 결과
규칙(§2.3): 사람용 처방약 · 단일성분 우선 · 가장 최근 개정판.

| 약 | 전체 SPL | 처방약 | 단일성분 | 고른 라벨 | 개정일 |
|---|---|---|---|---|---|
| abacavir | 28 | 28 | 17 | MAJOR PHARMACEUTICALS, 정제 | 2026-12-04 |
| amiodarone | 59 | 59 | 59 | REMEDYREPACK, 정제 | 2026-11-18 |
| alendronate | 47 | 47 | 45 | BOSTAL, 정제 | 2026-12-14 |
| atropine | 99 | 97 | 62 | ALCON, **점안액** | 2026-11-16 |

단일성분 필터를 int 변환 없이 쓰면(TSV는 전부 문자열) 필터가 통째로 무효가 되고,
atropine이 diphenoxylate 복합제로 뽑혔다. 실제로 겪은 버그다 — 필터가 조용히 죽어도 파이프라인은 멀쩡히 돈다.

### 5단계 — 모델의 출력(검증 통과)
abacavir Warnings and Precautions 섹션:
> (Found) Lactic acidosis and severe hepatomegaly with steatosis, including fatal cases; pronounced hepatotoxicity; hepatomegaly and steatosis; [Severity]: [Score: 8]Fatal liver failure

인용 11건 전부 라벨 원문에 실재함을 6단계가 확인했다(미검증 0건).

### 6단계 — 등급 규칙은 논문 본문에 없다
Online resource 3의 226행에서 역산했고 **예외가 한 건도 없다**:

| 키워드가 나온 가장 높은 섹션 | Tier | 등급 |
|---|---|---|
| Boxed Warning | 1 | Most (점수 무관, 33/33) |
| Warnings and Precautions | 2 | 점수 ≥4 → Most (68/68), ≤3 → Less (33/33) |
| Adverse Reactions | 3 | Less (32/33) |
| 없음 | — | No (44/44) |

즉 LLM은 등급을 정하지 않는다. 키워드를 찾고 점수를 매길 뿐이고, 등급은 이 표가 정한다.

## 결과

| 약 | 내 Tier/점수 | 내 등급 | 논문 AskFDALabel | 사람 주석 |
|---|---|---|---|---|
| abacavir | 2 / 8 | Most | Most | Most |
| amiodarone | 1 / 8 | Most | Most | Most |
| alendronate | 없음 | **No** | Less | **No** |
| atropine | 없음 | **No** | Less | **No** |

사람 주석과는 4/4 일치, 논문 출력과는 2/4 일치. 어긋난 둘은 논문이 스스로 위양성으로 기록한 사례다(Online resource 2).
라벨이 달라서 생긴 차이다. 네 약 모두 논문과 다른 SPL을 뽑았다 — 논문은 2024년판, 이쪽은 2026년판.
alendronate 2024년판에는 간 효소 상승 문구가 있었으나 2026년판 BOSTAL 라벨에는 없다.

**따라서 이 파이프라인의 출력은 제조사와 개정일에 달려 있다.** 같은 코드, 같은 프롬프트, 다른 답.
논문도 clotrimazole 위음성을 "최신 라벨이 국소제였다"로 설명한다(§3.3). 이쪽 atropine도 점안액이 뽑혔고, 같은 종류의 함정이다.

## 한국 허가사항에 옮길 때 달라지는 것
- 섹션 코드가 없다. 식약처 허가사항은 LOINC 대신 고정 항목명(「경고」, 「사용상의 주의사항」)으로 나뉘므로 2단계를 다시 짜야 한다.
- Tier 1에 해당하는 「경고」 항목이 있으나 미국 Boxed Warning과 범위가 같은지는 **[모름]** — 대조 확인이 필요하다.
- 점수 기준표는 영어 용어로 쓰여 있다. 한국어 라벨에 적용하려면 용어 대응표를 먼저 만들어야 한다.

## 다시 돌리기
```
python3 -I code/step1_collect.py data <약 이름들>   # 느림. 약 하나에 SPL 수십~수백 건
python3 -I code/step2_organize.py data
python3 -I code/step3_retrieve.py data
python3 -I code/step4_augment.py data
# 5단계: data/prompts.json 을 모델에 넣고 data/answers.json 작성
python3 -I code/step6_check.py data
```
`code/prompt_dili.txt`는 논문 Online resource 1의 DILI 프롬프트 원문이다(줄바꿈만 정리).
`data/truth.json`은 Online resource 3의 226행 정답표다.
