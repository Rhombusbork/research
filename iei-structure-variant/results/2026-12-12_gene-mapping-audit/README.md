# 2026-12-12 · IUIS 유전자 → HGNC·UniProt 매핑 점검

## 왜 했나

차별점 실행 가능성 분석을 reviewer가 검토하다가 `data/uniprot_cache.json`에 틀린 매핑이 있는 것을 찾았다(WAS, TAZ, RPSA).

이 캐시를 만든 `fetch_structures.py`는 UniProt 검색 `gene_exact:<기호>`의 첫 결과를 썼다. 그런데 이 검색은 엉뚱한 항목을 첫 결과로 줄 수 있다. 예를 들어 `gene_exact:WAS`를 검색하면 첫 결과가 MT-RNR1(MOTS-c)이다.

## 실행

```bash
cd .worktrees/iei-structure-variant/iei-structure-variant
python3 scripts/audit_gene_mapping.py --outdir results/2026-12-12_gene-mapping-audit --apply
```

**방법**
- HGNC REST에서 `fetch/symbol` → `prev_symbol` → `alias_symbol` 순서로 찾는다.
- 결과가 정확히 1개일 때만 채택한다.
- HGNC의 `uniprot_ids`가 1개면 그것을 정답 UniProt으로 쓴다.
- 조회일: 2026-12-12

**`--apply`가 하는 일**
- `data/uniprot_cache.json`을 HGNC 기준으로 고친다.
- 수정 전 사본은 `uniprot_cache_before.json`에 남긴다.

## 결과 (IUIS 유전자 478개)

| 판정 | 수 | 유전자 |
|---|---|---|
| ok | 458 | IG/TR 유전자군(IGHM, IGKC, TRAC) 포함. UniProt 일치 |
| **WRONG** | **7** | DEF6 (Q01524→Q9H4E7), LIG1 (Q96JA1→P18858), PNP (P01298 PPY→P00491), RPSA (A0A8I5KQE6→P08865), TAZ (Q9GZV5 WWTR1→Q16635 TAFAZZIN), TCF3 (Q9HCS4→P15923), WAS (A0A0C5B5G6 MT-RNR1→P42768) |
| unresolved | 8 | 파서 오류 토큰: AD, DN, GOF, HMOX, IL-1R1, OTUL, PSEN, T178P |
| non_coding | 5 | RMRP, RNU4ATAC, RNU7-1, SNORA31, TERC |

**IUIS 기호 ≠ HGNC 현행 기호 (6개)**
- ADAR1 → ADAR
- POLE1 → POLE
- SKIV2L → SKIC2
- TAZ → TAFAZZIN
- TMEM173 → STING1
- TTC37 → SKIC3

옛 기호로 ClinVar를 조회하면 0건이 나온다.

## 후속 조치

- **잘못 받은 AlphaFold 구조 7개**
  - `data/structures_misassigned/`로 옮겼다(삭제하지 않음).
  - 올바른 accession으로 다시 받았다. 받은 구조는 여전히 457/478개다.
- **`fetch_structures.py`**
  - 더 이상 UniProt을 검색하지 않고, 확정된 캐시만 쓴다.
  - 이름을 검증하는 방식도 시험했지만 쓰지 않았다. PNP는 PPY의 동의어라 여전히 틀린 항목이 잡혔고, WAS는 검색 결과 상위 10개 안에 정답이 없었다.
- **RAG1/RAG2 분석(1단계)**: 매핑이 ok라서 영향이 없다.
- **구조 파일**: 잘못 매핑된 7개 유전자의 구조는 아직 어떤 분석에도 쓰지 않았다.

## 파일

| 파일 | 내용 |
|---|---|
| `gene_mapping.tsv` | IUIS 기호, 해결 경로, HGNC 기호, locus_group, UniProt(HGNC), 캐시값, 판정 |
| `uniprot_cache_before.json` | 수정 전 캐시 |
