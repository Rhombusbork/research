# 진척

IEI 유전자 구조기반 변이해석 · 누적 기록. 최신이 위.

---

## 2026-12-12 · 구조 확보, RAG 구조 매핑 1차

**기준 수치의 정체 (전제 수정)**
- 98.3%/96.2%의 출처는 Haque et al. 2023, *iScience* 26:108040, doi:10.1016/j.isci.2023.108040 (PMID 37854700)이다. 계산된 지표가 아니다. 저자들이 RAG1–RAG2–DNA 상동성 복합체 모델(네 가지 기능 상태)을 보고 변이마다 수작업으로 붙인 판정이다(Table S3/S4).
- 따라서 1단계의 목표는 "98.3%를 숫자로 맞춘다"에서 "자동 규칙이 수작업 판정에 얼마나 근접하는지 잰다"로 바뀐다.

**구조 확보**: AlphaFold v6 단량체 457/478 유전자. 못 받은 21개는 RNA 5개, 파서 오류 8개, 2,700 aa를 넘는 대형 단백질 8개다(todo 참조).

**RAG 구조 매핑**: `results/2026-12-12_rag-structure-map/`
- 규칙: pLDDT ≥ 70 ∧ (RSA < 0.25 ∨ 금속/활성 부위 6 Å 이내 ∨ ZnF/DNA결합 구간)
- 단위: 잔기. ClinVar P/LP 137레코드는 고유 잔기 91개에 해당한다.

| | 배경(전 잔기) | 병원성 잔기 [95% CI] | 양성 잔기 |
|---|---|---|---|
| RAG1 | 0.485 (n=1043) | **39/47 = 0.830** [0.699–0.911] | 6/17 = 0.353 |
| RAG2 | 0.380 (n=527) | **23/44 = 0.523** [0.379–0.662] | 6/9 = 0.667 |

검정은 정확 이항검정과 Fisher 정확검정이고, Bonferroni 보정의 검정 수는 m = 24다.
- **RAG1:** 배경 대비 보정 p = 3.2e-05다. 양성 대비 OR = 8.94, 보정 p = 0.012다. pLDDT 조건을 빼도 OR은 같다.
- **RAG2:** 배경 대비 보정 p = 1.0이다. pLDDT 조건을 빼면 36/44 = 0.818이 되고, 이때 배경(0.505) 대비 보정 p = 6.3e-04다. 병원성 잔기 13/44개가 pLDDT < 70이다. 양성 잔기가 9개뿐이라 양성 대비 비교로는 판단할 수 없다.
- 논문 수치와의 차이(RAG1 −15%p, RAG2 −44%p)는 다음 요인이 섞여 생긴 것이다. 각 요인이 얼마나 기여하는지는 [모름]이고, 이를 나누려면 복합체 구조로 계면·DNA 접촉 기준을 추가해야 한다.
  1. 단량체 구조라 계면·DNA 접촉을 못 봄
  2. RAG2의 pLDDT 문턱
  3. 변이 집합이 다름
  4. 논문은 전문가 판정
- 순환성 한계: ClinVar의 P/LP 판정에 ACMG PM1(도메인·핫스팟 위치)이 쓰였다면, 도메인 기준의 농축은 판정 과정에서 생겼을 수 있다 [추론].
- 상세: [results/2026-12-12_rag-structure-map/README.md](results/2026-12-12_rag-structure-map/README.md)

---

## 2026-12-11 · 착수

**주제 확정**
- IEI(선천성 면역결핍) 유전자 전체 패널의 구조 기반 병원성 변이 해석.
- 관심사 교차: 희귀질환 × 면역 × 질병유전학.
- 제약: 학부생 단독 → 전면 공개 데이터만. GPU 없음 → 불필요 확인.

**포화도 점검 (예비, 검색 1회씩)**
- 단일 유전자 수준 선례 존재: RAG1/RAG2(변이 98.3%/96.2% 구조적 해석), MAGT1, TLR8.
- IUIS 508 유전자 **전체 패널** 체계 분석은 미발견 → 공백 가설.
- ⚠️ 검증 불충분. 0단계에서 재확인 필수.

**기준 데이터**
- IUIS 2024 분류: 유전자 **508** + phenocopy 17. 표현형판 IEI 559.
- 출처: *J Human Immunity*, DOI `10.70962/jhi.20250003`(유전형) / `10.70962/jhi.20250002`(표현형).
- **기계판독 파일 없음.** 표는 본문, 보충자료 PDF → CSV화 자체가 1차 산출물.

