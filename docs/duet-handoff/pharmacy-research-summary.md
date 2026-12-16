# Handoff — pharmacy research summary + precision-oncology kit

Written 2026-12-16 by the local tab that did this work (branch `study/free-topics`). A cloud session with no local context should be able to continue from this file alone.

## 1. Goal (user's words) and "done"

The tab started as one task and grew into a second:

- **A. Research journal.** "내가 약학연구 그동안 한 것들을 정리해야 해. … 연구일지 형식을 이 채팅에 보여주고, 내가 무엇들을 채울 지 이야기해볼게."
- **B. Precision-oncology field kit** (grew out of A, from the two review papers a professor gave the user):
  "여기 있는 툴들 다 특정 폴더에 모아놓고 체계화해놓고 내가 이용할 수 있어?" → "아예 정밀종양유전학 폴더 하나 만들어줘 봐." →
  "사례 더 많이 찾아줘. … 사례는 많이 참고할 수록 좋지." → "다른 세션에서 1. 수집 지속. 2. 다른 분야 탐색" →
  scope fix: "다른 분야 탐색은 … 정밀종양학처럼 소프트웨어 도구들을 현실 생물학에 접목해 측정하는 분야만 좁게 봐주길 바랐음." →
  "한 세션에서는 이 분야 자체를 매우 깊이있게 이해하고자 함 마치 … 정련 학습법".

**Done means**
- A: one journal file in the repo with an entry for every past project (§2 list), user-only fields marked and filled by the user.
- B: already split into three follow-up sessions with paste-ready prompts (`resources/precision-oncology/next-sessions.md`). This tab's part of B is finished.

**Stop condition**: A is done when every entry exists and the remaining blanks are only user-only fields (§3 step 6). Do not invent answers for those fields; stop and ask.

## 2. State now

### Finished (B — all under `resources/precision-oncology/`, hub link `_hub/precision-oncology`)
| File | Content |
|---|---|
| `README.md` | Entry page, file table, usage |
| `tools-explainer.md` | Intuitive explainer: §0 big picture, §0.5 measurement (signals, file formats, how Illumina Q scores come from a PhiX-calibrated table), §1–13 each stage with one running example (lung-cancer patient A), full chain at the end |
| `tools-catalog.md` | Every tool in Wolde et al. 2025 (*MedComm* 6:e70243) by stage, type, runs-on-this-laptop flag, link; 118 links checked 2026-12-16 |
| `requirements-and-costs.md` | Memory of STAR/GATK/DeepVariant/AlphaFold 3; prices of web services, DBs, paid platforms (footnoted) |
| `compute-options.md` | Laptop limits, WSL memory config, free compute (Galaxy, Kaggle, Azure for Students, GCP trial), renting 64 GB (AWS r7i.2xlarge ~$0.53/h on-demand, ~$0.20 spot), eGPU vs GPU rental break-even (~2,900 h), what lack of GPU blocks |
| `environment.yml` | micromamba env `precision-oncology` (CLI + R/Bioconductor). Installed locally and verified |
| `cases.md` | 41 analysis-only papers: §1 public data only 18, §2 mixed 9, §3 institution's own data now public 5, §4 paid/application 9. Citations PubMed-verified; 17 data-availability statements read from PMC full text |
| `tool-usage.md` | Tool-name counts over 27 case full texts (Cox 22, TCGA 21, Wilcoxon 19, KM 16, FDR 15, logistic 12, xCell 10 …; preprocessing tools ≤2) |
| `scripts/pm.py`, `scripts/da.py`, `scripts/tools_count.py`, `scripts/titles.txt` | PubMed lookup, PMC data-availability extraction, tool counting |
| `next-sessions.md` | Paste-ready prompts: session 1 case collection, session 2 narrow field search, session 3 refinement-style deep study |

Other files touched: `field-scoring-plan.md` §10 (deep-dive procedure, 9 steps), `CLAUDE.md` topic row (routes to the kit), `_hub/bioinformatics` → `bioinformatics/` (the two review-paper summaries from 2026-10-12).

### Half-done (A — nothing saved in the repo yet; it lived only in chat)
- Journal **template** agreed in chat (copy below).
- **Timeline** reconstructed from git + Google Drive:
  | When | What | Source |
  |---|---|---|
  | 2026-07-26 ~ 08-14 | LISS panel project (Kaggle): religion change 2023→2024 vs happiness | Google Drive doc `project1(temp)` |
  | 2026-08-22 | Logistic-regression replication curriculum (Brown et al. 2022) — unknown if carried out | Drive doc `Logistic project 1` |
  | 2026-08-22 ~ 23 | `birthwt` R practice | Drive doc `Statistics basics project` |
  | 2026-10-12 | Korean summaries of the professor's two review papers (other computer, author `RhombusCompany`) | `bioinformatics/01_…`, `02_…` |
  | 2026-10-18 ~ 19 | Pharmacometrics 1-hour core study | `pharmacometrics_1h/` |
  | 2026-11-30 | AI-genomics tool survey rounds 1–9 | git log 2026-11-30 |
  | 2026-12-04 → | Evidence-tagged research workflow; 10 studies | `studies-status.md` |
  | 2026-12-16 | Precision-oncology kit | `resources/precision-oncology/` |
