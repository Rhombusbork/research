# Analysis rules (reproducibility) and tools

Moved from CLAUDE.md (2026-12-13).

## Reproducibility
- `work/data/` is the original. Read only; never modify or delete. Processed data goes in `results/`.
- Every analysis is written as a file in `work/scripts/` and run from there — one-off calculations too.
- Results in `work/results/<날짜>_<주제>/`, with a README.md giving the script path and run command. Figures in `work/figs/`.
- Report only numbers from run output. Never compute from memory.
- Python only from `.venv`. After adding packages, pin versions with `.venv/bin/pip freeze > requirements.txt`.
- Statistical tests: give test name, sample size, effect size, multiple-testing correction.
- Figures: axis units, sample size, meaning of error bars (SD/SEM/CI).
- After each analysis, re-read scripts and results yourself before committing (input counts, denominators, missing-data handling, reported numbers match output).
  No subagents — for usage reasons only `web-fetch` remains, the rest blocked by a hook (`connections.md`).

## Data sources and tools
- Public DBs (UniProt, Ensembl, gnomAD, PubMed …): call public REST APIs from scripts. The calling code must remain as a file.
- Call tools only when needed. Default is public REST APIs from scripts; MCP/skills only when that can't do it. Turn off unused servers (`connections.md`).
- **All MCP servers are off by default** (2026-12-13). If one is truly needed, say in one line which and why, and let the user enable it via `/mcp` in chat.
  Never change enable/disable settings without being asked.
- **The REST rule applies only to data sources. For reading literature, documents and web pages use `WebSearch` and web-page fetch.**
  If there's no API (web-UI-only like FDA Safety Labeling Changes) or the API returns `not open access`, **don't stop there.**
  Search the web for an accessible copy — author manuscript, institutional repository, preprint, conference abstract, supplementary material, publisher's free version.
  Asking the user for the PDF comes **after** that, not first.
  (The 2026-12-12 session ran all 27 lookups via REST only and never used web search, so one `not open access` line blocked a candidate verdict for a day.
  That paper did turn out to be paywalled, but writing "blocked" without checking was the mistake.)
- For choosing research topics, the `scientific-problem-selection` skill is available.
