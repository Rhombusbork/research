# Handoff — 130-paper evaluation

Written 2026-12-16 by the case-collection tab from the repo state (no local tab owns this task yet). Branch `study/free-topics`.
Read first: `CLAUDE.md`, then `paper-100-plan.md` **in full** — it is the method and overrides anything here.

## Goal (plan's words)
> 논문 130편을 한 편씩 정해진 분량으로 뜯어 평가서를 만드는 것 … 그중 10편은 사용자가 고른다. Claude는 고르지 않는다.

**Stop condition (user, 2026-12-16: "130편 다 볼 때까지")**: all 130 rows in `resources/paper-100/papers.tsv` with notes, plus the three end tasks of plan §7 (error table, M ranking, conclusions cut).
Do not stop earlier for any reason except a step that needs the user (the 10-paper shortlist — leave `shortlist.md` for the user).

## State now (2026-12-16)
- Plan is at revision 3 (130 = 110 selected in bundles A·B·C1·C2·C5·D·E·F·G·I + 20 controls H·R; plan §4-2).
- `resources/paper-100/`: `papers.tsv` header only, `excluded.tsv` header only, `notes/` and `interim/` empty, `sourcing.md` table empty ("아직 실행 전"), `predictions.md` 35 lines (check it is complete before reading starts — plan §6).
- Nothing has been read or selected yet.

## Next steps (one per /loop iteration)
1. **Selection, code-first** (plan §4, §8): for each bundle, run the search/enumeration exactly as §4 specifies, write query, date, population count, seed and picks to `sourcing.md`, dropped ones to `excluded.tsv`. One bundle per iteration. Bibliographic/abstract collection by script into files; Claude fills judgment columns only.
2. When all 130 are fixed (plan: "130편 목록을 전부 확정한 뒤에 읽기 시작한다"): freeze `predictions.md` (record the date in its history).
3. **One paper per iteration** (plan §5): 13 columns in `papers.tsv`, note `notes/P###.md` ≤ 40 lines, ≤ 3 external calls per paper, commit after each paper.
4. Every 10 papers: `interim/0NN.md` one page.
5. After P130: plan §7 end tasks ① ② ③. Update `resources/paper-100/README.md`. Stop and tell the user the shortlist is theirs to pick.

## Rules (the cloud session has no ~/.claude)
- Documents in Korean; chat in Korean, short, no filler. Evidence tags per `CLAUDE.md`. Never write journal/year from memory — verify via PubMed/Crossref.
- No confirmation questions; record defaults. Resume = next row after the last line of `papers.tsv` (plan §8).
- Commit after each paper/bundle: `git pull --rebase`, `git add` only `paper-100-plan.md` (if revised) and `resources/paper-100/**`, English message, `git push`. Other tasks share the branch — never `git add -A`.
- Network: PubMed E-utilities, Crossref, PMC, publisher pages as the plan needs.
