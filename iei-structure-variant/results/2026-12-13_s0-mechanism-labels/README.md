# 2026-12-13 · 2단계 S0: GOF/LOF 표기와 IUIS 유전자 목록 보정

## 판정: 미리 정한 기준을 모두 통과해 진행한다. 다만 H2에는 표기 맥락 문제가 있다

기준은 `iei_stage2-design.md` "S0 진행·중지 기준"이다. 커밋 `f14a36c`(2026-12-13 11:26)로 데이터를 보기 전에 고정했다.

| 기준 | 결과 | 판정 |
|---|---|---|
| S0-a: GLOF 공개 여부·라이선스 | Hugging Face 공개(gated 아님), CC-BY-4.0 | 통과 |
| S0-b: IUIS 단일 방향 명시 유전자와 GLOF 다수 표기의 일치 | 80/87 = 0.920 (TGFBR 행 보정 후. 검토 전 82/89 = 0.921, 검토 반영 80/86 = 0.930) | 통과 (≥ 0.80) |
| S0-c: H2 규모 | GOF 307잔기(29유전자), LOF 1,682잔기(163유전자) | 통과 (각 ≥ 100잔기, ≥ 10유전자) |

### S0-b 통과의 한계 (검토 지적)

**IUIS 방향 판정을 고쳤다 (사후)**
- 수정 전에는 {GOF, 표기 없음} 조합도 "GOF만 명시"로 쳤다. 그래서 WAS가 GOF로 오분류됐다. 고전형 WAS는 LOF인데 그 행에는 표기가 없다.
- 이제 모든 행이 GOF인 유전자만 "GOF만 명시"로 본다.

**GOF 쪽 검증은 얕다**
- GOF 층의 평가 대상은 5개 유전자뿐이다(5개 모두 일치).
- LOF 81개 중 대부분은 질환명의 "deficiency"만으로 LOF 명시로 판정됐다.
- 따라서 S0-b는 GOF 표기의 타당성을 거의 검증하지 못한다 [근거: 위 수].
- GOF 잔기 307개 중 172개(16유전자)는 IUIS가 단일 방향을 명시하지 않은 유전자(양방향 포함)에서 나온다.

### 기준 밖에서 발견한 문제 (사후 점검)

**1. 일부 GOF 표기가 IEI가 아닌 질환 맥락에서 왔을 수 있다** [추론]
- GLOF에는 표현형 열이 없다.
- GOF 잔기가 많은 유전자 가운데 다음은 IEI 표현형과 다른 질환에서 GOF로 분류되는 유전자로 보인다(기억상, 미확인).
  - PSEN1 51(알츠하이머)
  - ACTB 41(Baraitser–Winter)
  - TGFBR2 35, TGFBR1 29(Loeys–Dietz)
- 이 중 ACTB와 TGFBR2는 IUIS가 LOF로 명시했다.
- (2026-12-13 S1 단계에서 보정함) TGFBR1과 TGFBR2는 원래 IUIS 표의 한 행("Loeys–Dietz syndrome (TGFBR deficiency)")이다. 파서가 이 행을 둘로 나누는 바람에 TGFBR2만 LOF로 판정됐다.

**2. 표기가 사실상 유전자 단위다** [근거]
- IEI 유전자 183개 중 GOF와 LOF 표기가 한 유전자에 공존하는 경우는 9개뿐이다.
- 그래서 H2의 GOF 효과는 GOF 유전자 21–29개 사이의 비교로만 식별된다. 무작위 절편만 둔 모형에서는 유전자 사이의 차이가 의사반복으로 부풀 수 있다 [추론: 검토 지적]. 2단계 모형에 유전자별 무작위 기울기 또는 유전자 단위 집계를 함께 보고한다.

**3. 사후 민감도 (유전자 단위 제외)**

| 사후 민감도 | GOF | LOF |
|---|---|---|
| 규칙(1): IUIS와 반대 방향인 표기만 제거 (TGFBR 행 보정 후) | 184잔기(20유전자) | 1,680잔기(162유전자) |
| 비IEI 맥락이 의심되는 5개 유전자 제외 | 145잔기(24유전자) | 1,679잔기(162유전자) |
| 두 제외를 함께 적용(검토자 계산, 이전 규칙 기준) | 135잔기(21유전자) | — |

이 수치들은 유전자 단위로 제외한 결과다. **실제로 채택한 규칙 (2), 즉 ClinVar 레코드에 IEI 질환명이 붙은 경우만 쓰는 규칙을 적용했을 때 S0-c를 통과하는지는 [모름]이다.** S1이 끝나면 이 규칙으로 S0-c를 다시 판정한다(설계 변경 기록에 약속함).

