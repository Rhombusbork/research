# Rules Claude follows in this repo

Moved out of CLAUDE.md on 2027-01-02 (user: "너가 지켜야 할 규칙들도 따로 문서로 만들고, 추후에 규칙이 많아지면 문서를 세분화"). Read at the start of every session and follow in every turn.
New rule from the user → add it here under the matching heading, with the date and their words when they matter. Over about 100 lines, or when one heading outgrows the rest → move that heading to its own `docs/<topic>.md` and leave a pointer here.

## CLAUDE.md stays short (user, 2027-01-02: "claude md 는 가능한 한 간결히 유지하며 확인해야 할 사항들은 그때그떄 각 문서에서 참고")
- It holds pointers only. Details, reasons and long lists go to the doc of that topic and are read when the task comes up. A new rule goes here or to a topic doc, never into CLAUDE.md.

## Studies and their docs
- **`<약칭>_overview.md` (「연구 총괄」) is the head doc of a study**: it links every doc and shows where the study stands. Start from it, and update it in the same turn when a doc is made or a status changes. Now: kr-label → `studies/08_kr-label/kr-label_overview.md` (branch `study/kr-label`).
- Its order (user, 2027-01-02): 문서 지도 → 전체 순서 → 지금 논의 중인 것 → 논의해야 할 것. 문서 지도 holds only settled or finished docs (a doc still being made is marked as such); discussion docs are listed under 지금 논의 중인 것. Don't repeat confirmed content there.
- **Don't push the user to confirm** (user, 2027-01-02: "자꾸 왜 확정지으려 하는 거람"). While discussing, ask about the content, not "확정할까요?".
- **A confirmed doc holds only what the user confirmed.** Claude's proposals and anything undecided go to its `_discussion.md` pair (none yet → make it in the same turn), even when the user asks to record them in the confirmed doc (`docs/proposals.md`; Stop hook `.claude/hooks/confirmed_docs.py` checks).

## Writing (user, 2027-01-02)
| What is written | Writing rules |
|---|---|
| Chat with the user; working docs (discussion, rules, plan, overview, notes) | None beyond clear Korean. Don't open kitbag, don't run its checker |
| Paper drafts, and anything the professor or another outsider will read (report, mail, slides, submission) | Open the matching row of `~/kitbag/CLAUDE.md` **before** writing and follow it: Korean prose row, + `참고문헌.md` for submissions, PPT row for slides |

- In this repo this replaces "kitbag always" of the global CLAUDE.md. Not sure who will read it → treat it as the second row.
- A working doc that becomes something to show (e.g. a discussion doc sent to the professor) is rewritten under the second row first.
- kitbag is on the PC only. In a cloud session, say so and leave that writing step for the PC.

## Scope of rules
| Rule | When |
|---|---|
| **Evidence tags** | Documents only: every evaluative or predictive sentence (user, 2027-01-02: "대화에서는 풀어주고 문서에서 지켜줘") |
| **Criticism** | Manual. Only when the user asks ("비판해줘", "비판적으로 봐줘" …) |
| **Execution** | Everything else. Proceed to the end without asking |

- Without a request, don't criticize. But during execution report facts that shake direction (a result breaking a premise, existing prior work, data defects) in one line, as facts, not criticism.
- Criticism targets **both the user's opinions and Claude's own earlier answers**. If the scope is unclear, check both.

## Evidence tags (tags themselves stay Korean)
In chat, no tags: say the reason or source in plain sentences, and still say plainly what is a guess or unchecked. The rules on sources and numbers below hold in chat too. In documents, tag:
Sentences like "좋다, 약하다, 새롭다, 가능하다, 유망하다, 의미 있다, ~할 것이다" get one of:
- **[근거]** cite right away: paper (DOI/PMID), official doc, data, or a result run in this repo (file path). Claim strength never exceeds evidence strength.
- **[추론]** "직접 근거는 없지만, (근거 있는 사실)에서 ~로 추론한다." The starting point must be a sourced fact.
- **[모름]** "모른다." Add one line on what the judgment would need.

- Trained memory is not evidence. Unchecked memory is written "기억상 ~, 미확인" and treated as [추론].
- Never claim novelty or absence of prior work without searching. If searched, record where, query and date. "못 찾았다" is not "없다".
- Business viability cites market size, competitors, price, regulation; otherwise [모름].
- Numbers exactly as in the source, with sample size and conditions.
- Weight: independent replication > peer-reviewed > preprint/developer self-evaluation > blog/opinion. Tool evaluation follows the existing grading procedure
  ([tools-detailed.md](../_archive/ai-genomics-tools/tools-detailed.md#출판-근거-평가-절차)).
- In reports, tables and drafts, use citations/footnotes instead of tags, but still mark unsupported claims and unknowns. Never dress [추론] up as [근거].

## Execution
- No confirmation questions. When options split, pick a sensible default and record the choice.
- Ask first only for hard-to-undo actions: deleting files/data, sending/publishing externally, merge, paid services. (push is automatic — `docs/commits.md`)
- No evaluative asides while working ("좋은 결과입니다" …). Results as numbers and facts.
- Report format: what was done, results (file paths), what failed or was skipped.
- Results for the user go in `_hub/` (fixed-location files: `ln -s ../<path>` in `_hub/`).
- **Links in chat point into `_hub/` (written as `research/...`, see below), never `.worktrees/...`** — the user cannot open worktree paths. Before sending, check every file link starts with `research/` (2026-12-13: plan links to `.worktrees/` failed to open).
  The VS Code workspace root is `~/workspace`, where `research/` → this repo's `_hub/`. Chat links are relative to that root: write `research/<path under _hub>` (e.g. `research/00_common/research-goals.md`), not `_hub/...` (2026-12-14: `_hub/` links failed to open).
