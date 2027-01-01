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
   *Carve-out (2026-12-15): `.github/workflows/snapshot.yml` sits on main as well, because GitHub fires `schedule:` only
   from the default branch. main carries that one file and no research content; the work and its commits stay on
   `study/free-topics`. Revert by deleting that file from main — the weekly run stops, nothing else breaks.*
   Push to the same branch after committing. **A study finishes inside its own branch** — no merge to main.
   Merges between branches only when the user asks. Other hard-to-undo actions (deleting files/data, publishing to external services, paid services) still need asking first.
7. Announce every commit in one line (branch, what was committed).
8. **Concurrent sessions: never commit a worktree's whole index.** Each worktree has its own index, and
   another session may have files staged there right now. A commit that sweeps them up lands someone
   else's work under your message. So:
   - Stage and commit **in one step, with explicit paths**: `git commit -- <paths>` (or `git add <paths> && git commit -- <paths>`).
     Never `git add -A` + bare `git commit` in a worktree you are not the only session in.
   - A cross-branch sync (e.g. propagating these rule docs to every study branch) commits **only the
     files it is syncing, by path**, in every worktree it touches.
   - Before committing, `git log --oneline -1` and confirm HEAD is where you last left it. If it moved,
     another session committed; check whether your staged files went into its commit.
   - If this already happened and the bad commit is pushed, leave it (no history rewrite) and say so in
     your own commit message.
   *(2026-12-13: a rule-doc sync session committed on `study/iei-structure-variant` while the IEI session had
   two files staged; commit `602fa60` carries those two files under a "Sync rule docs" message.)*
9. **Private studies** (user, 2027-01-01): work the user would not show in public (personal criteria, undecided topics) goes to the private repo `Rhombusbork/research-private`,
   remote `private`, whole branch: `git push -u private study/<주제>`. Never push such a branch to `origin`. Now there: `study/field-pick`.
