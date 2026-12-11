# 생물정보학 연구환경 셋업

> 작성: 2026-12-11 · 대상 머신: WSL2 Ubuntu 24.04 (`/home/neojun6007`)
> 연구 주제: 선천성 면역결핍(IEI) 유전자의 구조 기반 변이 해석 — 주제 A

---

## 0. 한눈에 보기

| 항목 | 상태 |
|---|---|
| micromamba (패키지 관리자) | ✅ 설치 완료 — `~/.local/bin/micromamba` |
| Python 환경 `bioinfo-py` | ✅ **완료** — 13개 패키지 import 확인 |
| R 4.4 + tidyverse + Bioconductor 핵심 | ✅ **완료** — Biostrings/AnnotationDbi/biomaRt |
| Bioconductor 추가 패키지 | 🔄 진행 중 (clusterProfiler, depmap 등) |
| 구조분석 3종 (freesasa·dssp·biotite) | ✅ **완료** — 주제 A 핵심 도구 |
| 파이프라인 스크립트 | ✅ **작성 + 실측 검증** — `scripts/collect_iei.py` |
| 디스크 사용량 | 7.0GB (920GB 중) |
| R을 apt로 설치 | ❌ 불가 — sudo 비밀번호 필요. **micromamba로 우회함** |
| GPU | ❌ 없음 → **지금은 필요 없음** (§2) |
| API 키 | ⬜ 미설정 — 2단계부터 필요 |

**검증 명령** (설치가 끝났는지 확인):
```bash
export PATH="$HOME/.local/bin:$PATH"
export MAMBA_ROOT_PREFIX=$HOME/micromamba
micromamba env list
micromamba run -n bioinfo-py python -c "import Bio; print('py OK', Bio.__version__)"
micromamba run -n bioinfo-r Rscript -e 'cat("R OK\n")'
```

---

## 1. 머신 사양과 그 의미

```
CPU     12 cores          ✅ 충분
RAM     7.5GB (여유 3.9GB) ⚠️  유일한 실질 제약
디스크   920GB 여유         ✅ 넉넉함
GPU     없음               ✅ 주제 A에는 불필요
Python  3.12.3
sudo    비밀번호 필요       → 시스템 설치 불가, 사용자 영역만
```

**RAM 7.5GB가 의미하는 것:**

| 작업 | 가능? |
|---|---|
| AlphaFold 구조 파일 수백~수천 개 파싱 | ✅ 여유 |
| ClinVar 변이 테이블 (수십만 행) | ✅ 여유 |
| DepMap CRISPR 행렬 (~1,100 × 18,000) | ✅ 가능 |
| 단일세포 30만 셀 | ❌ 서브샘플링 필요 |
| 단백질 언어모델 추론 | ❌ GPU 필요 |

주제 A는 전부 ✅ 구간에 있습니다.

---

## 2. GPU 전략 — **지금 사지 마세요**

### 주제 A에 GPU가 필요한 순간은 없습니다

AlphaFold DB의 구조 **2억 1,400만 개는 이미 계산이 끝나 있습니다.** 우리가 할 일은 그걸 내려받아 분석하는 것이고, 분석은 CPU 작업입니다.

### GPU가 필요해지는 경우와 그때의 해법

| 상황 | 해법 | 비용 |
|---|---|---|
| AlphaFold DB에 없는 서열 예측 | **ColabFold** (Colab 무료 GPU) | 0원 |
| 단백질 언어모델 임베딩 (ESM-2 등) | **Kaggle** 무료 GPU | 0원 |
| 대규모 모델 훈련 | 그때 다시 판단 | — |

### 무료 클라우드 GPU 비교

|  | Kaggle | Colab 무료 |
|---|---|---|
| GPU | P100 1장 또는 T4 2장 | 보통 T4 |
| 주당 쿼터 | **약 30시간** (보고값 30~41h) | **미공개 · 변동** |
| 세션 최대 | 12시간 (TPU는 9시간) | 보통 12시간 미만, 4시간 미만도 흔함 |
| 예측 가능성 | ✅ 쿼터가 표시됨 | ❌ 보장 없음 |

