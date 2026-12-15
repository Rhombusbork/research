# pgx-audit — 약물유전자 "답지" 감사 (종료, 2026-12-12)

착수 2026-12-11, 9회차까지. 브랜치 `study/pgx-answer-key-audit`.

## 왜 죽었나

1. **논지 선점.** Hajto 외, *Pharmacogenomics J*, 2026 (PMID 41803106, PMC12971486,
   `10.1038/s41397-026-00399-0`). 정답지 세 층(PharmVar 기능 · CYP2C9/CYP2C19 측정 · UK Biobank 엑솜 20만)으로
   예측기 10종을 평가하고, 이 감사가 지적하려던 **순환 구조까지 설계로 막았다**. 공저자에 Fowler·Boyle.
2. **후보 전멸.** A~G 7개가 선점(Altman 원고, Geck 2026, Geck 2023) 또는 자료 부재(DPYD: MaveDB score set 0건)로 닫혔다.
3. 감사가 겨눈 결함 대부분을 **CPIC가 먼저 출판했다** (AJHG 2025-10, Clin Pharmacol Ther 2026-08).

## 살아남은 것 — 다른 연구가 쓰는 자산

| 자산 | 어디 | 누가 쓰나 |
|---|---|---|
| `prior-art-first.md` 선행연구 조회 절차 (4축) | 저장소 루트 · `_hub/00_common/` | 모든 새 주제. **이 저장소의 표준 절차가 됐다** |
| `evidence_query.py` + `ledger.tsv` 조회 원장 | `.worktrees/pgx-answer-key-audit/studies/00_debates/work/scripts/` | 후보 선별 전체 |
| 후보 선별 2회차 (`next-study-candidates.md`) | `_hub/00_common/` → 같은 워크트리 `00_debates` | cpic-drift가 여기서 나왔다 |
| E2 라벨 지연 관문 판정 (`label-lag-gate.md`) | `_hub/00_common/` | 같은 후보 재발 방지 |
| CPIC 과거판 전체 공개 발견 | 위 선별 문서 | **cpic-drift 연구의 출발점** |

→ **워크트리 `.worktrees/pgx-answer-key-audit/`는 지우지 않는다.** `_hub/00_common/`의 링크 둘이 그 안을 가리킨다.
연구는 끝났지만 그 안의 `studies/00_debates/`는 지금도 주제 선별 공간이다.

## 치웠던 `_hub` 입구 (2026-12-15 제거, 복구하려면 이 표대로)

모두 `.worktrees/pgx-answer-key-audit/studies/00_debates/work/` 아래를 가리키던 심링크 11개다.

| 치운 이름 | 가리키던 곳 (work/ 이하) |
|---|---|
| `pgx-audit_report.md` | `results/2026-12-11_mave-vep-benchmark/pgx-audit_report.md` |
| `pgx-audit_explainer.md` | `results/2026-12-11_mave-vep-benchmark/pgx-audit_explainer.md` |
| `pgx-audit_verdict.md` | `results/2026-12-11_mave-vep-benchmark/README.md` |
| `pgx-audit_research-options.md` | `results/2026-12-11_mave-vep-benchmark/research-options.md` |
| `pgx-audit_findings-manual.md` | `results/2026-12-11_mave-vep-benchmark/findings_manual.md` |
| `pgx-audit_ground-truth-sources.md` | `results/2026-12-11_ground-truth-sources/README.md` |
| `pgx-audit_closure.md` | `results/2026-12-11_dpyd-survey/README.md` |
| `pgx-audit_g6pd-cpic-overlap.md` | `results/2026-12-11_g6pd-cpic-overlap/README.md` |
| `pgx-audit_pharmvar-vs-cpic.md` | `results/2026-12-12_pharmvar-vs-cpic/README.md` |
| `pgx-audit_fig_g6pd-class-vs-mave.png` | `figs/g6pd_cpic_class_vs_mave.png` |
| `pgx-audit_paper_Cung2025_PGx재해석.pdf` | `results/2026-12-12_next-candidates/papers/Cung2025_PGx표현형재해석_PMID40109143.pdf` |
