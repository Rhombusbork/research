# 2026-12-12 · 차별점 후보 3개의 실행 가능성 (v2)

v1(같은 날)의 수치는 reviewer 검토 결과 아래 결함이 있어 모두 폐기하고 v2로 대체했다.

| 결함 | v1에서 어떻게 틀렸나 |
|---|---|
| 후보 3 | IUIS 단백질이 같은 PDB 항목에 함께 있기만 하면 결합 쌍으로 셌다. 실제 접촉 여부를 보지 않았다 |
| 합계 | "P/LP ≥10인 48개 유전자의 레코드 합"을 다른 유전자 집합(223개)으로 계산했다 |
| UniProt 매핑 | 7개가 틀렸다(`../2026-12-12_gene-mapping-audit/`) |
| 유전자 기호 | 옛 기호 6개 때문에 ClinVar 0건이 나왔다 |
| 파서 오류 토큰 | 집계에 섞여 있었다 |

## 실행

```bash
cd .worktrees/iei-structure-variant/iei-structure-variant
python3 scripts/parse_iuis_pdf.py data/iuis_2024_fulltext.txt data/iuis_2024_genes.csv
python3 scripts/audit_gene_mapping.py --outdir results/2026-12-12_gene-mapping-audit --apply
python3 scripts/differentiation_feasibility.py --outdir results/2026-12-12_differentiation-feasibility \
    --mapping results/2026-12-12_gene-mapping-audit/gene_mapping.tsv
```

**환경**
- 모두 표준 라이브러리만 쓴다. 시스템 `python3`으로 돌렸고, reviewer가 `.venv`로 다시 돌린 결과도 같았다(v1 기준).
- 외부 조회일은 모두 2026-12-12다. 캐시 JSON 안에는 조회일이 없어서 이 README로 기록을 대신한다.

**데이터 위치**
- `data/iuis_2024_genes.csv`는 파서가 만든 가공 산출물인데 `data/`에 있다. 원래 자리는 아니지만 다른 스크립트들이 이 경로를 쓰고 있어서 옮기지 않았다.
- 이번에 바꾼 것은 중복 제거 기준(유전자, OMIM, 유전 양식)이고, 그 결과 행만 8개 늘었다.

**유전자 집합**
- IUIS 478개에서 HGNC로 확정되고 UniProt이 1개로 정해진 465개만 쓴다.
- 제외한 13개: 파서 오류 토큰 8개(AD, DN, GOF, HMOX, IL-1R1, OTUL, PSEN, T178P), RNA 유전자 5개.

## 결과

### 후보 1 · 구조 영역 안 배경 대비 농축

**ClinVar 개수의 정확도**
- HGNC 현행 기호로 조회한 esearch 개수이고, 레코드 단위의 근사값이다.
- RAG1/RAG2 정밀 수집과 비교하면 73 대 67, 71 대 70이다.
- 두 유전자로만 대조했으므로 다른 유전자의 오차는 [모름]이다.
- 기호를 바꾼 유전자 6개의 개수: ADAR 21, POLE 13, SKIC2 3, TAFAZZIN 25, STING1 11, SKIC3 2

**유전자별 P/LP 미스센스 레코드 수 (465개 유전자, 총 5,803개)**

| 레코드 수 | 유전자 수 |
|---|---|
| ≥ 1 | 357 |
| ≥ 10 | 116 |
| ≥ 20 | 62 |
| ≥ 50 | 30 |
| 0 | 108 |

10개, 20개 문턱은 참고용이다. 검정력을 계산해서 정한 값이 아니다. RAG1은 레코드 67개(잔기 47개)로도 구조 안 배경 비교가 보정 후 유의하지 않았다.

### 후보 2 · 기능 방향(GOF/LOF)별 구조 패턴

**표기 방식**
- IUIS 유전 양식 칸과 질환명에 GOF/LOF 정규식을 적용했다.
- 정규식에 haploinsufficiency, dominant negative, activating을 추가했다.
- 기능 방향이 적혀 있지 않은 AR 행은 LOF 쪽으로 센다(가정).

**결과**
- GOF 표기 유전자: 33개
- GOF와 LOF/AR이 공존하는 유전자: 15개. P/LP 미스센스 레코드 수는 STAT3 103, STAT1 75, IFIH1 36, C1R 19, CARD11 16, CFB 16, C3 12이고, 나머지는 7개 이하다.

**아직 남은 표기 누락**
- PIK3CD GOF: 파서가 "GOF"를 유전자로 읽었다. 현재 표기는 LOF뿐이다.
- IKZF1 GOF: OMIM 칸이 NA라서 행 자체를 읽지 못했다.
- PLCG2 APLAID: "AD" 토큰으로 파싱됐다. 현재 표기 없음.
- STING1(TMEM173) SAVI 행: 표기 없음.
- 정확한 목록은 원문과 대조해 수작업으로 정리해야 한다.