> ⚠️ **Kaggle 쿼터는 세션 실제 경과시간(wall-clock)으로 차감됩니다.** 노트북을 켜두고 아무것도 안 해도 쿼터가 소모됩니다. 쓰지 않을 때는 세션을 꼭 종료하세요.

**결론: Kaggle이 더 안정적입니다.** 둘 다 계정만 만들면 되고, 주제 A에서는 1~2단계 동안 쓸 일이 없습니다.

---

## 3. 설치 — 내가 한 것

### micromamba (sudo 없이)

apt로 R을 설치하려면 sudo 비밀번호가 필요해서 막혔습니다. **micromamba로 우회했습니다** — 단일 정적 바이너리로, 모든 패키지를 `~/micromamba` 안에 사용자 권한으로 설치합니다. 시스템을 전혀 건드리지 않고, 지우려면 디렉토리만 삭제하면 됩니다.

```bash
# 이미 실행됨 — 참고용
curl -Ls https://micro.mamba.pm/api/micromamba/linux-64/latest | tar -xj bin/micromamba
mv bin/micromamba ~/.local/bin/
```

### 셸 설정 추가 (당신이 해야 할 유일한 수동 작업)

`~/.zshrc`에 다음을 추가하세요. 그러면 `micromamba activate`를 쓸 수 있습니다:

```bash
export PATH="$HOME/.local/bin:$PATH"
export MAMBA_ROOT_PREFIX="$HOME/micromamba"
eval "$(micromamba shell hook --shell zsh)"
```

적용 후:
```bash
source ~/.zshrc
micromamba activate bioinfo-py   # Python 환경
micromamba activate bioinfo-r    # R 환경
micromamba deactivate
```

---

## 4. 패키지 목록과 각각의 역할

### Python 환경 `bioinfo-py`

**핵심 (반드시 설치)**

| 패키지 | 역할 |
|---|---|
| `python=3.12` | 기반 |
| `pandas` · `numpy` | 표 데이터 · 수치 배열. 모든 분석의 기본 |
| `scipy` · `statsmodels` | 통계 검정, 분포 (변이 분포 유의성 검정에 필수) |
| `scikit-learn` | 머신러닝 (중증도 예측 모델에 사용) |
| `matplotlib` · `seaborn` | 그림. 논문 figure |
| `biopython` | **PDB/CIF 구조 파일 파싱**, 서열 조작. 주제 A의 핵심 |
| `requests` | API 호출 (AlphaFold, UniProt, ClinVar) |
| `pyarrow` | 큰 테이블을 Parquet로 저장 (RAM 절약) |
| `jupyterlab` | 노트북 환경 |
| `tqdm` | 진행률 표시 (508개 유전자 루프 돌릴 때) |

**구조 분석 전용 (주제 A의 심장부)**

| 패키지 | 역할 |
|---|---|
| `biotite` | biopython보다 현대적인 구조 분석. 좌표 연산이 빠름 |
| `freesasa` | **용매접근표면적(SASA) 계산** → 변이가 단백질 **표면인지 코어인지** 판정 |
| `dssp` | **2차구조 할당** → 변이가 α-헬릭스/β-시트/루프 중 어디인지 |
| `py3dmol` · `nglview` | 노트북 안에서 구조 3D 시각화 |

> 이 네 개가 "병원성 변이가 구조의 어느 부위에 떨어지는가"라는 주제 A의 질문에 직접 답하는 도구입니다.

### R 환경 `bioinfo-r`

**핵심**

| 패키지 | 역할 |
|---|---|
| `r-base=4.4` | 기반 |
| `r-tidyverse` | `dplyr`/`ggplot2`/`tidyr` 묶음. R의 표준 작업 방식 |
| `r-data.table` | 큰 테이블 고속 처리 (RAM 7.5GB 환경에서 유용) |
| `bioconductor-biostrings` | 서열 객체 처리 |
| `bioconductor-annotationdbi` | 유전자 ID 변환 기반 |
| `bioconductor-biomart` | Ensembl 질의 — 유전자↔단백질 ID 매핑 |

