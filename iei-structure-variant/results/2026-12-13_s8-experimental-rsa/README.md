# 2026-12-13 · 실험 구조 단독 사슬 RSA (사후 검증) — 런 카드

목적: 1차 검정의 노출 층화가 **AlphaFold 단량체** RSA였다. 설계 7절 3번의 한계(복합체에서 묻히는 잔기를
노출로 센다)가 R6("결합면 효과는 노출 잔기에만 있다", OR 비 1.524 [1.175–1.976], p 0.0015)을 정의상
만들어 냈는지 본다. **복합체 RSA로 층화하지 않는다** — 결합면 잔기가 정의상 묻힘 층으로 밀려 순환이 된다.

## 실행

```bash
cd .worktrees/iei-structure-variant/iei-structure-variant
nohup ~/micromamba/envs/bioinfo-py/bin/python -u scripts/s8_experimental_rsa.py \
    --sel results/2026-12-13_s2-complex-selection \
    --outdir results/2026-12-13_s8-experimental-rsa \
    > results/2026-12-13_s8-experimental-rsa/run.log 2>&1 &
```

| | |
|---|---|
| 산출 | `experimental_rsa.tsv` (gene, uniprot, pos, n_obs, rsa_isolated_median, rsa_complex_median, rsa_drop_median), `entry_log.tsv` |
| 로그 | `run.log` (200항목마다 1줄, 누적 초) |
| 진행 확인 | `pgrep -af s8_experimental_rsa` · `tail -n 3 results/2026-12-13_s8-experimental-rsa/run.log` |
| 소요 | 3,310항목. 정상 속도 약 35분. 노트북 절전 구간에서 10배 느려짐 |
| 입력 | `data/pdb_cif/`, `data/pdb_sifts/` (git 제외, S3가 받아 둔 것), `results/2026-12-13_s2-complex-selection/` |

## 이 실행의 결함 (다음에 고칠 것)

**재개 안전하지 않다.** 결과를 메모리에 모아 끝에 한 번 쓴다. 중간에 죽으면 처음부터다
(`docs/analysis.md` "Detached runs" 4번 위반). 고치려면 항목별 결과를 바로 TSV에 덧붙이고,
시작할 때 이미 처리한 `entry` 목록을 읽어 건너뛰어야 한다. 이번에는 돌리는 중에 규칙이 생겨서 그대로 두었다.

## 끝난 뒤 할 일

```bash
~/micromamba/envs/bioinfo-py/bin/python scripts/s6_sensitivity.py \
    --s5 results/2026-12-13_s5-primary --s1 results/2026-12-13_s1-clinvar-panel \
    --s3 results/2026-12-13_s3-residue-interfaces --s4 results/2026-12-13_s4-monomer-rsa \
    --exp-rsa results/2026-12-13_s8-experimental-rsa \
    --outdir results/2026-12-13_s5-primary
```

`s6_sensitivity.py`의 **S-h**가 실험 RSA로 층화해 H1과 R6을 다시 계산하고, AF RSA와의 분류 일치율·
Spearman 상관, 복합체화로 가려지는 정도를 함께 낸다. 같은 모집단에서 AF RSA를 쓴 값도 내서
**모집단이 줄어든 효과와 RSA가 바뀐 효과를 분리**한다.

**판정 분기** (결론 확정에 그대로 쓴다):
- R6이 유지되면 → 중심 주장은 사전 등록된 B("맞춰도 사라지지 않는다"), 사후 A를 "결합면 효과는 노출
  잔기에 한정되며 실험 구조 RSA로도 재현된다"로 붙인다.
- R6이 사라지면 → A를 버리고, "노출 층 한정 효과는 AF 단량체 RSA의 산물이었다"를 한계에 적는다.
