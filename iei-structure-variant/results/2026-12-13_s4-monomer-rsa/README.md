# 2026-12-13 · 2단계 S4: AlphaFold 단량체 RSA·pLDDT

규칙: [iei_stage2-design.md](../../iei_stage2-design.md) 3절 "노출도" — AlphaFold 단량체 RSA, 기준 0.25로 묻힘/노출을 나눈다.
구조 특징 계산은 1단계 `map_variants_structure.py`의 `residues`·`sasa_rel`을 그대로 가져와 쓴다(정의를 두 번 적지 않기 위해).

```bash
~/micromamba/envs/bioinfo-py/bin/python scripts/s4_monomer_rsa.py \
    --fasta results/2026-12-13_s1-clinvar-panel/uniprot_canonical.fasta \
    --outdir results/2026-12-13_s4-monomer-rsa
```

입력은 1단계에서 받아 둔 `data/structures/`(461파일, 185 MB)다. 실행 72초.

## 결과 (스크립트 출력)

| 항목 | 수 |
|---|---|
| 구조 파일 | 461 |
| 사용 | 458유전자 · 290,816잔기 |
| 묻힘 (RSA < 0.25) | 100,551 (0.346) |
| 제외 (아래 규칙) | 3 |
| 정준 서열을 다 덮지 못한 유전자 | 2 (VPS13B 0.100, LYST 0.399 — AF 단편 모델) |

## 처음 실행에서 찾은 결함 두 개 (고치고 다시 돌렸다)

**1. 유전자 이름이 IUIS 기호여서 결합에서 조용히 빠졌다.** 구조 파일명은 `ADAR1`, `POLE1`, `SKIV2L`,
`TAZ`, `TMEM173`, `TTC37`인데 S1·S3는 HGNC 기호(`ADAR`, `POLE`, `SKIC2`, `TAFAZZIN`, `STING1`, `SKIC3`)를 쓴다.
접근번호(UniProt)로 `gene_mapping.tsv`를 찾아 HGNC 기호로 바꿔 내보내도록 고쳤다. 유전자 6개가 돌아왔고,
그중 5개는 S3 구조 영역과 S1 ClinVar 잔기를 모두 가진다.

**2. 아이소폼이 다른 AF 모델에서 "우연히 아미노산이 맞은" 잔기가 남았다.** 모델 잔기의 아미노산을 같은 위치의
UniProt 정준 서열과 맞춰 보면 일치율이 ERCC6L2 0.074, NBEAL2 0.471, CHD7 0.628이다. 일치하는 잔기만 남기면
20분의 1 확률로 우연히 맞은 잔기가 섞인다(ERCC6L2는 1,550개 중 115개가 그렇게 남았다).

→ **제외 규칙 (2026-12-13, H1 결과를 보기 전에 정함):** 일치율 < 0.95인 유전자는 통째로 뺀다. 문턱 0.95는
S1의 전사체 오프셋 규칙과 같은 값이다. 제외: **ERCC6L2, NBEAL2, CHD7.** 단편 모델(일치율은 높고 coverage만
낮은 LYST·VPS13B)은 덮은 부분을 쓴다.

## 한계

구조 영역 R에 있으나 AF RSA가 없어 분석에서 빠지는 유전자 9개: `ATM BRCA2 ERCC6L2 FAT4 KMT2A KMT2D LRBA PRKDC RANBP2`
(잔기 10,590). 대부분 2,700 aa를 넘어 AF DB가 단일 PDB를 주지 않는 단백질이다. 설계가 S4를 "이미 받은 구조"로
한정했으므로 범위를 넓히지 않고 한계로 남긴다.

## 파일

| 파일 | 내용 |
|---|---|
| `monomer_residues.tsv` | 유전자·UniProt 위치별 aa, pLDDT, RSA, 묻힘 여부 |
| `gene_log.tsv` | 유전자별 상태, 모델 잔기 수, 사용 잔기 수, coverage, 정준 서열 일치율 |