- **LISS entry draft** (from the Drive doc; user said reconstructing from memory is fine):
  question = does a change in religious affiliation 2023→2024 change happiness; data = LISS panel waves 2023/2024, religion item `cr23p143`; IDs `nomem_encr` matched across years by birth year `gebjaar`;
  result = only the "don't know → no" group dropped significantly in happiness; "yes→no" and "no→yes" ≈ whole-population change (Δ −0.04); user's lesson (verbatim): "Gathering and cleaning the data for our question is the hardest part."
  **Missing**: group sizes, happiness item and scale, which test, the plots (user insists a report with graphs exists — not found in Drive 07-20~08-25), why the topic was chosen.

Template:
```markdown
# 연구일지: <약칭>
## 개요 카드
- 연구 질문:
- 시작일 / 종료일:
- 상태: 진행 / 고정 / 보류 / 폐기
- 계기 (왜 시작했나):          ← user only
- 내 역할 / Claude 역할:       ← user only
- 최종 결론 (한 줄):
- 산출물: (파일 경로)
## 기록
### YYYY-MM-DD
- 한 일:
- 결과: (숫자·파일)
- 결정과 이유:
- 막힌 것:
- 배운 것 (내 말로):           ← user only
- 다음 수:
```

## 3. Next steps (each one /loop iteration)

1. Create `research-journal.md` at repo top level (spans studies → top level per `docs/placement.md`) and link it as `_hub/00_common/research-journal.md`. Put the template at the top. Commit.
2. Add the pre-repo entries (LISS, logistic curriculum, birthwt) from §2, marking every missing fact `⚠️ 확인 필요`. Commit.
3. Add the 2026-10-12 review-paper entry and the 2026-10-18~19 pharmacometrics entry from `bioinformatics/` and `pharmacometrics_1h/` + git log. Commit.
4. Add the 2026-11-30 tool-survey entry (`resources/ai-genomics-tools/`, git log). Commit.
5. Add one entry per study in `studies-status.md` (10 studies; killed ones get one line each from `_archive/README.md`). Numbers only from the study reports. Commit.
6. Make a list of the user-only blanks (계기, 역할, 배운 것, professor's reaction to the 10-12 summaries, LISS details) and ask the user. Stop.

B follow-ups are not this tab's job: they are sessions 1–3 in `resources/precision-oncology/next-sessions.md`.

## 4. Decisions already made (do not re-decide)

- **Evidence tags** on every evaluative sentence ([근거]/[추론]/[모름]); no novelty claims without a logged search (repo `CLAUDE.md`).
- **Explaining**: list the terms first, let the user mark unknowns, else assume all unknown; build bottom-up; conclusion last (`background-knowledge-method.md` §0). The user knows neither pharmacology nor statistics basics (AUC, CYP, star allele, TDM confirmed unknown). Never infer knowledge from their major.
- **Learning order** (user agreed): concept by concept, each anchored in one real paper; tools as one table line per concept; a 10-minute look at the whole chain first; reproduce one whole paper at the end.
- **Steps 1–6 of the review (raw-data processing) = understand the concepts only**; steps 7–12 (analysis, validation, databases) are where the user's research happens — case papers start from processed public data (`tool-usage.md`).
- **Field search scope**: only "software tools applied to real biological measurement data"; not the broad 30-field scoring.
- **No summed scores** across axes; compare per column.
- **Citations**: never from memory; verify via PubMed/PMC (`scripts/`).
- **Compute**: prefer free (Galaxy → Kaggle → Azure for Students) → AWS spot → GPU rental; do not buy an eGPU yet.
- **Folder/file names English**, body Korean (`docs/placement.md`). Chat links written as `research/<path under _hub>`.
- **Chat style**: Korean 존댓말 (해요체), short; results first, but explanations build up to the conclusion.

## 5. Inputs outside the repo

| Input | What the cloud session must do |
|---|---|
| Google Drive docs `project1(temp)` (id `1SxzHHhiydNJ5mlm_0fNZsvj_F8VcYh_KAIHJhJl_GlA`), `Logistic project 1`, `Statistics basics project` | Use the summaries in §2. If a Drive connector is available, `project1(temp)` tab 3 may hold the pasted graphs (text reader can't see images) |
| Kaggle notebook `neojun6007/project1-exploration` (private) | Cannot be read. User must download the `.ipynb` and add it, or describe the plots |
| micromamba env `precision-oncology` (local) | Recreate with `micromamba create -f resources/precision-oncology/environment.yml` if needed; not needed for steps 1–6 |
| `C:\Users\user\.wslconfig` (memory=12GB, created, not yet applied) | Local only; ignore |
| `~/study/system/method/1_정련.md` (refinement method) | Only session 3 needs it: source shown verbatim → summary v1 → user polishes → "확정" → save to `refined/` |
| `~/.claude/.../memory/` (user prefs) | Covered by §4 |
| `~/personal_assistant/docs/token_saving.md`, local hooks (block commands >120 s; check chat links exist) | Keep commands short; launch long jobs detached and report the path |

## 6. Commit rule

`git add` only the files you created or changed for the step; one commit per step; push. End messages with `Co-Authored-By: Claude Opus 5.5 <noreply@anthropic.com>`. Push is automatic (`docs/commits.md`); never merge.