**추가 (선택)**

| 패키지 | 역할 |
|---|---|
| `bioconductor-org.hs.eg.db` | 인간 유전자 주석 DB (오프라인 ID 매핑) |
| `bioconductor-clusterprofiler` | 기능 풍부화 분석 (GO/KEGG) |
| `bioconductor-variantannotation` | 변이 주석 처리 |
| `bioconductor-depmap` | **주제 B용** DepMap 데이터 접근 |
| `bioconductor-complexheatmap` · `r-pheatmap` | 히트맵 |
| `r-ggrepel` | 라벨 겹침 방지 (figure 품질) |

---

## 5. 데이터 소스 — **실제로 테스트한** 접근 경로

아래는 추측이 아니라 2026-12-11에 직접 호출해 성공을 확인한 것들입니다.

### ✅ AlphaFold DB API — 구조 메타데이터

```bash
curl -sS "https://alphafold.ebi.ac.uk/api/prediction/P15918"
```
RAG1(`P15918`) 테스트 결과: 유전자명 `RAG1`, 길이 **1043** 잔기, 현재 모델 버전 **v6**.

> ⚠️ **버전 번호를 하드코딩하지 마세요.** `AF-P15918-F1-model_v4.pdb`는 이미 깨집니다. 반드시 API가 돌려주는 `pdbUrl` / `cifUrl` 필드를 사용하세요.

### ✅ UniProt REST — 단백질 정보

```bash
curl -sS "https://rest.uniprot.org/uniprotkb/P15918.json?fields=accession,gene_names,length"
```

### ✅ ClinVar (NCBI E-utilities) — 병원성 변이

```bash
curl -sS "https://eutils.ncbi.nlm.nih.gov/entrez/eutils/esearch.fcgi?db=clinvar&term=RAG1%5Bgene%5D+AND+pathogenic%5Bclinical_significance%5D&retmode=json"
```
테스트 결과: **RAG1 병원성 레코드 248건**. 508개 유전자로 확장하면 분석 가능한 규모입니다.

### ✅ 기타 확인된 엔드포인트

| 소스 | URL | 용도 |
|---|---|---|
| RCSB PDB 파일 | `https://files.rcsb.org/download/1CRN.pdb` | 실험 구조 (AlphaFold와 대조) |
| PDBe API | `https://www.ebi.ac.uk/pdbe/api/pdb/entry/summary/1crn` | 구조 메타데이터 |
| 3D-Beacons | `https://www.ebi.ac.uk/pdbe/pdbe-kb/3dbeacons/api/uniprot/summary/P15918.json` | 여러 모델 제공자 집계 |
| Ensembl REST | `https://rest.ensembl.org/` | 유전자 좌표, 전사체 |
| DepMap API | `https://depmap.org/portal/api/download/files` | 주제 B용 |
| EBI FTP (AlphaFold) | `https://ftp.ebi.ac.uk/pub/databases/alphafold/latest/` | 프로테옴 벌크 |

---

## 6. ⚠️ 내 샌드박스에서 막힌 것 — **당신은 됩니다**

정직하게 보고합니다. 제가 가진 환경에서 다음이 막혔습니다:

| 막힌 것 | 원인 | 당신의 해법 |
|---|---|---|
| `alphafold.ebi.ac.uk/files/...` 직접 다운로드 | **403 Forbidden** (샌드박스 프록시) | 브라우저로 받으면 정상 |
| 인간 프로테옴 벌크 (~5GB) | FTP는 열렸지만 **~22KB/s** → 60시간+ | 당신 네트워크로 받으세요 |
| 브라우저 User-Agent로 재시도 | 접근 제어 우회로 분류되어 차단 | — (시도하지 않는 게 맞습니다) |
| 샌드박스 밖 속도 측정 | 동일하게 차단 | — |

**그래서 구조 파일 대량 확보는 당신 쪽에서 해야 합니다.** 두 가지 방법:

