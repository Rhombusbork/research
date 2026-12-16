# Duet handoff — four research tasks

Each file here lets a fresh cloud Claude Code session continue one local tab's work exactly. Repo `Rhombusbork/research`, branch `study/free-topics`.

| Task | Handoff file | Source tab |
|---|---|---|
| Case collection + frequency survey (precision oncology) | `case-collection.md` | R pasted_content a225 |
| Pharmacy research summary ("약학연구 그동안 한 것들을 정리") | `pharmacy-research-summary.md` | R 내가 약학연구 그동안 한 것들을 정리해야 해 |
| Applied-omics field screen + deep dives (rare-disease genomics) | `applied-omics-field-deep-dives.md` | R pasted_content 1f8a |
| 130-paper evaluation (`paper-100-plan.md`) | `paper-130-evaluation.md` | none — written from repo state |

## Run length (user, 2026-12-16)
- Fixed-count task → run until the count is done: 130-paper evaluation runs to P130.
- Open-ended task → high cap per run, then stop and report; "계속" starts another run of the same size: case collection = +100 cases per run.
- Tasks waiting on the user's choice stop there and ask through Duet: pharmacy summary (user-only blanks), applied-omics (next field to deep-dive).

## Prompt to paste into Claude Duet (one message)

```text
Start four Claude Code cloud sessions on repo Rhombusbork/research, branch study/free-topics, permission mode Auto,
network access that allows eutils.ncbi.nlm.nih.gov and www.scimagojr.com (or full).
In each session send exactly this, with <FILE> replaced:
  "/loop Read CLAUDE.md, then docs/duet-handoff/<FILE> and do its next steps one per iteration. Commit and push after each step,
   adding only your task's files. Stop when the file's stop condition is met. Write documents in Korean."
FILE values: case-collection.md · pharmacy-research-summary.md · applied-omics-field-deep-dives.md · paper-130-evaluation.md.
When a session stops and reports, relay its question to me. When I say "계속" for a session, send it the same /loop message again.
Every 2 hours, ask each session for one line: last commit hash, step done, next step, blockers. Send me one combined brief.
If a session errors or stalls (no commit for 2 hours without having reported a stop), restart it with the same message.
```

## Rules for all sessions
- Same branch, four writers: `git pull --rebase` before each commit; `git add` named files only, never `-A`.
- No local paths exist in the cloud (`~/personal_assistant`, `~/.claude`, `~/workspace`, Windows files). Each handoff lists what to do without them.
