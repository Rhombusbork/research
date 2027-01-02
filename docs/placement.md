# Folders and file placement

Moved from CLAUDE.md (2026-12-13).

```
.worktrees/<branch>/       one ongoing study. All of that study's commits happen here
resources/<topic>/         raw research material, scripts, summaries (roundN/, scripts/)
studies/<번호>_<이름>/      study work (work/: code, results)
_hub/                      the only window the user sees. Outputs + links
_hub/00_common/              links to records spanning two or more studies (old links archived 2026-12-29 in _archive/hub_00_common/; recreate only when needed)
```

The top-level checkout (`study/free-topics`) holds **only the hub and shared docs**. Study work happens inside worktrees.
Status: `git worktree list`; layout: [_archive/hub_00_common/README.md](../_archive/hub_00_common/README.md).

## Where a file goes — decide in this order, don't ask

| The file is | Place | `_hub` link |
|---|---|---|
| used by **one** study only | its rule place inside `.worktrees/<that study>/` | under that study's folder |
| spans **two or more** studies | top level | `_hub/00_common/` |
| environment/resource info | top level (next to `connections.md`) | `_hub/00_common/` |
| archive only | `reading/` or another archive folder | no link |
| temporary/intermediate | scratchpad | not in the repo |

- **New top-level files only for rows 2 and 3.** If no place comes to mind, it hasn't been classified.
- Filenames must **show the content**. Don't keep source names (`psp20124a.pdf`, `jhi_20250003.pdf`).
  Exception: raw data a reproduction script fetches by that name — then explain it in the folder README.
- When finishing, check for broken links with `find _hub -xtype l`.

## Standard docs per study — fixed names

Filename format: **`<연구약칭>_<문서종류>.md`**, all English (lowercase, hyphens between words). Body in Korean. Only `README.md` has no prefix.
- Folder names are English too: `_hub/<study branch slug>/`, `_hub/00_common/`, subfolders (`other-gene-survey/`). Only raw data filenames (`data/`) are exempt.

Study abbreviations: `cyp2d6` (CYP2D6 활성체계), `iei` (IEI 구조기반 변이해석), `pgx-audit` (약물유전자 답지감사),
`cpic-drift` (CPIC 답지 버전 드리프트, started 2026-12-13), `prior-research` (선행연구 탐색, started 2026-12-13), `field-pick` (분야 고르기 100편, started 2026-12-25), `kr-label` (국내 허가사항 이상반응 신호, started 2026-12-29; reading stage lives in `papers/`; preparation since 2027-01-01 in branch `study/kr-label`, `studies/08_kr-label/`), `pgx-reporting` (PK 문헌 유전형 보고 재사용성, hub entry added 2026-12-15). A new study picks its abbreviation at the start and adds it to this line.

| Doc type | Content | Update |
|---|---|---|
| `_report` | concise report: current verdict, result numbers, next steps. Newest on top | whenever analysis/verdict changes |
| `_explainer` | intuitive explanation readable without background; same content as report, explained | together when the report's conclusion changes |
| `_todo` | only things the user must do; only when there are any | any time |
| `_<topic>_discussion` → `_<topic>` | under discussion → confirmed only (`docs/proposals.md`) | discussion doc as the talk moves; the other on the user's confirmation |
| others | `_setup`, `_cross-audit`, `_verdict` … readable English | — |

- A new study creates `<약칭>_report.md` and `<약칭>_explainer.md` from the start. Never Korean names, number prefixes (01_…) or unprefixed names.
- Dates only in result folder names (`<날짜>_<주제>/`).
- If the actual file is in a result folder, name the `_hub` link in the same format.

Earlier learning-mode outputs are archive only (never edited): `bioinformatics/`, `_archive/pharmacometrics_1h/`, `principles/`, `templates/`, `reading/`.
