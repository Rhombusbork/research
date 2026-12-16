# Handoff — narrow applied-omics field screen and per-field deep dives

Written 2026-12-16 by the session that did the work. Branch `study/free-topics`. Read `CLAUDE.md` first (evidence tags, Korean deliverables, no confirmation questions).

## 1. Goal

The user's words (pasted prompt, 2026-12-16):
> 정밀종양학과 같은 계열 — "소프트웨어 도구를 실제 생물 측정 자료에 적용하는 분야" — 만 좁게 탐색해 줘. … 표를 보여 주면 내가 2~3개를 고른다. 고른 분야마다 field-scoring-plan.md §10 의 9단계로 심층 평가한다.

Follow-up: "희귀질환 유전체를 정밀종양학 본거처럼 자세히 보며 매우 상세히 비교하는 문서 만들어줄 수 있나"

Done means: each field the user picks has a `resources/<field>/` folder with the §10 nine steps, compared side by side with `resources/precision-oncology/`.
**Stop condition:** stop after the fields the user picked. Rare-disease genomics is the only one picked so far. Don't start another field until the user names one; the candidate table is A01–A12 in `resources/applied-omics-fields/fields-table.md`.

## 2. State now

Finished:
- `resources/applied-omics-fields/README.md`: 12 candidates drawn from GTN topics, nf-core pipelines and the two reviews (`bioinformatics/01_…`, `02_…`).
- `resources/applied-omics-fields/fields-table.md`: five columns (① public data, ② cases, ③ compute, ④ saturation, ⑤ pharmacy link), one table per column, no summed score. Supporting files: `pm_hits.tsv`, `sat_counts.tsv`, `scripts/pmq.py`, `scripts/counts.py`, `scripts/queries.tsv`, `scripts/sat.tsv`.
- `resources/rare-disease-genomics/` (A01, the user's pick): `vs-precision-oncology.md` (all nine steps + verdict §9), `cases.md` (32 cases), `survey/` (tiered sample of 58 papers, hand labels in `sample_labels.tsv`, case queries Q1–Q4), `scripts/survey.py`, `anchor_hits.tsv`.
- `_hub/applied-omics-fields` and `_hub/rare-disease-genomics` are symlinks into `resources/`.

Half-done (written as "남은 것" in `vs-precision-oncology.md` §7 and README):
- Survey: no second labeler; the tier journal lists are hand-made; on-topic sample is only 8–16 papers per tier.
- Not done for rare disease: link checking and environment install (oncology checked 118 links).
- Open question the user must answer: can 제주대 sign the Genomics England access agreement or the All of Us DURA?

## 3. Next steps (one per loop iteration)

1. Wait for the user to pick the next field(s). Do not pick for them.
2. Per picked field X: anchor review from PubMed (verify with `resources/applied-omics-fields/scripts/pmq.py`) → write `resources/X/README.md`.
3. Case collection: write PubMed queries in `resources/X/survey/queries.tsv`, run `scripts/survey.py query`, then `classify`, then judge by hand → `cases.md` (§1 public / §2 mixed / §3 institutional-now-public / §4 controlled or paid).
4. Tiered survey: copy `resources/rare-disease-genomics/scripts/survey.py` and change only `BASE`, `TIER_A`, `TIER_B`, `K`, `WET`, `COH`. Keep seed 20261216. Then `sample` → `classify` → hand labels in `sample_labels.tsv`. Add an on-topic/off-topic column, because broad queries pull in Mendelian-randomization papers.
5. Write `resources/X/vs-precision-oncology.md` with the same section layout as the rare-disease one (§1–§9, conclusion last).
6. Optional rare-disease fixes: grow the on-topic sample to 20 per tier; do a prior-art check of the ClinVar-audit idea (`prior-art-first.md`, four axes).

## 4. Method decisions and user preferences

- No summed scores; compare column by column (`field-scoring-plan.md` §2).
- Candidates come from external lists, not memory. Cases come from PubMed queries; every citation is verified on PubMed (PMID, journal, year). Mark evidence with 📄/🧾/🧠/🌐 and the tags [근거]/[추론]/[모름].
- Web search cap: 4 per field for the screen, 10 for step 6.
- Explanations follow `background-knowledge-method.md` §0: list the terms first, build bottom-up, conclusion at the end. Assume the user doesn't know a term unless they used it themselves.
- Deliverables are in Korean and concise. Chat follows the user's language, short.
- Token frugality: keep each Bash call under 120 s (a hook blocks longer timeouts and background runs). Split API loops into chunks; the scripts resume (`pmq.py`) or run fast. NCBI returns 429 errors, which the scripts retry.

## 5. Inputs outside the repo

- `~/.claude/CLAUDE.md` and memory (`~/.claude/projects/-home-neojun6007-research/memory/`) hold the language and reply-length rules above. Section 4 summarises what matters; nothing else is needed.
- `~/personal_assistant/docs/token_saving.md`: token rules, summarised in section 4.
- `~/.claude/hooks/block-watch.py` and `check-links.py` won't exist in the cloud. Self-enforce the 120 s limit, and keep chat links as `research/<path under _hub>`.
- Scratchpad: the review full-text extract (`marwaha.txt`) is not kept. Re-fetch PMC8883622 if needed.
- No local environment is needed; only Python 3 stdlib plus network access to NCBI E-utilities.

## 6. Commit rule

Stage only your own paths and commit with explicit paths: `git commit -- <paths>`. One commit per step, English message ending with the Co-Authored-By line, then push to `study/free-topics`. Never merge to main.

## 7. Duet run (added 2026-12-16 at the user's request; overrides §3 order for cloud runs)

User: run it continuously in Duet; open-ended work gets a high cap per run, then stop and report.
1. While no new field is picked, do §3 step 6 first (rare-disease fixes): (a) grow the on-topic sample to 20 per tier and update `vs-precision-oncology.md` numbers;
   (b) second labeler on the rare-disease sample (fresh subagent that sees only the classify output), percent agreement + Cohen's κ;
   (c) prior-art check of the ClinVar-audit idea (`prior-art-first.md`, four axes, ≤10 web searches); (d) link check of the rare-disease folder.
2. Then stop and report: one line per remaining candidate A02–A12 from `resources/applied-omics-fields/fields-table.md` (name, ① public data, ② cases, ⑤ pharmacy link). Do not pick.
3. When the user names a field (Duet relays "다음 분야: A0x"), do §3 steps 2–5 for it to the end, then stop and report the §9 verdict in three lines.
State (2026-12-16 run): step 1 (a)–(d) all done — (a) 95d2607, (b) c2bc7aa, (c) b0751b0 `resources/rare-disease-genomics/prior-art/` (broad ClinVar-audit form pre-empted by Walsh 2026, PMID 43012268; open gap: ClinVar drug-response classifications), (d) b1aaf1d `link_check.tsv`. Next: step 2 report, then wait for the user's field pick.
State (2026-12-16 Duet task, 14:5x KST): commit 6ff506f moved both folders to `_archive/applied-omics-fields/` and `_archive/rare-disease-genomics/`; every `resources/applied-omics-fields|rare-disease-genomics` path above now lives under `_archive/`. Step 2 report (A02–A12, one line each) sent to the user; waiting for their pick. A newly picked field still goes to `resources/<field>/` (the user restarted this work after archiving it).
4. The 120 s Bash limit is a local hook; in the cloud keep calls short anyway and make API loops resumable.
