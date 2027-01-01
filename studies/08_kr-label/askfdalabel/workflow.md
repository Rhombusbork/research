# AskFDALabel: the paper's workflow, ours, and what is left to build

Written in English at the user's request (2027-01-01); the rest of this study's documents are Korean.

Source: Wu et al. 2025, *Drug Safety* 48:655–665 (doi:10.1007/s40264-025-01520-1).
Code read for this note: [seldas/AskFDALabel-v2](https://github.com/seldas/AskFDALabel-v2), likely the authors' own
(it carries an FDA-internal Oracle host and the account `lwu`), and [seldas/askFDALabel-v5](https://github.com/seldas/askFDALabel-v5).
Neither repository carries a license, and neither is linked from the paper — authorship is [추론], not confirmed.

## Terms

*Label* = an FDA drug labeling document, stored as one SPL XML file (HL7 v3).
*Section* = a part of that label, each tagged with a LOINC code: Boxed Warning `34066-1`,
Warnings and Precautions `43685-7`, Adverse Reactions `34084-4`, Overdosage `34088-5`.
*setId* = the identifier of a drug's label, stable across revisions; *effectiveTime* = the revision date.
*Augmentation* = pasting retrieved label text into the prompt before the model answers. The model itself is not retrained.

## The paper's workflow (DILI classification)

```
User question ("What are the adverse events reported for abacavir?")
  ↓  an LLM extracts the drug name (term-of-interest recognition, §2.2)
"abacavir"
  ↓  an LLM picks the task template (§2.4)
"DILI classification" template
  ↓  a fixed SQL query against the internal Oracle database (§2.3)
     (human prescription drug, single-ingredient preferred, most recent revision)
one label (setId + SPL XML)
  ↓  keep only the sections the task needs, selected by LOINC code
section text
  ↓  prepend the DILI keyword list and the 1–8 severity scale   ← augmentation
prompt
  ↓  Llama 3.1-70B, fp16 on vLLM, four H100 GPUs (§2.5)
keywords found + severity score
  ↓  apply the published DILI criteria in code   ← the LLM is out of the loop here
class (Most / Less / No) + cited sentences + setId
```

The grading rules are not in the paper's text. They are in `qa/modes.py` of v2, and they match what we
had already reverse-engineered from the 226 rows of Online resource 3, with no exceptions:
Boxed Warning → Most; Warnings and Precautions with score ≥4 → Most, ≤3 → Less; Adverse Reactions → Less; nothing found → No.
v2 also reads two older Warnings sections (`34071-1`, `42232-9`) that our pipeline may not cover yet.

## Our workflow

```
list of drug names (file)
  ↓  code/step1_collect.py — DailyMed v2 public API
many SPL XML files, tens to hundreds per drug     → data/xml/
  ↓  code/step2_organize.py — split by LOINC code, drop Highlights (<excerpt>)
section table                                     → data/sections.tsv
  ↓  code/step3_retrieve.py — the paper's selection rule (§2.3)
one label per drug                                → data/retrieved.json
  ↓  code/step4_augment.py — the paper's own prompt, verbatim
prompts                                           → data/prompts.json
  ↓  ★ step 5: the model — still pasted in by hand. This is the slot to swap.
keywords + score                                  → data/answers.json
  ↓  code/step6_check.py — verify every quote, then grade, then compare to truth
class, unverified-quote count, agreement          → data/report.json
```

Three differences from the paper: retrieval goes through a public API instead of the Oracle database,
step 5 is manual, and step 6 adds a quote-verification pass the paper does not have.

## Why the paper's code cannot simply be run

v2 opens an Oracle connection to an FDA-internal host at import time (`qa/modes.py`, line 34), so retrieval
fails outside that network; it also expects an endpoint serving Llama 3.1-70B. v5 is a different and much
larger platform (Next.js, Flask, PostgreSQL, Celery, FDA single sign-on) in which the Oracle connection is
optional, so it may run, but it no longer reflects what the paper describes. Its `backend/admin/tasks/import_labels.py`
is still worth reading: it loads public labels into PostgreSQL, which is the job our TSV files do crudely.
Its `.env.template` sets `ELSA_MODEL_NAME=CLAUDE_46_SONNET`, suggesting the FDA's internal AI system can now
route to an external model — [추론] from one configuration line, against the paper's §4.2, which states that
externally hosted LLMs were not permitted for regulatory research at the time.

## What is left to build

### A. Close step 5 in code — the real gap
1. Write `code/call_model.py`: read `prompts.json`, write `answers.json`. One script, no hands.
2. Make the model a command-line choice — Claude API, the open model on Kaggle GPU, or any OpenAI-compatible
   endpoint. v2's `qa/call_llm.py` is a usable interface for this.
3. Validate the answer format and retry only the items that fail.
4. Record the model name and revision inside `answers.json`. Without it, past results cannot be attributed.

### B. Carry the scale — from 4 drugs to 226
5. Make step 1 resumable. It now restarts from zero; save after each drug and collect only what is missing.
6. Skip XML already on disk, judged by setId and effectiveTime.
7. Add one runner that executes steps 1–6 for a whole drug list overnight.

### C. Close the traps the paper already reported
8. Prefer oral and parenteral products in step 3. The paper names a topical label as the cause of its only
   false negative (clotrimazole, §3.3); our atropine run picked an ophthalmic solution for the same reason.
9. Check whether step 2 covers `34071-1` and `42232-9`, the two Warnings sections v2 reads, and add them if not.

### D. Keep a record
10. Log drug name, setId, effectiveTime, model and date for every run. When our numbers diverge from the
    paper's, this log is where the cause is found.

### E. Decisions needed first (not resolvable in code)
11. How large the Claude comparison should be. The cost follows from the number of drugs; it needs pricing
    before it runs, and paid services are confirmed with the user first.
12. Whether to replace collection with v5's label-import code or stay on the current TSV files.

Suggested order: 1, 2, 5, 10. Once those are done, any model can be compared under identical conditions.

## Current state (2027-01-01)

DILI 4 drugs, DICT 5 drugs, AE 4 labels have each been run once. DILI step 5 was answered by the chat model by
hand; DICT and AE used Qwen2.5-32B in 4-bit on free Kaggle T4 GPUs. Agreement with the paper's own output is
2/4, 2/5 and, for AE extraction, F1 85.8% against the paper's 87.0% — numbers that must not be read as
comparable. The reasons are tabulated in [차이.md](차이.md); per-step inputs and outputs are in [README.md](README.md).
