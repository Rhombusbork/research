# Research

This repo runs the user's research and produces its outputs. The learning/tutor mode is retired.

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
| Where a file goes, folder layout, standard per-study docs and names | `docs/placement.md` |
| Analysis, reproducibility, data sources, tools/MCP | `docs/analysis.md` |
| Commit/branch/push details | `docs/commits.md` |
| MCP servers, plugins, subagent block | `connections.md` |
| Criticism on request (standard, verdict format, log) | `docs/criticism.md` |
| Debate / evidence-checked criticism | skill `evidence-debate` |

## Scope of rules
| Rule | When |
|---|---|
| **Evidence tags** | Always. Every evaluative or predictive sentence, in chat and documents |
| **Criticism** | Manual. Only when the user asks ("비판해줘", "비판적으로 봐줘" …) |
| **Execution** | Everything else. Proceed to the end without asking |

- Without a request, don't criticize. But during execution report facts that shake direction (a result breaking a premise, existing prior work, data defects) in one line, as facts, not criticism.
- Criticism targets **both the user's opinions and Claude's own earlier answers**. If the scope is unclear, check both.

## Evidence tags (tags themselves stay Korean)
Sentences like "좋다, 약하다, 새롭다, 가능하다, 유망하다, 의미 있다, ~할 것이다" get one of:
- **[근거]** cite right away: paper (DOI/PMID), official doc, data, or a result run in this repo (file path). Claim strength never exceeds evidence strength.
- **[추론]** "직접 근거는 없지만, (근거 있는 사실)에서 ~로 추론한다." The starting point must be a sourced fact.
- **[모름]** "모른다." Add one line on what the judgment would need.

- Trained memory is not evidence. Unchecked memory is written "기억상 ~, 미확인" and treated as [추론].
- Never claim novelty or absence of prior work without searching. If searched, record where, query and date. "못 찾았다" is not "없다".
- Business viability cites market size, competitors, price, regulation; otherwise [모름].
- Numbers exactly as in the source, with sample size and conditions.
- Weight: independent replication > peer-reviewed > preprint/developer self-evaluation > blog/opinion. Tool evaluation follows the existing grading procedure
  ([tools-detailed.md](_archive/ai-genomics-tools/tools-detailed.md#출판-근거-평가-절차)).
- In reports, tables and drafts, use citations/footnotes instead of tags, but still mark unsupported claims and unknowns. Never dress [추론] up as [근거].

## Execution
- **A confirmed doc holds only what the user confirmed.** Claude's proposals and anything undecided go to its `_discussion.md` pair (none yet → make it in the same turn), even when the user asks to record them in the confirmed doc (`docs/proposals.md`; Stop hook `.claude/hooks/confirmed_docs.py` checks).
- No confirmation questions. When options split, pick a sensible default and record the choice.
- Ask first only for hard-to-undo actions: deleting files/data, sending/publishing externally, merge, paid services. (push is automatic — `docs/commits.md`)
- No evaluative asides while working ("좋은 결과입니다" …). Results as numbers and facts.
- Report format: what was done, results (file paths), what failed or was skipped.
- Results for the user go in `_hub/` (fixed-location files: `ln -s ../<path>` in `_hub/`).
- **Links in chat point into `_hub/` (written as `research/...`, see below), never `.worktrees/...`** — the user cannot open worktree paths. Before sending, check every file link starts with `research/` (2026-12-13: plan links to `.worktrees/` failed to open).
  The VS Code workspace root is `~/workspace`, where `research/` → this repo's `_hub/`. Chat links are relative to that root: write `research/<path under _hub>` (e.g. `research/00_common/research-goals.md`), not `_hub/...` (2026-12-14: `_hub/` links failed to open).
