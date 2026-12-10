# S4 — the ten rebuttals (answer out loud, no notes)

Write the one-page report for a third reader first. Then answer these. Each is built from a failure
mode documented in [../../CONTEXT.md](../CONTEXT.md) §4 — none is invented.

1. **Circularity.** Your external grade may have been built from the same assay you are checking. Show me how you ruled that out, with the source and its date.
2. **Threshold tuning.** You hit 38 of 195. Did you choose the abundance cutoff before or after seeing 38? Show me the commit order.
3. **Axis conflation.** You call one axis "function". The paper's thesis is that "function" is not one quantity. Which axis did your conclusion actually rest on?
4. **Substrate specificity.** The CYP2C9 activity assay reads one model substrate. Restate your strongest conclusion as it applies to warfarin, and say what breaks.
5. **Leakage.** Positions, not variants, define your folds. Name every place in your code where a test-fold value could still influence a training-fold statistic.
6. **Chance baselines.** One reported separation has AUPRC 0.482 against a floor of 0.480. If your own number came out at 0.62, what are the two explanations, and which did you check first?
7. **Epistasis.** Clinical alleles are haplotypes (`CYP2C9 *2/*3`, `NUDT15 *3`). Your analysis is single-variant. What is the strongest claim your data support about a star allele?
8. **Multiple testing inside the loop.** Count the comparisons you ran across all thresholds, categories and genes. What is your effective alpha, and did you fix it before or after?
9. **The negative result's floor.** With 5 folds, the paired Wilcoxon cannot go below P = 0.0625. If you report "no difference", on what did you base it instead?
10. **Transfer.** You moved the design to a gene the paper never touched. Name the one feature of the new gene that most threatens the transfer, and the measurement that would settle it.

Pass: average 8 / 10, scoring each 0–10. Anything at 7 or below is re-asked from a different angle
in a later session. A high-confidence wrong answer goes to [../design-errors.md](../design-errors.md) with ‼.
