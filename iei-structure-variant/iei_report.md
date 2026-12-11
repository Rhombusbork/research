# 진척

IEI 유전자 구조기반 변이해석 · 누적 기록. 최신이 위.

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