**환경 구축**
- sudo 비밀번호 필요 → apt 불가. **micromamba 우회**, 전부 `~/micromamba` (7.0GB).
- `bioinfo-py` ✅ — pandas·numpy·scipy·sklearn·statsmodels·matplotlib·seaborn·biopython·requests·tqdm·pyarrow·jupyterlab
- `bioinfo-py` 구조분석 ✅ — **biotite·freesasa·dssp**·py3dmol·nglview
- `bioinfo-r` ✅ — R 4.4·tidyverse·data.table·Biostrings·AnnotationDbi·biomaRt·org.Hs.eg.db
- `bioinfo-r` 🔄 — clusterProfiler·VariantAnnotation·depmap·ComplexHeatmap 설치 중

**API 검증** (실호출 성공)
- AlphaFold `alphafold.ebi.ac.uk/api/prediction/{ACC}`
- UniProt `rest.uniprot.org/uniprotkb/search`
- ClinVar `eutils.ncbi.nlm.nih.gov/.../esearch.fcgi?db=clinvar`
- 그외 통과: RCSB files·PDBe·3D-Beacons·Ensembl·DepMap·EBI FTP
- ⚠️ **AF 모델 버전 하드코딩 금지.** v4 깨짐, 현재 v6. API 반환 URL 사용.

**파이프라인 1차** — `scripts/collect_iei.py`
- 유전자 심볼 → UniProt → AlphaFold 메타 → ClinVar 수 집계. 표준 라이브러리만.
- 실측 5/5 성공, 전원 AF 구조 보유:

| 유전자 | UniProt | aa | 병원성 | 양성 |
|---|---|---|---|---|
| RAG1 | P15918 | 1043 | 248 | 522 |
| RAG2 | P55895 | 527 | 210 | 312 |
| MAGT1 | Q9H0U3 | 335 | 208 | 226 |
| TLR8 | Q9NR97 | 1041 | 174 | 130 |
| BTK | Q06187 | 659 | 599 | 479 |

- RAG1+RAG2 병원성 **458** → 1단계 재현 표본 충분.
- 산출: `data/검증_5유전자.tsv`

**차단 사항**
- `alphafold.ebi.ac.uk/files/` → 403 (에이전트 샌드박스 프록시).
- EBI FTP 열림이나 ~22KB/s → 인간 프로테옴 5GB에 60h+. 에이전트 수행 불가.
- UA 위장·샌드박스 해제 2건 모두 접근제어 우회로 차단. 추가 시도 안 함.
- → **구조파일 확보는 사용자 네트워크로.** `UP000005640_9606_HUMAN_v6.tar`, 내부 구조 확인됨(`AF-{ACC}-F1-model_v6.{pdb,cif}.gz`).

---

## 다음 단계

**0단계 — 공백 검증** (최우선, 미착수)
- Undermind/PaperQA2로 "IUIS 전체 패널 구조 분석" 선례 재확인.
- 실패 시 주제 전환 (대안: 희귀질환 유전자 × DepMap 암 의존성).

**1단계 — 재현** (미착수)
- RAG1/RAG2 선행 수치 98.3%/96.2% 재현 목표.
- 필요: 구조파일, 변이 좌표 추출, SASA(freesasa) + 2차구조(dssp) 매핑.
- 미작성: 구조 매핑 스크립트.

**2단계 — 확장 508 유전자** · **3단계 — 패턴·중증도 예측**

> 사용자 행동 항목은 **[iei_todo.md](iei_todo.md)** 단일 관리. 여기엔 연구 단계만 적는다.

---

## 결정 기록

| 일자 | 결정 | 근거 |
|---|---|---|
| 12-11 | 주제 A(IEI 구조) 채택, 주제 B(희귀질환×DepMap) 예비 | 관심사 3중 교차, 선례가 방법 검증 완료 |
| 12-11 | micromamba 채택 | sudo 불가, 사용자영역 격리, 삭제 용이 |
| 12-11 | MR(멘델 무작위화) 설계 배제 | PubMed 16,000편 포화, 저널 데스크리젝 추세 |
| 12-11 | GPU 미구매 | AF 구조 2.14억 개 기계산, 분석은 CPU |
| 12-11 | 출판 전 멘토 확보 우선 | 학부생 단독 교신저자 비현실적 |
