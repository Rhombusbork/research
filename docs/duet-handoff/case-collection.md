# Handoff — case collection (precision oncology)

Source tab: local Claude Code session "R pasted_content a225", 2026-12-16. Repo `Rhombusbork/research`, branch `study/free-topics`.
Read first: `CLAUDE.md` (repo root; evidence tags, execution rules), `resources/precision-oncology/cases.md` (the deliverable).

## Goal (user's words)
> "새 실험 없이 남이 만든 자료를 분석해 학술지에 실린 연구"를 더 모은다.
> 넓힐 방향: 2024~2026년 사례, 면역항암제 밖(표적치료·화학요법·약물유전), 중위 학술지, 한국 연구자 사례, cBioPortal·GENIE·MSK-CHORD·DepMap 자료를 쓴 논문.
> §6 체계 검색(빈도 측정): 검색식 고정 → 학술지 층별 무작위 표본(층당 20편 상한) → 자료 공개 문구로 §1~§4 분류 → 층별 비율. 끝나면 §5 관찰을 새 숫자로 고친다. 커밋·푸시.

User later: run continuously, commit in between, token cost is fine.

**Run length (user, 2026-12-16: high cap per run; "계속" = one more run of the same size)**: one run = next steps 1–4 + up to **+100 cases** (step 5), then step 6, commit, push, stop and report.
When the user says 계속/continue: run step 5 again for another +100 cases with new queries (Q-numbers continue), re-run step 6, stop.

## State now (2026-12-16, after run 2)
- `cases.md`: 282 cases (§1 219 · §2 19 · §3 12 · §4 32). Run 2 added 100 from Q38–Q64 (picks + reasons in `survey/expand5_picked.tsv`). §5 rewritten.
- Survey, hand tiers: 106 papers (A 26 = census, B 40, C 40), weighted S1 13% (±10pp), S1E 51%. Population is **9,565 unique** papers — the quarter split double-counts (sum 12,174); re-weighting with unique sizes (A 26, B 264, C 9,275) leaves the estimates unchanged.
- Step 3 done with OpenAlex 2-yr mean citedness (SCImago still 403): top 10% journals = A (571 papers), next 15% = B (2,422), rest = C (6,572); 20/tier, seed 20261217 → weighted S1 37% (±16pp), S1E 28%. Disagrees with hand tiers; intra-coder re-code of 20 run-1 C papers agreed 17/20 (S1 3/3), so the gap is sampling/composition, not coder drift. Caveat: JCO/Ann Oncol rank low in OpenAlex (meeting abstracts in denominator).
- Not done: blind second coder for the 47 new hand-tier papers and the 60 OpenAlex-tier papers (Agent tool blocked in run 2).
- Long jobs: a local hook blocks Bash `run_in_background` and timeouts > 120 s; run 2 split NCBI/OpenAlex calls into < 60 s foreground chunks (classify 70 PMIDs per call).
- Next run ("계속"): step 5 from Q65 (+100 cases), then step 6. Open items: enlarge OpenAlex-tier sample to 40/tier (exclude `sample_ext.tsv` PMIDs) to settle 13% vs 37%; second coder; SJR CSV if the user drops it in `survey/`.

## Next steps (one per /loop iteration, in order)
1. **Decisive-move types for the 13 S1 sample papers** (`label==S1` in `sample_labels.tsv`). Read abstract + PMC full text,
   assign types ①–⑦ (defined in `cases.md` §5 item 7 and 6). Add column `move` to `sample_labels.tsv`; add a distribution row to §6.
2. **Second coder**: spawn a fresh subagent that sees only `sample_classified.tsv` (NOT `sample_labels.tsv`) plus the label
   definitions in §6, have it label all 59; compute percent agreement and Cohen's κ; record disagreements in `survey/second_coder.tsv`; report in §6.
3. **External tiers**: download the SCImago journal ranking CSV (2024), re-tier by SJR quartile (Q1 top decile = A, rest of Q1 = B, Q2–Q4 = C or similar — record the rule),
   re-sample 20/tier with seed 20261217 into `survey/sample_sjr.tsv`, classify, hand-label, compare with the current table.
4. **Bigger sample**: raise to 40/tier on the current tiers (new seed, exclude already-sampled PMIDs), label, update the table and CIs (Wilson).
5. **+100 cases per run** (repeat iterations until this run's +100 is reached): new targeted queries appended to `survey/queries.tsv` as Q8, Q9 …, e.g.
   GDSC/CTRP/PRISM chemotherapy response in mid-tier journals; DepMap-only S1 in mid-tier; germline pharmacogenes (DPYD, UGT1A1, TPMT/NUDT15) in TCGA/GENIE cancer patients;
   Korean affiliation + targeted therapy; GENIE BPC (§4); TCGA-CDR-style "data-defect" papers (resource/quality-audit genre). Run `query` (top 10) → `classify` → add only rows passing the §1 criterion
   (cases.md header) to the right section. Authors/journal/year come from the classify output, never from memory.
6. After the stop condition: rewrite `cases.md` §5 with final numbers; update the `cases.md` row in `resources/precision-oncology/next-sessions.md`.

## Decisions already made (don't re-decide)
- Candidates come from PubMed queries, not remembered titles (memory produced wrong journals before).
- Population restricted to `pubmed pmc[sb]` so data-availability text can be read; non-PMC count is reported alongside.
- Tier lists A/B are hand-made (in `survey.py` `TIER_A`, `TIER_B`) — step 3 tests this.
- Labels: S1 public only & no new experiment · S1E public + own wet-lab · S2 public + own patients · S3 institution's own data now public · S4 paid/controlled · OWN own data mainly · NA. Wet-lab = experiment words in Methods sections, judged with the title.
- Evidence marks in tables: 📄 PMC data statement read · 🧾 abstract/search summary · 🧠 memory (avoid adding new 🧠).
- Preprints (medRxiv/bioRxiv) are counted but marked; not added to §1 as journal cases.

## Rules from outside the repo (the cloud session has no ~/.claude)
- Documents in Korean, concise; chat with the user in Korean (해요체/존댓말), short, no filler.
- Evaluative sentences carry 근거/추론/모름 tags (repo `CLAUDE.md`). "못 찾았다" ≠ "없다"; record query, DB, date.
- No confirmation questions; pick a sensible default and record it. Ask only before deleting data, merging, or paid services.
- Commit after each step: `git add` only the files this task touches (`resources/precision-oncology/cases.md`, `.../survey/*`, `.../scripts/survey.py`, `.../next-sessions.md`), message in English, then `git push`. Other tasks commit to the same branch — never `git add -A`.
- NCBI E-utilities: ≤3 requests/s without a key (script sleeps 0.4 s); on HTTP 429 wait and retry. The cloud environment's network must allow `eutils.ncbi.nlm.nih.gov` and `www.scimagojr.com`.
- `survey.py` needs only the Python standard library. The local micromamba env is not needed.