**ClinVar 질환명으로 GOF/LOF를 가를 수 있는가** (단일 유전자 P/LP 미스센스, `clinvar_traits_stat1_stat3.json`)
- 한 레코드에 질환명이 여러 개 붙을 수 있어서, 아래 수의 합은 레코드 수보다 크다.
- **STAT1 (75건)**
  - "Autoimmune enteropathy and endocrinopathy – susceptibility to chronic infections syndrome" 48건
  - "MSMD due to partial STAT1 deficiency" 34건
  - "Immunodeficiency 31B" 32건
  - "Chronic mucocutaneous candidiasis" 2건
  - 첫 번째 질환명이 STAT1 GOF에 해당하는지는 기억상 그렇다는 것이고, 확인하지 않았다 [추론].
- **STAT3 (103건)**
  - "AD hyper-IgE syndrome due to STAT3 deficiency" 66건
  - "STAT3 gain of function" 50건
  - "STAT3-related early-onset multisystem autoimmune disease" 19건
- **해석**
  - 질환명으로 부분적으로는 가를 수 있다. 하지만 GOF 이름과 LOF 이름이 함께 붙은 레코드가 많다 [근거: 위 합계가 레코드 수를 크게 넘는다].
  - v1에서 "STAT1은 GOF와 LOF가 같은 OMIM(600555)을 써서 가를 수 없다"고 했는데, 이는 틀렸다. 600555는 STAT1의 **유전자** MIM이다. IUIS 표의 STAT1 GOF 행과 AR LOF 행이 같은 번호를 쓰는 것은 그 때문이다.

### 후보 3 · IEI 복합체 결합면

**정의 (사전 고정)**
- RCSB가 계산한 생물학적 조립체 1의 결합면만 쓴다(GraphQL `assemblies.interfaces`).
- 두 엔티티 모두 길이 ≥ 30 aa여야 한다. 펩타이드 리간드를 빼기 위해서다.
- 결합면 면적 ≥ 200 Å²(RCSB `interface_area`)여야 한다.

**결과**
- 실험 구조가 있는 유전자: 398/465
- 관련 PDB 항목: 7,461

| 결합면 유형 | 유전자 수 | 그중 P/LP ≥10 (레코드 합) |
|---|---|---|
| IEI–IEI 이종 (쌍 167, 항목 418) | 192 | 41개 (1,437) |
| IEI 동종 | 195 | — |
| IEI–비IEI | 272 | — |
| 어떤 결합면이든 있음 | 351 | 89개 (4,293) |

- 상위 이종 쌍(항목 수): CD3D–CD3E 31, CD3E–CD3G 30, POLR3C–POLR3F 29, POLR3A–POLR3C 29, NCSTN–PSENEN 27, CD247–CD3E 25, TAP1–TAP2 21, POLR3A–POLR3F 20, ACD–TERT 19, RAD51C–XRCC2 16, GINS1–GINS4 15, C3–CFB 12
- v1의 1위 쌍 B2M–TRAC(71항목)은 v2에서 빠졌다. 같은 항목에 있었을 뿐 맞닿지 않았기 때문이다(reviewer가 1AO7에서 최소 거리 19.4 Å 확인).

**주의**
- UniProt이 2개 이상 붙은 엔티티(융합·키메라, 대부분 항체·TCR의 V+C 사슬)가 낀 결합면이 1,358개다. IGHM, IGKC, TRAC의 IEI–비IEI 결합면은 대부분 항체·TCR 구조에서 온 것으로 보인다 [추론]. 2단계에서는 따로 걸러야 한다.
- 조립체 1이 실제 생물학적 단위인지는 PDB 주석을 믿었다. 결정 접촉이 남아 있을 수 있다 [추론].
- 200 Å²와 30 aa 문턱에 대한 민감도 분석은 하지 않았다.

## 파일

| 파일 | 내용 |
|---|---|
| `gene_feasibility.tsv` | 유전자별 HGNC 기호, UniProt, IUIS 표기, ClinVar P/LP 수, PDB 보유, IEI 이종 결합 상대, 동종·비IEI 결합면 항목 수 |
| `iei_hetero_interfaces.tsv` | IEI–IEI 이종 결합면 쌍과 PDB 항목 |
| `clinvar_plp_missense_counts.json` | ClinVar esearch 개수 캐시 (HGNC 기호 키) |
| `clinvar_traits_stat1_stat3.json` | STAT1·STAT3 P/LP 미스센스 레코드별 질환명 |
| `rcsb_interfaces.json` | RCSB 항목별 엔티티(길이, UniProt)와 조립체 1 결합면. 7.2 MB 캐시라 git 제외, 스크립트가 다시 만든다 |
