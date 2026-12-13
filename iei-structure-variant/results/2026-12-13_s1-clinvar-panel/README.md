# 2026-12-13 · 2단계 S1: IEI 패널 ClinVar 미스센스 정밀 수집 + S0-c 재판정

## 판정: H2는 미리 정한 기준을 형식상 통과했지만 기준선 근처라 불안정하다 → 탐색적 분석으로 낮춘다. H1은 계속한다

S0-c 재판정은 S1 규칙(커밋 `94ab3aa`, ClinVar 파일을 받기 전에 고정)과 전사체 번호 보정(설계 변경 기록, H1 전)을 적용한 패널로 했다. 기준은 GOF·LOF 각각 ≥ 100잔기, ≥ 10유전자다.

**판정이 선택에 따라 갈린다** (모든 행은 스크립트 출력이거나 검토자 재현값이다)

| 조건 | GOF 잔기 (유전자) | 판정 |
|---|---|---|
| 첫 실행 (TGFBR 행 분리 결함 남음, 번호 보정 없음) | 108 (14) | 통과 |
| TGFBR 보정, 번호 보정 없음 | 97 (13) | 미달 |
| **TGFBR 보정 + 전사체 번호 보정 (현재, 설계대로)** | **115 (15)** | **통과** |
| 위 조건에서 PSEN1 제외 | 86 (14) | 미달 |

- LOF는 모든 조건에서 통과한다(현재 548잔기, 103유전자).
- **PSEN1:** IEI 맥락으로 분류된 GOF 레코드 32건 전부에 알츠하이머/치매가 함께 달려 있다 [근거: 스크립트 출력]. GLOF GOF 표기가 어느 질환 맥락에서 붙었는지는 [모름]이다. 다만 알츠하이머 맥락일 가능성이 높다 [추론].
- **결정:** 사후 근거로 H2를 중지하면 사전 기준을 어기게 된다. 그렇다고 기준선에 걸린 통과를 확증 검정으로 쓰지도 않는다.
  - H2를 **탐색적 분석**으로 낮춘다.
  - PSEN1을 넣은 결과와 뺀 결과를 둘 다 보고하고, 두 결과가 같은 방향일 때만 해석한다.
  - 이 결정은 설계 변경 기록에 남겼다.

**순서에 대한 기록**
- 규칙 고정 커밋 11:43:40 → ClinVar 다운로드 완료 11:45 → 첫 실행(108) → TGFBR 보정 → 97 → 검토 → 전사체 번호 보정 → 115 [근거: git log, 파일 시각].
- TGFBR 결함은 S1을 돌리기 전에 S0 README에 미룬 결함으로 적어 두었다. 같은 원문 행을 쓰는 SMAD3도 검토 지적을 받아 함께 고쳤다.
- 전사체 번호 보정은 S1 첫 실행 뒤 H1을 대비해 설계에 넣은 것이다.

## 수집 결과 (H1 입력)

- **원자료:** ClinVar `variant_summary.txt.gz`, Last-Modified 2026-12-09 03:04:57 GMT, SHA-256 `317873b4521a42fe…` (전체 값은 `clinvar_source.json`)
- **단계별 수:**
  - 전체 9,357,555행 → GRCh38·SNV·IEI 단일유전자 421,608행
  - 그중 미스센스 214,330행
  - P/LP 5,514, B/LB 9,242 (그 밖은 제외)
- **전사체 단위 번호 보정** (`transcript_offsets.tsv`)
  - 전사체 482개 중 13개에 오프셋을 적용했다. 예: NLRP3 NM_001243133.2 +2 (74/74), NOD2 NM_001370466.1 +27 (51/51), G6PD −30, POLA1 −6, ERCC6L2 +11, IL17RC +71 등
  - 33개 전사체(레코드 807)는 단일 오프셋으로 95%를 설명하지 못해 제외했다. KMT2A 127/190, KDM6A 65/84, FAT4 52/83, RTEL1 66/73 등이다. 내부 엑손 차이로 보이며 [추론], 서열 정렬이 필요하다.
  - 보정 후 WT 일치 13,947, 불일치 2(제외)
- **잔기 단위:**
  - 병원성 잔기 3,769 (326유전자)
  - 양성만 있는 잔기 8,125 (428유전자)
  - 병원성 잔기 10개 이상인 유전자: 80
  - 병원성 잔기 중 리뷰 별 ≥ 1: 3,188, ≥ 2: 1,602 (민감도 S-b용)
  - 병원성 잔기 중 IEI 맥락: 1,763. 절반 이상이 IEI 맥락이 아니다(CFTR, PTEN, G6PD, TP53, BRCA1 등). 그래서 H1은 "IUIS 유전자의 병원성 변이"로 해석하고, IEI 맥락만 쓴 민감도(S-f)를 함께 본다.
- **IEI 맥락 (규칙 2):** 병원성 레코드 5,302 중 OMIM 일치 1,423, 키워드 837, 해당 없음 3,042
- **GLOF 결합 (유전체 좌표):** 병원성 레코드 중 1,736/5,302가 일치. 표기는 LOF 1,437, GOF 299
- **규칙상 빠진 것:** 다유전자 레코드, "Likely pathogenic, low penetrance"나 "Pathogenic; drug response" 같은 변형 표기 [근거: 검토 집계]

## H1 전에 남은 것

- 제외된 33개 전사체(레코드 807)는 서열 정렬로 번호를 옮겨야 되살릴 수 있다. 그중 KMT2A, KDM6A, FAT4는 대부분 양성 잔기 쪽에 영향을 준다 [추론].
- 같은 S1 단계에서 제외되는 레코드는 위 수로 고정하고 H1에 들어간다.

## 실행

```bash
cd .worktrees/iei-structure-variant/iei-structure-variant
python3 scripts/parse_iuis_pdf.py data/iuis_2024_fulltext.txt data/iuis_2024_genes.csv
~/micromamba/envs/bioinfo-py/bin/python scripts/s0_mechanism_labels.py --outdir results/2026-12-13_s0-mechanism-labels
~/micromamba/envs/bioinfo-py/bin/python scripts/s1_clinvar_panel.py --outdir results/2026-12-13_s1-clinvar-panel
```

ClinVar 파일(439 MB)은 `data/clinvar/`에 받고 git에서 제외한다. SHA-256이 기록과 다르면 스크립트가 멈춘다.

## 파일

| 파일 | 내용 |
|---|---|
| `clinvar_source.json` | 원자료 URL, Last-Modified, SHA-256, 받은 날 |
| `uniprot_canonical.fasta` | 469개 UniProt 정준 서열 |
| `iei_residues.tsv` | 잔기 단위: 병원성/양성 수, IEI 맥락, 최고 리뷰 별, GOF/LOF 표기 (H1·H2 입력) |
| `gene_summary.tsv` | 유전자별 병원성 잔기·양성 잔기·GOF·LOF 수 |
| `transcript_offsets.tsv` | 전사체별 오프셋, 설명된 레코드 수, 채택 여부 |
| `iei_clinvar_missense.tsv` | 레코드 단위 (5.6 MB). git 제외, 스크립트가 다시 만든다 |
