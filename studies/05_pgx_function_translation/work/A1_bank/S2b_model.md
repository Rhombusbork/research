# S2b — reproduction targets that need training (GPU, optional)

Needs ESM-2 (t33, 650M) embeddings and a two-layer MLP, under **position-based** 5-fold CV.
Embeddings for the three proteins are already in the authors' repository as `.pt` files, so the
embedding step can be skipped on a first pass. Do S2a first; this part is for after the J0 gate.

| # | target | value | tolerance |
|---|---|---|---|
| 1 | F2 baseline per dataset, Pearson r | CYP2C19 abundance **0.720 ± 0.025** · CYP2C9 abundance **0.675 ± 0.031** · CYP2C9 activity **0.667 ± 0.033** · NUDT15 sensitivity **0.659 ± 0.031** · NUDT15 stability **0.537 ± 0.057** | within the stated SD |
| 2 | overall range claim | **r = 0.54–0.72** | — |
| 3 | severe-loss detection | AUROC **0.835–0.917**, AUPRC **0.580–0.784** against floors **0.150–0.354** | ±0.02 |
| 4 | precision@50 | ≥ **0.88** on 4 of 5 datasets; NUDT15 sensitivity **0.64** despite AUROC 0.911 | ±0.04 |
| 5 | calibration | slope **0.88–1.06**, small positive intercept | — |
| 6 | **difference recovery, CYP2C9** | r = **0.284**, 95% CI **[0.250, 0.318]** | CI overlap |
| 7 | discordant separation, CYP2C9 | AUROC **0.600**, CI **[0.582, 0.619]** | CI overlap |
| 8 | discordant separation, NUDT15 | AUROC **0.511**, CI **[0.490, 0.532]**, AUPRC **0.482** vs floor **0.480** | CI overlap |
| 9 | directional categories | AUROC **0.694** (CYP2C9 stable-but-dead) · **0.668** (NUDT15 paradoxical) ; AUPRC **0.093** vs floor 0.044 · **0.120** vs floor 0.078 | ±0.02 |
| 10 | extensions | AlphaFold features: no gain. Multitask: degrades **2 of 4** tasks. Contact-graph GNN: degrades **all 10** comparisons | direction only |

**The point of rows 6–9.** Two models each predicting at r ≈ 0.67 produce a difference that tracks
the measured difference at r = 0.284, and one separation is indistinguishable from chance.
Reproducing a number this weak is harder to fake than reproducing a strong one — if your pipeline
leaks, these numbers go **up**, not down. Treat an AUROC above 0.65 on row 8 as evidence of a leak
in your own code, not as a better result.
