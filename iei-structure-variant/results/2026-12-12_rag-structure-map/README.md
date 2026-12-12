# 2026-12-12 · RAG1/RAG2 구조 매핑 (1단계 재현 1차)

## 실행

```bash
cd .worktrees/iei-structure-variant/iei-structure-variant
python3 scripts/fetch_clinvar_missense.py RAG1 RAG2 \
    --out results/2026-12-12_rag-structure-map/clinvar_missense.tsv
~/micromamba/envs/bioinfo-py/bin/python scripts/map_variants_structure.py \
    --variants results/2026-12-12_rag-structure-map/clinvar_missense.tsv \
    --outdir   results/2026-12-12_rag-structure-map
```

- 환경: micromamba `bioinfo-py`(biopython 1.88, freesasa, scipy, mkdssp 4.6.1). CLAUDE.md의 `.venv` 규칙 대신 이 환경을 썼다. `.venv`에는 freesasa와 mkdssp가 없다. 규칙 교체는 todo C에서 대기 중이다.
- 폴더: 이 연구의 기존 배치(`scripts/`, `data/`)를 따라 `work/` 없이 연구 루트의 `results/`에 두었다.
- 입력 구조: `data/structures/RAG1_P15918.pdb`, `RAG2_P55895.pdb`. AlphaFold v6 단량체이고 git에서 제외했다.
- 외부 조회 시점:
  - ClinVar: 2026-12-12에 조회했다. 응답 원본은 저장하지 않았고, 가공한 `clinvar_missense.tsv`만 남겼다.
  - UniProt: 2026-12-12에 조회했고 릴리스는 2026_04다. 응답을 `uniprot_features_<ACC>.json`에 저장했고, 다시 돌리면 이 파일을 쓴다.

## 파일

| 파일 | 내용 |
|---|---|
| `clinvar_missense.tsv` | 단일 유전자 미스센스 레코드 815개 (RAG1 479, RAG2 336) |
| `variant_structure_features.tsv` | 레코드별 pLDDT, RSA, DSSP, UniProt 부위 거리, 도메인, 기준 충족 여부 |
| `summary_by_criterion.tsv` | 유전자 × 분석 단위(record/residue) × 기준별 비율, Wilson 95% CI, 검정 |
| `uniprot_features_*.json` | UniProt 특징 응답 원본 |

### 수집에서 빠진 것
- "missense variant" 레코드는 RAG1 485개, RAG2 337개였다. 이 중 p. 표기를 읽지 못한 6개와 1개를 뺐다. 단일 유전자 필터로 빠진 레코드는 0개다.
- 남은 815개 모두 WT 잔기가 AF 서열과 일치한다(0/815 불일치, 실행 출력). review_status로는 거르지 않았다. P/LP 137개 중 4개가 "no assertion criteria provided"다.

## 규칙

$$\text{struct\_any} = [\text{RSA}<0.25] \lor [d_{\text{site}}\le 6\,\text{Å}] \lor [\text{ZnF/DNA결합 구간}]$$
$$\text{interpretable} = [\text{pLDDT}\ge 70] \land \text{struct\_any}$$

- $d_{\text{site}}$는 UniProt Binding/Active site 잔기까지의 최소 중원자 거리다.
- 규칙은 결과를 확인하기 전에 스크립트에 적었다. 다만 스크립트와 결과가 같은 커밋에 들어가므로 이 순서를 외부에서 검증할 수는 없다.

## 분석 단위

- **1차 분석은 잔기 단위다.** 같은 잔기의 레코드가 여러 개라서 레코드 단위로 세면 독립 가정이 깨진다. P/LP 137레코드는 고유 잔기 91개(RAG1 47, RAG2 44)에 해당한다.
- 잔기 분류: P/LP 레코드가 하나라도 있으면 병원성 잔기다. 양성 잔기는 B/LB 레코드가 있고 P/LP 레코드는 없는 잔기다.
- 검정:
  - 병원성 잔기와 배경(전 잔기) 비교: 정확 이항검정
  - 병원성 잔기와 양성 잔기 비교: Fisher 정확검정
  - Bonferroni 보정의 검정 수는 m = 24다(유전자 2 × 기준 6 × 비교 2). 잔기 단위에만 적용했다.
