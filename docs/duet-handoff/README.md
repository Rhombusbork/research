# Duet handoff — three research tasks

Each file here lets a fresh cloud Claude Code session continue one local tab's work exactly. Repo `Rhombusbork/research`, branch `study/free-topics`.

| Task | Handoff file | Source tab |
|---|---|---|
| Case collection + frequency survey (precision oncology) | `case-collection.md` | R pasted_content a225 |
| Pharmacy research summary ("약학연구 그동안 한 것들을 정리") | `pharmacy-research-summary.md` (pending) | R 내가 약학연구 그동안 한 것들을 정리해야 해 |
| Applied-omics field screen + deep dives (rare-disease genomics) | `applied-omics-field-deep-dives.md` | R pasted_content 1f8a |

## Prompt to paste into Claude Duet (one message)

```text
Start three Claude Code cloud sessions on repo Rhombusbork/research, branch study/free-topics, permission mode Auto,
network access that allows eutils.ncbi.nlm.nih.gov and www.scimagojr.com (or full).
In each session send exactly this, with <FILE> replaced:
  "/loop Read CLAUDE.md, then docs/duet-handoff/<FILE> and do its next steps one per iteration. Commit and push after each step,
   adding only your task's files. Stop when the file's stop condition is met. Write documents in Korean."
FILE values: case-collection.md · pharmacy-research-summary.md · applied-omics-field-deep-dives.md.
Every 2 hours, ask each session for one line: last commit hash, step done, next step, blockers. Send me one combined brief.
If a session stops or errors, restart it with the same message.
```

## Rules for all three sessions
- Same branch, three writers: `git pull --rebase` before each commit; `git add` named files only, never `-A`.
- No local paths exist in the cloud (`~/personal_assistant`, `~/.claude`, `~/workspace`, Windows files). Each handoff lists what to do without them.