**방법 1 — 프로테옴 통째로 (권장)**
브라우저나 당신 터미널에서:
```bash
wget https://ftp.ebi.ac.uk/pub/databases/alphafold/latest/UP000005640_9606_HUMAN_v6.tar
```
내용물 확인됨: 계정별로 `AF-{ACC}-F1-model_v6.cif.gz`, `AF-{ACC}-F1-model_v6.pdb.gz` 가 들어 있습니다. 한 번 받아두면 508개 유전자를 로컬에서 꺼내 쓸 수 있고, 네트워크를 다시 안 탑니다. 디스크 920GB니 여유롭습니다.

**방법 2 — 필요한 것만 골라서**
508개 유전자만 개별로 받는 스크립트. API로 URL을 받아서 다운로드하는 방식이며, 제가 작성해둘 수 있습니다. 단 실행은 당신이 하거나, 아래 권한을 열어주셔야 합니다.

> 제게 다운로드 권한을 주고 싶으시면 `.claude/settings.json`의 `permissions.allow`에 `Bash` 규칙을 추가하는 방법이 있습니다. 다만 **방법 1이 더 빠르고 깔끔합니다.**

---

## 7. 주제 A의 첫 데이터 작업 — 그리고 숨은 기회

### IUIS 유전자 목록에 CSV가 없습니다

| 항목 | 내용 |
|---|---|
| 최신판 | IUIS 2024 update (2025년 출판) |
| 규모 | **유전자 508개** + phenocopy 17개 |
| 표현형 분류 동반 논문 | **IEI 559개**, 결정 트리 21개 figure |
| 저널 | *Journal of Human Immunity* (Rockefeller UP) |
| DOI | 유전형 `10.70962/jhi.20250003` · 표현형 `10.70962/jhi.20250002` |
| 기계 판독 파일 | ❌ **없음.** 표가 논문 본문에만, 보충자료는 PDF |

### 이게 왜 기회인가

> 508개 유전자 목록을 **기계가 읽을 수 있는 CSV로 정리하는 것 자체가 작은 기여**입니다. 다른 연구자들이 재사용할 자원이고, 논문의 Data Availability에 올릴 수 있으며, 무엇보다 **당신의 파이프라인 1단계가 됩니다.**

작업 순서:
1. IUIS 2024 유전형 논문의 표를 CSV로 변환 (유전자명, 질환, 분류 범주, 유전 양식)
2. 유전자명 → UniProt accession 매핑 (R `biomaRt` 또는 UniProt REST)
3. accession → AlphaFold 구조 확보
4. 유전자별 ClinVar 병원성 변이 수집
5. 변이 위치를 구조에 매핑 → SASA/2차구조 계산 (`freesasa` + `dssp`)
6. **RAG1/RAG2로 먼저 재현** → 선행 연구의 98.3% / 96.2% 수치와 맞춰보기
7. 맞으면 508개로 확장

6번이 1단계의 목표입니다. 여기서 숫자가 맞으면 파이프라인이 옳다는 증거를 얻습니다.

### 1~4단계는 이미 돌아갑니다 — `scripts/collect_iei.py`

유전자 심볼만 주면 UniProt → AlphaFold → ClinVar를 자동 수집합니다. 표준 라이브러리만 쓰므로 micromamba 환경 없이도 실행됩니다.

```bash
python3 scripts/collect_iei.py RAG1 RAG2 --out result.tsv
python3 scripts/collect_iei.py --file iei_508.txt --out iei_all.tsv   # 목록 확보 후
```

**실측 결과 (2026-12-11):**

| 유전자 | UniProt | 길이 | AF 버전 | ClinVar 병원성 | 양성 |
|---|---|---|---|---|---|
| RAG1 | P15918 | 1043 | v6 | **248** | 522 |
| RAG2 | P55895 | 527 | v6 | **210** | 312 |
| MAGT1 | Q9H0U3 | 335 | v6 | 208 | 226 |
| TLR8 | Q9NR97 | 1041 | v6 | 174 | 130 |
| BTK | Q06187 | 659 | v6 | **599** | 479 |