- 레코드 단위 값은 참고용으로 TSV에만 둔다.

## 결과 (잔기 단위)

| 유전자 | 기준 | 배경 | 병원성 잔기 [95% CI] | 양성 잔기 [95% CI] | 배경 대비 p_bonf | OR (병원성/양성), p_bonf |
|---|---|---|---|---|---|---|
| RAG1 | interpretable | 0.485 | **39/47 = 0.830** [0.699–0.911] | 6/17 = 0.353 [0.173–0.587] | 3.2e-05 | 8.94, 0.012 |
| RAG1 | struct_any (pLDDT 무시) | 0.495 | 39/47 = 0.830 | 6/17 = 0.353 | 6.6e-05 | 8.94, 0.012 |
| RAG1 | pLDDT ≥ 70만 | 0.795 | 47/47 = 1.000 [0.924–1.000] | 12/17 = 0.706 | 8.1e-04 | ∞, 0.020 |
| RAG2 | interpretable | 0.380 | **23/44 = 0.523** [0.379–0.662] | 6/9 = 0.667 [0.354–0.879] | 1.0 | 0.55, 1.0 |
| RAG2 | struct_any (pLDDT 무시) | 0.505 | 36/44 = 0.818 [0.680–0.905] | 6/9 = 0.667 | 6.3e-04 | 2.25, 1.0 |
| RAG2 | pLDDT ≥ 70만 | 0.651 | 31/44 = 0.705 | 8/9 = 0.889 | 1.0 | 0.30, 1.0 |

**무엇이 결과를 만들었나**
- RAG1의 양성 대비 차이는 pLDDT만으로 생긴 것이 아니다. pLDDT를 빼도 OR 8.94는 그대로다 [근거: 위 표 2행].
- RAG2에서는 pLDDT 문턱이 비율을 0.818에서 0.523으로 끌어내린다. 병원성 잔기 13/44개가 pLDDT < 70이다 [근거: 위 표 4–6행].
- RAG2의 양성 잔기는 9개뿐이라 양성 대비 비교는 결론을 내지 않는다. 신뢰구간 폭은 0.354–0.879다.

## 해석의 한계

1. **논문 수치와는 다른 지표다.** Haque et al. 2023, *iScience* 26:108040, doi:10.1016/j.isci.2023.108040 (PMID 37854700)의 98.3%/96.2%는 Table S3/S4의 수작업 판정이다. 저자들은 마우스 6OEM 등을 주형으로 만든 RAG1–RAG2–DNA 상동성 모델을 네 가지 기능 상태로 보고 판정했다. 변이 집합도 다르다(활성 측정 182개, HGMD 포함). 이 분석은 단량체 구조라서 계면·DNA 접촉을 보지 못한다. 수치 차이가 각 요인에서 얼마씩 오는지는 [모름]이다.
2. **순환성.** ClinVar의 P/LP 판정에는 도메인·핫스팟 위치(ACMG PM1)와 in silico 예측이 근거로 들어갈 수 있다. 그렇다면 "병원성 잔기가 도메인에 많다"는 결과의 일부는 판정 과정에서 생긴 것일 수 있다 [추론]. 크기를 재려면 각 레코드의 판정 근거(ClinVar 제출 기록의 ACMG 코드)가 필요하다.
3. **배경 비교의 의미.** 배경과의 차이는 "무작위 위치보다 구조 기준에 더 몰린다"는 뜻일 뿐이다. 그 기준이 기전을 설명한다는 뜻은 아니다.

## 하지 않은 것

- 그림
- 복합체 구조(계면·DNA)
- 논문 Table S3/S4 변이 목록 확보(보충자료)
- review_status 필터에 따른 민감도 분석
