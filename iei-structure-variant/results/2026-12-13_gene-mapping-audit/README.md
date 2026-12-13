# 2026-12-13 · 매핑 재점검 (S0 파서 보정 후)

`../2026-12-12_gene-mapping-audit/`와 같은 방법(HGNC REST)이다. S0에서 파서 오류 토큰을 보정한 뒤 다시 돌렸다.

```bash
python3 scripts/audit_gene_mapping.py --outdir results/2026-12-13_gene-mapping-audit --apply
```

**결과 (유전자 474개)**
- ok 465
- 신규 4: HMOX1, IL1R1, PSEN1, PSMB4
- 비암호화 5
- 틀린 매핑 0

**구조:** 새 유전자 4개의 AlphaFold 구조를 받아 461/474가 됐다.

**파일:** `gene_mapping.tsv`, `uniprot_cache_before.json`(수정 전 캐시 사본)
