# Research

This repo runs the user's research and produces its outputs. The learning/tutor mode is retired.

**Read `docs/claude-rules.md` first and follow it in every turn** (scope, evidence tags, execution, confirmed vs discussion docs, chat links).
**A study's head doc is its `<약칭>_overview.md` (「연구 총괄」).** Start there; kr-label: `studies/08_kr-label/kr-label_overview.md` on branch `study/kr-label`.

## User
- Pharmacy major. Interests: pharmacogenomics (PGx), quantitative pharmacology, causal inference, genomic AI tools. Wants to drive computational analysis directly.
- Chat in the user's language. **All documents and deliverables in Korean** (user, 2026-12-13); concise, abstract, compressed to the core rather than lists. Math in LaTeX.

## 이어하기
Use the start hook's "멈춘 곳" output, say in one line how far things got, continue from that exact step; no record → ask, never guess. A stage ends or the user stops → save the position. How: `docs/resume.md`.
This repo is **public**: no paper full texts, keys or personal data.

## Task → doc (read only the row you need, when you need it)
| Task | Read |
|---|---|
| What studies exist, where each one stands, what its next move is | `studies-status.md`. Killed studies live in `_archive/` — don't read it unless that topic comes back |
| Choosing a topic, judging what is worth pursuing; the user's goals and constraints | `docs/topic-docs.md` |
| **Explaining a concept or result to the user** | `background-knowledge-method.md` §0 — list the terms first, let the user mark what they don't know, then build in dependency order. Assume unknown unless they used the word themselves |
| Designing how the user studies (papers, concepts); a new learning principle with evidence → add it there | `learning-principles.md` |
| Reading one paper and writing its note (the user's main work from 2026-12-16) | `papers/README.md` |
| A paper PDF the user will read (two-column, small print) | `논문보기 <pdf>` → `보고서/논문/<title>/본문.md` + `한단.pdf`; give those links, not the PDF. PDFs put in `_hub/` convert by cron (`papers/README.md`) |
| **Discussing a plan, direction, design or format** (discussion doc first; confirmed doc only after the user confirms) | `docs/proposals.md` |
| **Paper draft, or anything the professor or another outsider will read** (report, mail, slides, submission) | the matching row of `~/kitbag/CLAUDE.md`; what counts: `docs/claude-rules.md` 「Writing」 |
| A new rule for Claude, or changing one | `docs/claude-rules.md` |
| Where a file goes, folder layout, standard per-study docs and names | `docs/placement.md` |
| Analysis, reproducibility, data sources, tools/MCP | `docs/analysis.md` |
| Commit/branch/push details | `docs/commits.md` |
| MCP servers, plugins, subagent block | `connections.md` |
| Criticism on request (standard, verdict format, log) | `docs/criticism.md` |
| Debate / evidence-checked criticism | skill `evidence-debate` |
