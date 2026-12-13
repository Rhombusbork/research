# Analysis rules (reproducibility) and tools

Moved from CLAUDE.md (2026-12-13).

## Reproducibility
- `work/data/` is the original. Read only; never modify or delete. Processed data goes in `results/`.
- Every analysis is written as a file in `work/scripts/` and run from there — one-off calculations too.
- **Anything repeatable goes through a script, not just statistics** (user, 2026-12-13): bulk fetching,
  parsing, building documents from files, cross-checking that reported numbers match the output.
  If Claude would otherwise read a lot into the session to produce something, write the script instead —
  the 109-script archive was built from the files, not by reading the chat back.
- Results in `work/results/<날짜>_<주제>/`, with a README.md giving the script path and run command. Figures in `work/figs/`.
- Report only numbers from run output. Never compute from memory.
- Python only from `.venv`. After adding packages, pin versions with `.venv/bin/pip freeze > requirements.txt`.
- Statistical tests: give test name, sample size, effect size, multiple-testing correction.
- Figures: axis units, sample size, meaning of error bars (SD/SEM/CI).
- After each analysis, re-read scripts and results yourself before committing (input counts, denominators, missing-data handling, reported numbers match output).
  No subagents — for usage reasons only `web-fetch` remains, the rest blocked by a hook (`connections.md`).

## Detached runs: declare the output path before launching (user, 2026-12-13)

The point is that a run keeps going, and stays picked-up-able, without Claude sitting in the session
burning tokens on it. So **every run writes to a path decided before it starts**, and the user or the
next session continues from those files alone.

1. **Never hold a long run in the foreground, and never set a wake-up for it.** Anything over about a
   minute is launched detached (`nohup … &`). The process costs no tokens while it runs, but a completion
   notification costs a turn, so Claude does not wrap it in `wait`/`sleep` to be woken when it exits.
   It reports the paths, moves on, and reads the log tail on the user's next message.
2. **The log lives in the results folder, not the scratchpad.** `work/results/<날짜>_<주제>/run.log`.
   The scratchpad is cleared by reboots and cleanups — a 2026-12-13 run lost its only progress record
   that way. Anything a later session needs to read belongs under `results/`.
3. **Write the run card before launching**, as `work/results/<날짜>_<주제>/README.md`, with:
   the exact command, the output files it will create, the log path, how to check whether it is still
   running (`pgrep -af <script>`), and how to resume. That file is the handover; the chat is not.
4. **Resume-safe by default** for anything over about five minutes: skip units already present in the
   output and write incrementally, so a kill or a sleeping laptop costs the remaining units, not all of
   them. S3's downloader did this and resumed from 129; S8 did not and would have restarted from zero.
5. **Report progress as counts in the log**, one line per N units, with elapsed seconds. That is what
   makes a stall visible — a run that slowed 10x while the laptop slept was only detectable this way.
6. **On a closed laptop** the process survives while WSL does, but a suspend slows or halts it and a
   full shutdown kills it. So rules 3 and 4 are what make the work continue, not the process itself.

7. **GitHub Actions runs start from a queue-file push, never from `workflow_dispatch` alone.** Each study
   lives on its own branch, and manual dispatch only works for workflows on `main` (IEI S8 got HTTP 404,
   2026-12-13). Trigger: `on: push` with `branches: [<study branch>]` and `paths: [<study>/work/queue/**]`;
   launch by pushing `work/queue/<작업>.run`. `workflow_dispatch` may stay as an extra.

Applies to every study, not just the one in hand.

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