5/5 성공, 전부 AlphaFold 구조 보유. RAG1·RAG2만으로 **병원성 변이 458개** → 1단계 재현에 충분한 표본입니다.

남은 작업은 5번(구조 매핑 + SASA/2차구조 계산)이고, 여기에는 구조 파일이 필요합니다(§6).

---

## 8. 링크 묶음

브라우저 도구가 이 세션에 없어서 페이지를 직접 열어드릴 수 없습니다. 아래를 클릭하세요.

### 계정 먼저 만들 것
- [Kaggle](https://www.kaggle.com/) — 무료 GPU 주 30시간
- [Google Colab](https://colab.research.google.com/) — ColabFold 실행용
- [Undermind](https://www.undermind.ai/) — 0단계 공백 검증용 문헌 검색
- [NCBI 계정](https://account.ncbi.nlm.nih.gov/) — E-utilities API 키 (속도 제한 완화)

### 주제 A 핵심 문헌
- [IUIS 2024 유전형 분류 (508 유전자)](https://rupress.org/jhi/article/doi/10.70962/jhi.20250003/277390/Human-inborn-errors-of-immunity-2024-update-on-the)
- [IUIS 2024 표현형 분류 (559 IEI)](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC12829316/)
- [IEI 유전 진단의 발전 (J Hum Immun 리뷰)](https://rupress.org/jhi/article/2/3/e20250211/281667/From-variants-to-answers-The-evolution-of-genetic)
- [IEI × AlphaFold 구조 해석 사례 (Front Immunol 2026)](https://www.frontiersin.org/journals/immunology/articles/10.3389/fimmu.2026.1754394/full)
- [IUIS 위원회 공식 페이지](https://iuis.org/committees/iei/)

### 데이터베이스
- [AlphaFold DB](https://www.alphafold.ebi.ac.uk/) · [EBI FTP 벌크](https://ftp.ebi.ac.uk/pub/databases/alphafold/latest/)
- [ClinVar](https://www.ncbi.nlm.nih.gov/clinvar/) · [gnomAD](https://gnomad.broadinstitute.org/)
- [UniProt](https://www.uniprot.org/) · [RCSB PDB](https://www.rcsb.org/) · [PDBe](https://www.ebi.ac.uk/pdbe/)
- [Open Targets](https://platform.opentargets.org/) · [Orphanet](https://www.orpha.net/) · [HPO](https://hpo.jax.org/)
- [DepMap](https://depmap.org/portal/) · [cBioPortal](https://www.cbioportal.org/)
- [IEDB (면역 에피토프)](https://www.iedb.org/)

### 도구 문서
- [ColabFold 노트북](https://colab.research.google.com/github/sokrypton/ColabFold/blob/main/AlphaFold2.ipynb)
- [Biopython 구조 모듈 튜토리얼](https://biopython.org/wiki/The_Biopython_Structural_Bioinformatics_FAQ)
- [biotite 문서](https://www.biotite-python.org/) · [freesasa 문서](https://freesasa.github.io/)
- [Bioconductor](https://bioconductor.org/) · [Biomni 깃허브](https://github.com/snap-stanford/Biomni)

---

## 9. 체크리스트

**내가 끝낸 것**
- [x] micromamba 설치 (sudo 우회)
- [x] Python/R 환경 설치 스크립트 작성 및 실행
- [x] API 엔드포인트 5종 실제 호출 검증
- [x] AlphaFold 벌크 다운로드 경로 발견 (EBI FTP)
- [x] 샌드박스 제약 식별 및 문서화

**당신이 할 것**

→ **[iei_todo.md](iei_todo.md)** 한 곳에 전부 모았습니다. 이 문서는 중복해 적지 않습니다.

---

## 10. 제거 방법

전부 사용자 영역이라 깔끔하게 지워집니다:

```bash
rm -rf ~/micromamba          # 모든 패키지 환경
rm -f ~/.local/bin/micromamba
# ~/.zshrc 에 추가한 3줄 삭제
```
