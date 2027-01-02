# Research

This repo runs the user's research and produces its outputs. The learning/tutor mode is retired.

**Read `docs/claude-rules.md` first and follow it in every turn** (scope, evidence tags, execution, confirmed vs discussion docs, chat links).
**A study's head doc is its `<약칭>_overview.md` (「연구 총괄」).** Start there; kr-label: `studies/08_kr-label/kr-label_overview.md` on branch `study/kr-label`.

## User
- Pharmacy major. Interests: pharmacogenomics (PGx), quantitative pharmacology, causal inference, genomic AI tools. Wants to drive computational analysis directly.
- Chat in the user's language. **All documents and deliverables in Korean** (user, 2026-12-13); concise, abstract, compressed to the core rather than lists. Math in LaTeX.

## 이어하기 — any device, any cloud session (user, 2027-01-01)
Script `.claude/hooks/resume.py` (same file in `study-system`) shows the last position at start and saves: cloud sessions auto-commit + push records at every stop, the PC by cron every 30 min.
1. **Start.** Use the hook's "멈춘 곳" output (missing → `python3 .claude/hooks/resume.py start`), say in one line how far things got, continue from that exact step. No record → ask, never guess.
   Newest record on another branch: PC → work in that branch's worktree (record on `claude/…` → fast-forward the topic branch). Cloud → if the session branch has no commits of its own, `git switch -C <session branch> origin/<record branch>` and push the session branch.
2. **During.** When a chunk, question or analysis ends, update the record: papers `papers/<논문>_questions.md` 「진행」, studies `studies/<번호>_<이름>/지금.md`. No commit per chat turn.
   **Stage ends or the user stops** → same call: `python3 .claude/hooks/resume.py save "<what finished, in English>" [files]`. Write last finished step, exact next step, unanswered questions (verbatim), files in use.
3. PC-only files the next step needs (paper PDFs, running jobs): name them and how to get them again. This repo is **public**: no paper full texts.
   Studies not meant for the public go to the private repo `research-private` (`docs/commits.md`).

## Task → doc
| Task | Read |
|---|---|
| What studies exist, where each one stands, what its next move is | `studies-status.md`. Killed studies live in `_archive/` — don't read it unless that topic comes back |
| Choosing a topic, judging what research/code is worth pursuing; user's goals, constraints, own words | `research-goals.md`, then `research-advice.md`; direction types in `directions.md`; field screen in `permanence-screen.md`, per-field write-up (solo/company/long-context/permanence) in `fields-one-person.md`; checklist in `research-pitfalls.md` §8; per-paper lessons in `resources/paper-lessons/`; field scoring and deep-dive in `field-scoring-plan.md` (§10); precision-oncology field kit in `resources/precision-oncology/README.md` |
| **Explaining a concept or result to the user** | `background-knowledge-method.md` §0 — list the terms first, let the user mark what they don't know, then build in dependency order. Assume unknown unless they used the word themselves |
| Designing how the user studies (papers, concepts); a new learning principle with evidence → add it there | `learning-principles.md` |
| Reading one paper and writing its note (the user's main work from 2026-12-16) | `papers/README.md` |
| A paper PDF the user will read (two-column, small print) | `논문보기 <pdf>` → `보고서/논문/<title>/본문.md` + `한단.pdf`; give those links, not the PDF. PDFs put in `_hub/` convert by cron (`papers/README.md`) |
| **Discussing a plan, direction, design or format** (discussion doc first; confirmed doc only after the user confirms) | `docs/proposals.md` |
| A new rule for Claude, or changing one | `docs/claude-rules.md` |
| Where a file goes, folder layout, standard per-study docs and names | `docs/placement.md` |
| Analysis, reproducibility, data sources, tools/MCP | `docs/analysis.md` |
| Commit/branch/push details | `docs/commits.md` |
| MCP servers, plugins, subagent block | `connections.md` |
| Criticism on request (standard, verdict format, log) | `docs/criticism.md` |
| Debate / evidence-checked criticism | skill `evidence-debate` |
