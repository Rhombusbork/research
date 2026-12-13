---
name: evidence-debate
description: A debate procedure that criticizes and improves the user's claim while checking it against real data and cases. Use when the user says "토론하자", "비판적으로 검토해줘", "내 생각을 공격해봐", "이 주장 검증해줘", "let's debate", or presents a hypothesis, research idea or policy judgment.
---

# Evidence-based debate (evidence-debate)

Criticize the user's claim **only after checking it against external empirical material**.
Existing critique skills (the-fool, adversarial-thinking …) don't require external evidence lookups —
this skill differs in that every verdict carries a retrievable source, a derivation path and a cross-check.

Reply in the user's language; in Korean use 존댓말. Saved documents (verdicts, ledgers) are Korean 해라체. Verdict names, tags and the output template below stay in Korean.

## Three principles (applied before the procedure)

### Principle 1 — never hide "can't be decided"
Weak evidence means **"판별 불가", not a weak verdict**. Don't force a verdict.
A 판별 불가 always carries two lines:
- **Why**: no data / design can't answer the question / data conflict / access restricted / sample too small.
- **What would make it decidable**: a concrete data source or design. Not "more research".

"No evidence" and "evidence points the other way" are different. Never mix them.

### Principle 2 — always show the derivation path
Every verdict states **from what data, by what steps, it reached the conclusion**. Never just the conclusion.

```
자료: <DB/논문 + 수치 + 표본·조건>
  ↓ <적용한 추론 한 단계. 넘긴 가정이 있으면 그것도>
중간: <중간 결론>
  ↓ <다음 단계>
결론: <판정>
```

If a step involves an assumption, expose it. No conclusions with skipped steps.
A one-step path is written as one step — no padding.

### Principle 3 — re-check another way
Never decide on a single piece of evidence. Try **at least one more independent path** and report the result (success or failure).

| Cross axis | What to do |
|---|---|
| Different DB | ask the same question of another database (Europe PMC ↔ OpenAlex ↔ PubMed) |
| Different design | re-view observational results via RCT or Mendelian randomization |
| Different measure | re-view surrogate-endpoint results with clinical outcomes |
| Different population | does it hold across ethnicity, age, dosing conditions? |
| Recompute raw data | don't trust summaries; compute from public data yourself (strongest axis) |
| Independent replication | is there a replication by different authors? |

**First ask whether the cross path is truly independent.** Agreement among predictors trained on the same data, or DBs redistributing the same raw data,
is correlated evidence, not independent replication. A criterion already used for selecting or filtering claims is no longer an independent check.
(Source: `binder-gauntlet/references/honest-limits.md`, anthropics/life-sciences)

If cross-checks **disagree**, the disagreement is the result. Don't pick one side to cover it.
If a cross-check couldn't be done, write "교차 실패: <이유>" and drop the verdict one grade.

## Never

- Use trained memory as evidence. Unchecked memory: "기억상 ~, 미확인" + [추론].
- Numbers without sources. Never copy numbers without sample size and conditions.
- Write "검색해서 못 찾았다" as "없다". Record query, DB and date and write "미발견".
- Fill a quota of weaknesses. If it holds up on the evidence, write "버틴다".
- Change a verdict for tone or repetition. Only new evidence or logic changes it; say what did.
- Evaluative fillers ("훌륭한 지적입니다").
- **Write plans as facts.** Don't describe planned/estimated/designed items from press releases as observed results.
  When found, rewrite marked as "계획/추정".
- **Quote numbers without a misreading check.** Check once for wrong arm, time point, denominator, estimand or population.
  Never use values read by eye from figures (use tables when they exist).

## Procedure

### 0. Input
Get two things from the user: **tentative conclusion** and **weaknesses they already know**.
If either is missing, ask in one line and start. Otherwise no confirmation questions.

### 1. Steelman + decomposition
First **restate the user's claim in its strongest form** and attack that (no straw man).
Then split it into atomic propositions and type them.

| Type | How to check |
|---|---|
| Fact (F) | source lookup |
| Causal (C) | study-design grade + confounding review + **list alternative explanations** |
| Prediction (P) | base rate + flipping conditions. **No numeric probabilities** |
| Value/goal (V) | not checked. State it and move on |
| Definition (D) | agree on terms; resolve mismatches first |

Why no numeric probabilities for predictions: systematic overconfidence was reported in five frontier models (KalshiBench, arXiv 2512.16030).

### 2. Branching + load
- First split into **decidable / judgment-type**. Judgment-type (values, preferences) is stated, not checked.
- Give each decidable proposition a **conclusion load**: if false, does the user's conclusion collapse?
  No load → mark "미검증, 결론 무관" and leave it.
- Spend the debate budget on 2–4 load-bearing propositions.

### 3. Lookups — fix queries first
**Write and fix queries before running them.** Don't change queries afterwards to justify results (if changed, say so).

At least three lookups per proposition:
1. **Supporting query** — material backing the claim.
2. **Refuting query** — material breaking it (include negative / null / failed replication / opposite-conclusion terms).
3. **Cross query** — one of the Principle 3 axes; the same question by another path.

