# S3 — transfer to G6PD (results unknown to us)

## What changed on 2026-12-10, and why it matters

I earlier wrote that G6PD offers "two independent ground truths". **That was wrong.** The MaveDB
G6PD score sets (`urn:mavedb:00001266-a-1` yeast growth, `-b-1` VAMP-seq, 10,675 / 10,674 variants,
deposited 2026-02-08) carry one publication: **Geck, Wheelock, Powell, Wang et al. 2025,
`10.1101/2025.08.11.669723`, titled "Evidence for G6PD variant classification…"**.

The group that generated the assay also used it to classify the variants. Any classification taken
from that paper, or from the same laboratory's catalog of G6PD variant interpretations, is therefore
**derived from the measurement it would be checking.** This is exactly the circularity that T0 Q2
asked you to anticipate, appearing in the real data.

Non-circular ground truth, and its cost:

| candidate | circular? | problem |
|---|---|---|
| Geck 2025 classifications / same-lab variant catalog | **yes** | derived from this DMS |
| **WHO legacy classes I–IV as carried in the CPIC G6PD allele functionality table** | no | assignments predate the DMS, but cover **designated alleles only**, and the CPIC table's last revision appears to be 2018 [미확인 — confirm the file date at cpicpgx.org before use] |
| 2022 revised WHO classes (A / B / C / U) | no | **incomplete**: alleles have not yet been reclassified, and former classes II and III were merged into B |
| patient-level clinical phenotype | no | not public at variant resolution |

## Gate — run this before anything else

Count how many of the 10,674 paired G6PD variants carry a **pre-2025** WHO/CPIC class.

- **≥ 50 matched variants** → proceed with the full design below.
- **< 50** → drop the external grade entirely and reduce S3 to the internal question: how large is the
  decoupling between the two G6PD axes, and where does it sit in the structure. Do not substitute the
  circular source to rescue the sample size.

## Design (same shape as A1, one axis changed)

1. Fetch both axes, join on protein-level HGVS, report the paired n yourself (we do not know it).
2. Report the paired correlation and the discordant fraction at \|Δ\| > 0.3, **plus the sweep**, as
   rows 8–12 of [S2a_targets.md](S2a_targets.md) do for the other genes.
3. Define the two directional categories by analogy, and state the cutoffs **before** looking at counts.
4. Cross-tabulate against the non-circular grade, if the gate passed.
5. Negative controls, both mandatory: synonymous variants where available, and a position permutation
   that preserves the per-position count structure.

## Prediction, sealed before step 1

Write and commit your expected paired correlation and discordant fraction for G6PD, with a reason.
CYP2C9 came out at r = 0.748 and NUDT15 at r = 0.384. G6PD's two axes are a **yeast growth** readout
and a **VAMP-seq abundance** readout — argue from what those two quantities are, not from the other
two genes' numbers.

## What this can and cannot claim

Allowed: "the two axes decouple for X% of variants, concentrated at <structural feature>."
Not allowed: any statement that reassigns a clinical function grade. The authors of the reproduction
target drew that line themselves — "the defensible use of saturation data is prospective triage rather
than direct assignment" — and we inherit it.
