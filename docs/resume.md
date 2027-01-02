# 이어하기 — any device, any cloud session (user, 2027-01-01)
Script `.claude/hooks/resume.py` (same file in `study-system`) shows the last position at start and saves: cloud sessions auto-commit + push records at every stop, the PC by cron every 30 min.
1. **Start.** Use the hook's "멈춘 곳" output (missing → `python3 .claude/hooks/resume.py start`), say in one line how far things got, continue from that exact step. No record → ask, never guess.
   Newest record on another branch: PC → work in that branch's worktree (record on `claude/…` → fast-forward the topic branch). Cloud → if the session branch has no commits of its own, `git switch -C <session branch> origin/<record branch>` and push the session branch.
2. **During.** When a chunk, question or analysis ends, update the record: papers `papers/<논문>_questions.md` 「진행」, studies `studies/<번호>_<이름>/지금.md`. No commit per chat turn.
   **Stage ends or the user stops** → same call: `python3 .claude/hooks/resume.py save "<what finished, in English>" [files]`. Write last finished step, exact next step, unanswered questions (verbatim), files in use.
3. PC-only files the next step needs (paper PDFs, running jobs): name them and how to get them again. This repo is **public**: no paper full texts.
   Studies not meant for the public go to the private repo `research-private` (`docs/commits.md`).
