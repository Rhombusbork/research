# A1 question bank — open one file at a time

Rule: do **not** open `T{n}.md` before `T{n-1}.md` is answered and committed.
The seal only works if later text is unseen. Files are numbered in reading order.

| file | source text | stage | what it trains |
|---|---|---|---|
| `T0.md` | abstract sentences 1–2 | **S0 sealed design** | ideation, ground-truth choice, baseline, numeric prediction |
| `T1.md` | abstract sentences 3–4 (what was measured) | S1 | reading a measurement spec |
| `T2.md` | Methods — datasets and filtering | S1 | where variants disappear |
| `T3.md` | Methods — thresholds and categories | S1 | how a boundary makes a result |
| `T4.md` | abstract + Results — predictor comparison | S1 | what the claim actually is |
| `T5.md` | Results — their own model | S1 | distinguishing contribution from benchmark |
| `T6.md` | Limitations | S1 | what cannot be claimed |
| `T7.md` | Data availability + Conclusion | S1 → S2 | reproducibility surface |
| `S2a_targets.md` | — | **S2 reproduction, $0** | 22 numeric targets, J3→J0 ladder, stopping rules |
| `S2b_model.md` | — | S2 reproduction, GPU | 10 model targets; why a weak number is the honest one |
| `S3_transfer.md` | — | **S3 transfer to G6PD** | a real circularity gate, sealed prediction |
| `S4_rebuttals.md` | — | S4 explanation | ten rebuttals drawn from documented failure modes |

Output convention: **English sentences and English questions only.** Korean translation on request
([../METHOD.md](../METHOD.md) Claude rule 7: original first, blank line, translation below).

Answer format for every file:

```
Q1. <answer>            confidence: high | medium | low
Q2. ...
```

Confidence is required. A high-confidence wrong answer goes to
[../design-errors.md](../design-errors.md) with ‼.

## Verbatim-text status (2026-12-10)

Europe PMC returned HTTP 503 for both the full text and the abstract during this session.
Sentences 1–2 were captured before the outage and are verbatim. Sentences 3–9 and the Methods
text are **not yet inserted** — each file marks the gap with `> [원문 삽입 대기]`.
Questions were written against facts already verified in [../CONTEXT.md](../CONTEXT.md),
so they stand independently of the exact wording; the quote slots get filled when the API returns.
Nothing in this bank is invented from memory.
