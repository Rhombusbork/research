# S2a — reproduction targets, no model training ($0, no GPU)

Every number below is reproducible from two public sources and nothing else:
MaveDB score CSVs (`GET /api/v1/score-sets/{urn}/scores`, no auth) and the AlphaMissense
precomputed table (`storage.googleapis.com/dm_alphamissense/AlphaMissense_aa_substitutions.tsv.gz`,
HTTP 206 on a Range request, no auth — both verified 2026-12-10).

## J-ladder — descend only after the row above is matched

| J | what I hand over | target to hit |
|---|---|---|
| J3 | a working MaveDB fetch for one URN | Table 1 row counts |
| J2 | function signatures and the step list | the two paired sets |
| J1 | one-line specs (`"count the discordant class"`) | discordance counts and r |
| **J0** | nothing | **38 of 195, and 140 of 222** |

## Target list

| # | target | value | tolerance | note |
|---|---|---|---|---|
| 1 | score sets, post-filter missense counts | CYP2C9 activity **6,142** · CYP2C9 abundance **6,370** · CYP2C19 abundance **7,830** · NUDT15 stability **2,922** · NUDT15 sensitivity **2,934** | exact | MaveDB pre-filter counts are 6,524 / 6,821 / 8,149 / 3,100 / 3,100 — the gap is the filter you must rebuild |
| 2 | total | **26,198** | exact | sum of row 1 |
| 3 | positions covered | 477 / 486 / 486 / 163 / 163 | exact | |
| 4 | normalization convention | wild-type ≈ 1.0, nonsense ≈ 0.0 | — | check before any cutoff is applied |
| 5 | score medians | CYP2C9 activity **0.55**; other four **0.75–0.89** | ±0.02 | a cheap sanity gate on row 4 |
| 6 | CYP2C9 paired set | **4,421** | exact | join on protein-level HGVS |
| 7 | NUDT15 paired set | **2,844** | exact | |
| 8 | CYP2C9 paired correlation | raw Pearson **r = 0.748** | ±0.01 | |
| 9 | NUDT15 paired correlation | raw Pearson **r = 0.384** | ±0.01 | |
| 10 | CYP2C9 discordant, \|Δ\| > 0.3 | **1,236 (28%)** | exact | |
| 11 | NUDT15 discordant, \|Δ\| > 0.3 | **1,364 (48%)** | exact | |
| 12 | NUDT15 discordant-fraction sweep | **78.3% → 21.1%** across the cutoff range | ±1pp | reproduce the range, not one point |
| 13 | CYP2C9 stable-but-dead | **n = 195** | exact | **the paper states activity < 0.3 but I did not find the abundance cutoff stated in the text.** Infer the cutoff that yields 195 — this is the puzzle, not a lookup |
| 14 | AlphaMissense thresholds | benign **0.34**, pathogenic **0.564** | — | the developers' own cutoffs |
| 15 | **of the 195, scored benign** | **38 (19%)** | exact | **primary J0 target** |
| 16 | of the 195, scored pathogenic | **56%** | ±1pp | |
| 17 | CYP2C9 category medians | stable-but-dead **0.64** · concordant-LOF **0.86** · concordant-WT **0.20** | ±0.02 | |
| 18 | Mann–Whitney U | vs concordant-LOF **P = 4.15e−20** · vs concordant-WT **P = 4.28e−57** | same order of magnitude | |
| 19 | NUDT15 paradoxical-resistant | **n = 222**, defined as abundance **< 0.3** and sensitivity **> 0.8** | exact | definition is stated in the text |
| 20 | of the 222, scored pathogenic | **140 (63%)**, median AlphaMissense **0.67** | exact / ±0.02 | **second J0 target** |
| 21 | NUDT15 thiopurine-sensitive-stable | **n = 220**, median **0.92**, **201 (91%)** flagged pathogenic | exact | |
| 22 | that category vs concordant-sensitive | medians **0.92 vs 0.95**, P = **7.54e−5** | — | significant yet small — the point of the row |

## Stopping rules (write these down before you run anything)

- Row 1 off by a few variants → your filter differs; that is a finding, not a bug. Record the diff.
- Row 6 or 7 off → your join key or HGVS normalization is wrong. Fix before going further.
- Row 15 off by more than 2 → re-derive row 13's cutoff; do not tune the cutoff to hit 38.
  **Tuning a threshold until the target appears is the failure mode this whole block exists to teach.**