**4. GLOF 잔기 번호가 UniProt 정준 번호와 다른 유전자가 있다** [근거: `glof_position_check.tsv`]
- GLOF 병원성 변이 2,393개의 야생형 잔기를 AlphaFold 정준 서열과 비교했다: 일치 2,084, 불일치 70, 범위 밖 49, 구조 없음 190(ATM, BRCA2 등 대형 단백질).
- 검토자는 유전자별로 번호가 일정하게 어긋나는 것을 확인했다. NLRP3 +2, NOD2 +27(맞추면 전부 일치), KDM6A −52 등이다. 둘 다 GOF 상위 유전자다.
- 따라서 S1에서는 GLOF의 AA_POSITION을 쓰지 않는다. VARIANTKEY(GRCh38 좌표)를 ClinVar 레코드와 맞춰 결합하고, UniProt 야생형 잔기를 확인한다.

### 진행 결정

- 미리 정한 기준을 통과했으므로 중지하지 않는다 [근거: 위 표].
- 표기 규칙은 바꾼다. 데이터를 본 뒤의 변경이며, 설계 변경 기록에 남겼다.
  - **규칙 (1):** IUIS가 명시한 방향과 반대인 GLOF 표기만 지운다.
  - **규칙 (2):** S1에서 잔기의 ClinVar P/LP 레코드에 IEI 질환명이 붙은 경우에만 GLOF 표기를 쓴다.
- **S0-c 재판정:** 규칙 (2)를 적용한 뒤 S0-c를 다시 판정한다. 미달하면 H2를 중지하고 기술 통계로만 보고한다. → **S1에서 미달(GOF 97잔기), H2 중지** (`../2026-12-13_s1-clinvar-panel/`)

## 함께 한 일: IUIS 파서 오류 토큰 보정 (todo B 일부)

`scripts/parse_iuis_pdf.py`에 `CORRECTIONS`와 `MANUAL_ROWS`를 추가했다. 대조한 원문은 `data/iuis_2024_fulltext.txt`다.

| 오류 토큰 | 처리 |
|---|---|
| GOF | PIK3CD (AD GOF) |
| AD | PLCG2 (AD GOF/LOF) |
| DN | PSMB4 (유전 양식 "AR or digenic"으로 복원) |
| HMOX | HMOX1 |
| IL-1R1 | IL1R1 |
| PSEN | PSEN1 |
| T178P | IRF8 (AR). 이 행의 'AR 226990'은 IRF8 AR 결핍 행(원문 l.2641)이고, 유전자 칸에 바로 위 행의 CYBB 변이 표기가 잡혔다. 처음에는 삭제했다가 검토 지적으로 고쳤다 |
| OTUL | 삭제 (참고문헌 조각) |
| (빠진 행) | IKZF1 AD GOF 행 추가 (OMIM 칸이 NA, Table 4 구간) |

**결과**
- 행: 531 → 531 (T178P 행이 IRF8로 바뀌어 남음)
- 고유 유전자: 478 → 474
- HGNC 확정 유전자: 465 → 469 (비암호화 5개 제외)
- 매핑 재점검(`results/2026-12-13_gene-mapping-audit/`): ok 465, 신규 4, 비암호화 5. 틀린 매핑은 없다.
- 새 유전자 4개의 AlphaFold 구조를 받아 총 461/474가 됐다.

## 실행

```bash
cd .worktrees/iei-structure-variant/iei-structure-variant
python3 scripts/parse_iuis_pdf.py data/iuis_2024_fulltext.txt data/iuis_2024_genes.csv
python3 scripts/audit_gene_mapping.py --outdir results/2026-12-13_gene-mapping-audit --apply
python3 scripts/fetch_structures.py
~/micromamba/envs/bioinfo-py/bin/python scripts/s0_mechanism_labels.py --outdir results/2026-12-13_s0-mechanism-labels
```

GLOF는 스크립트가 받고 SHA-256으로 버전을 확인한다(`data/glof/SHA256SUMS`).
- parquet 파일(1.3 MB)은 git에서 제외했다.
- 인용: Maricato, Schlesinger, de Souza Moura 2026, bioRxiv, doi:10.64898/2026.06.05.729843

## 파일

| 파일 | 내용 |
|---|---|
| `s0b_iuis_vs_glof.tsv` | IUIS 단일 방향 명시 유전자별 GLOF GOF/LOF 수, 다수 표기, 일치 여부 |
| `iei_residue_labels_glof.tsv` | IEI 유전자 잔기별 GLOF 표기, IUIS 충돌 유전자 표시 |
| `iei_gene_label_summary.tsv` | 유전자별 GLOF GOF/LOF 수, IUIS 방향, 충돌 여부 |
| `glof_position_check.tsv` | GLOF 병원성 변이별 야생형 잔기와 AlphaFold 정준 서열의 일치 여부 |

**남은 파서 문제 (2단계에 영향이 적어 미룸)**
- PSMB10 행의 유전 양식이 "digenic"으로 남아 있다.
- ~~TGFBR1/TGFBR2 행이 둘로 나뉘어 있다.~~ S1 단계에서 보정함.
- Table 10은 이제 0행이다(전에도 오류 행 하나뿐이었다).

**실행 환경**
- `python3`로 쓴 명령은 표준 라이브러리만 쓰는 스크립트다.
- `data/iuis_2024_genes.csv`와 `data/uniprot_cache.json`은 파생 파일인데 `data/`에 있다. 다른 스크립트들이 이 경로를 쓰고 있어서 옮기지 않았다.
