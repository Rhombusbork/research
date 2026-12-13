# Commits, branches, push

Moved from CLAUDE.md (2026-12-13). Commit messages in English.

1. **When.** Claude commits on its own at the end of each meaningful unit: one research round, one analysis, a doc edit that changes a conclusion/verdict.
   Work taking 30+ minutes gets an intermediate commit too.
2. **Branches.** One per topic (`study/<주제>`). Never commit directly to main or mix into another topic's branch.
   With two or more topics running at once, split folders with `git worktree add .worktrees/<이름> study/<주제>`.
   Before committing, check `git status` shows **only that study's files**. Other studies' files mixed in means the place is wrong.
3. **One commit = one unit.** That unit's docs, code and raw data in the same commit.
4. **Message.** First line: what was finished, short, in English. If a verdict changed, one or two lines in the body.
5. **Never commit**: tokens, API keys, passwords (e.g. OpenGWAS JWT), downloaded paper full texts, large data. Scan for secrets before committing.
6. **Claude pushes on its own. Never merge into main** (user, 2026-12-13).
   Push to the same branch after committing. **A study finishes inside its own branch** — no merge to main.
   Merges between branches only when the user asks. Other hard-to-undo actions (deleting files/data, publishing to external services, paid services) still need asking first.
7. Announce every commit in one line (branch, what was committed).
