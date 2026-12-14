# S11 실행 카드

로컬에서 돈다(원자료 `data/pdb_cif` 1.3 GB·`data/pdb_sifts`는 git 제외). 약 8분.

```bash
cd /home/neojun6007/research/.worktrees/iei-structure-variant/iei-structure-variant
PY=~/micromamba/envs/bioinfo-py/bin/python R=results/2026-12-14_s11-intramolecular
nohup sh -c "$PY -u scripts/s11_intramolecular.py compute --outdir $R && $PY -u scripts/s11_intramolecular.py test --outdir $R" > $R/s11_pipeline.log 2>&1 &
```

- 입력: `uniprot_domains.tsv`(이미 받음), S2 선택, S5 `analysis_residues.tsv`(git 제외, 로컬에 있음)
- 산출: `intra_contacts.tsv`, `entry_log.tsv`, `strata_*.tsv`, `s11_results.json`, `s11_run_log.txt`
- 확인: `tail -3 $R/s11_pipeline.log` — 마지막 줄이 `[검사] H1 재현`이고 OR 1.391이면 끝
- 재개: 중간 저장 없음. 실패하면 같은 명령을 다시 돌린다(멱등)