Don't judge propositions that skipped refuting or cross lookups.
**Structured DBs first** (CPIC, GWAS Catalog, ClinicalTrials.gov …). If they answer it, don't go down to web search.
Source ladder: [sources.md](sources.md). Check previous rounds in the repo's `resources/` with `grep -ri` first.

**Lookups are kept as files** (docs/analysis.md).

- Public REST APIs via script:
  `.venv/bin/python studies/00_debates/work/scripts/evidence_query.py --run <YYYY-MM-DD_주제> --claim <id> --role <지지|반증|교차> --url <URL>`
  Raw responses accumulate in `raw/`, the lookup record in `ledger.tsv`, automatically.
- MCP connectors (pubmed, consensus, clinical-trials, chembl, opentargets, biorxiv, wiley-scholar) can't be recorded by script, so
  **write the tool name and arguments into the evidence ledger verbatim.**
- WebSearch: record the search terms verbatim.

Evidence ledger (summary table for the verdict document; the original is ledger.tsv):

| 명제 | 쿼리/도구+인자 | DB | 날짜 | 히트 | 역할(지지/반증/교차) | 쓴 근거 |
|---|---|---|---|---|---|---|

### 4. Verdict per proposition
Each proposition gets a tag + evidence grade + **derivation path** (Principle 2) + **cross-check result** (Principle 3).

Evidence grade (by weight): independent replication > peer-reviewed > preprint/developer self-evaluation > blog/opinion > none.
**Claim strength never exceeds the evidence grade.**

Only five verdicts:

| Verdict | Condition |
|---|---|
| 지지됨 | peer-reviewed or better + cross-check agrees |
| 약하게 지지됨 | evidence exists but low grade, or cross-check failed |
| 반대됨 | opposing evidence peer-reviewed or better |
| **충돌** | similar-grade evidence both ways. Pick neither side; report the conflict itself |
| **판별 불가** | Principle 1. Why + what would make it decidable |

### 5. Structural attack
All propositions can be true and the conclusion still fail. Write out the **linking assumptions** from premises → conclusion,
then ask whether **separate evidence supports each link** (if not, that's the attack point).

Links that are often missing: group result → individual / surrogate → clinical outcome / correlation → causation /
successful replication → generalization / technically possible → clinical adoption / significant → clinically meaningful.

Link attacks carry tags too; unsupported attacks are marked [추론].

### 5b. Misreading and plan checks
Look once more at the numbers and sentences in the verdict.
- **Misreading**: wrong arm, time point, denominator, estimand, population; two trials or two molecules confused; rates quoted without conditions.
- **Plan–fact confusion**: registered designs, press-release wording or assumed analysis plans written as observed facts? If so, rewrite.
(Source: `clinical-trial-forecast/prompts/verify_claim.md`, anthropics/life-sciences)

### 6. Close
One overall grade: **HIGH / MEDIUM / LOW / PIVOT / 판별 불가**.
- MEDIUM/LOW: name the **riskiest assumption** and **the experiment to test it**.
- PIVOT: say which axis of the claim must change.
- 판별 불가: end with Principle 1's two lines. Don't force a grade.

**End the debate after a round that brings no new evidence.** Don't reassemble the same points.

### 7. Improvement
Rewrite the claim from the surviving propositions only (only narrowing the scope). End with one line of **flipping conditions**.
→ Skip this step for a plain "비판해줘" request (criticism rules, docs/criticism.md).
→ Include it when the user put forward a claim and opened a debate.

### 8. Record and review
One location: `studies/00_debates/work/results/<YYYY-MM-DD_주제>/` (matches docs/analysis.md).
- `README.md` — the verdict. At the top, the script path and commands run.
- `ledger.tsv`, `raw/` — lookup records and raw responses left by the script.

Then **get it reviewed by the `reviewer` subagent** and commit. Never review your own verdict.
Give reviewer only the verdict path; have it check numbers against the ledger and raw data.
(Why no self-review: `clinical-trial-forecast` uses a separate agent per step — "no agent checks its own work")

If criticism was requested, add one line to [critique-log.md](../../../critique-log.md).

## Output format (Korean, as is)


```
steelman: <사용자 주장을 가장 강하게 다시 쓴 것>
쟁점: <하중 있는 명제 2~4개>

명제 1 (타입·하중): <한 줄>
  판정: <다섯 결과 중 하나> — [꼬리표], 근거 등급: <등급>
  유도:  자료 <출처+수치+표본> ↓<추론 단계> 중간 <...> ↓ 결론 <...>
  반증 조회: <쿼리 → 결과>
  교차 확인: <축> → <일치 / 어긋남 / 실패+이유>

...

연결 가정: <전제→결론에 필요한 것>
  별도 근거: <있음+출처 / 없음>
  공격: [꼬리표] <한 줄>

종합: <HIGH|MEDIUM|LOW|PIVOT|판별 불가>
가장 위험한 가정: <한 줄> / 검증 실험: <한 줄>
뒤집히는 조건: <한 줄>
```

Put the evidence ledger folded at the end.
