# 다음 세션에서 할 일 — iei (IEI 복합체 결합면)

**이 문서만 읽고 시작할 수 있게 쓴 인수인계.** 2026-12-15 갱신(원고 초안 v0.1 뒤). 이전 판은 git 기록에 있다.

```bash
cd /home/neojun6007/research/.worktrees/iei-structure-variant/iei-structure-variant   # 브랜치 study/iei-structure-variant
```

## 어디까지 왔나

검정은 끝났다(S0~S11). 12-15에 **원고화**로 정했고 초안 v0.1을 썼다: [iei_manuscript.md](iei_manuscript.md),
그림 1 `results/2026-12-15_manuscript/fig1_forest.png`. 3단계(예측)는 보류. 결정 근거는 `iei_report.md` 맨 위 절.

## 다음 수

| | 할 일 | 누가 |
|---|---|---|
| 1 | **S10 마무리.** 로컬 분리 실행(`scripts/s10_fetch_range.py` → `s10_long_proteins.py rsa` → `test`)의 결과를 본다. `data/af_fragments/`에 9유전자 조각이 있고 `s10_run_log.txt`가 12-15 이후 시각이면 끝난 것이다. 실패했으면 같은 순서로 다시 돌린다(EBI FTP가 불안정했다). 끝나면 원고 4.3절 "빠진 유전자" 문단과 초록을 9유전자 판 수치로 바꾸고, RULES §4 판정을 적는다 | Claude |
| 2 | **지도 연구자 찾기.** 원고 초안을 들고 연락한다. 저자·소속·투고처는 그 뒤에 정한다 | 사용자 |
| 3 | 투고처가 정해지면 영문화, 투고 규정(단어 수·그림 수·참고문헌 형식)에 맞춰 줄인다. gnomAD v4.1 인용 형식 확인 | Claude |
| 4 | 원고 검토가 필요하면 reviewer 서브에이전트나 "비판해줘"로 요청한다 | 사용자 요청 시 |

S10 실행 명령(분리 실행, 받기 → RSA → 검정):

```bash
P=~/micromamba/envs/bioinfo-py/bin/python; R=results/2026-12-14_s10-long-proteins; S=<임시 폴더>
$P -u scripts/s10_fetch_range.py --outdir data/af_fragments &&
$P -u scripts/s10_long_proteins.py rsa --afdir data/af_fragments \
    --fasta results/2026-12-13_s1-clinvar-panel/uniprot_canonical.fasta \
    --s4 results/2026-12-13_s4-monomer-rsa --s4-out $S/s4aug --outdir $R &&
$P -u scripts/s10_long_proteins.py test --s1 results/2026-12-13_s1-clinvar-panel \
    --s3 results/2026-12-13_s3-residue-interfaces --s4 $S/s4aug --outdir $R
```

## 이 세션에서 하지 말 것

- **1차 검정을 다시 정의해 돌리지 않는다.** H1은 한 번 돌렸고 그 수치가 판정이다. 새 분석은 사후로 표시한다.
- **다른 연구 파일을 건드리지 않는다.** 커밋 전에 `git status`가 `iei-structure-variant/` 아래만 보이는지 확인한다.
- main으로 merge하지 않는다. push는 `study/iei-structure-variant`로만.
- 서브에이전트(Agent/Task)는 훅이 막는다. `web-fetch`만 예외다.

## 다시 돌리는 명령 (전부 절대경로 환경)

```bash
# S3 결합면 (4.5 Å 1차 · 297초) — 원자료 data/pdb_cif, data/pdb_sifts 는 git 제외
~/micromamba/envs/bioinfo-py/bin/python scripts/s3_residue_interfaces.py compute \
    --sel results/2026-12-13_s2-complex-selection --outdir results/2026-12-13_s3-residue-interfaces
# S4 단량체 RSA (72초)
~/micromamba/envs/bioinfo-py/bin/python scripts/s4_monomer_rsa.py \
    --fasta results/2026-12-13_s1-clinvar-panel/uniprot_canonical.fasta \
    --outdir results/2026-12-13_s4-monomer-rsa
# S5 1차 검정 + 대조
~/micromamba/envs/bioinfo-py/bin/python scripts/s5_primary_test.py \
    --s1 results/2026-12-13_s1-clinvar-panel --s3 results/2026-12-13_s3-residue-interfaces \
    --s4 results/2026-12-13_s4-monomer-rsa \
    --rag results/2026-12-12_rag-complex-contacts/residue_contacts.tsv \
    --outdir results/2026-12-13_s5-primary
# S6 민감도 (S-a는 S3를 --cutoff 4.0 / 5.0 으로 먼저 다시 계산해야 한다)
~/micromamba/envs/bioinfo-py/bin/python scripts/s6_sensitivity.py \
    --s5 results/2026-12-13_s5-primary --s1 results/2026-12-13_s1-clinvar-panel \
    --s3 results/2026-12-13_s3-residue-interfaces --s4 results/2026-12-13_s4-monomer-rsa \
    --s3-alt 4.0=results/2026-12-13_s3-residue-interfaces-cutoff40 \
             5.0=results/2026-12-13_s3-residue-interfaces-cutoff50 \
    --outdir results/2026-12-13_s5-primary
```

환경은 공용 micromamba `bioinfo-py`(biotite 2.0.0, statsmodels 0.15.0). 저장소 `.venv`에는 biotite가 없다.
`results/2026-12-13_s5-primary/analysis_residues.tsv`는 git 제외이고 S5 명령이 다시 만든다.
