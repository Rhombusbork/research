# 할 일

**내가 해야 할 것만 모은 단일 목록.** 다른 문서에 중복해서 적지 않는다.
위에서부터 순서대로. 끝내면 `[x]`로 바꾼다.

---

## 지금

### - [ ] 1. 셸 설정 3줄 추가 — 1분

`~/.zshrc` 맨 아래에 붙여넣기:

```bash
export PATH="$HOME/.local/bin:$PATH"
export MAMBA_ROOT_PREFIX="$HOME/micromamba"
eval "$(micromamba shell hook --shell zsh)"
```

적용하고 확인:

```bash
source ~/.zshrc
micromamba env list          # bioinfo-py, bioinfo-r 두 개가 보여야 함
```

이걸 해야 `micromamba activate bioinfo-py`로 환경을 켤 수 있습니다.

---

### - [ ] 2. 설치 완료 확인 — 1분

```bash
micromamba run -n bioinfo-py python -c "import Bio, freesasa, biotite; print('py OK')"
micromamba run -n bioinfo-r Rscript -e 'library(biomaRt); cat("R OK\n")'
```

둘 다 OK가 나오면 환경은 끝입니다.

---

### - [ ] 3. ★ 0단계 공백 검증 — **최우선**

**이게 가장 중요하고, 가장 미루기 쉬운 일입니다.**

확인할 것: *"IUIS 508개 IEI 유전자 전체에 구조 기반 변이 분석을 체계적으로 적용한 연구가 정말 없나?"*

- [ ] [Undermind](https://www.undermind.ai/) 계정 생성
- [ ] 아래 질의들로 검색

```
systematic structural analysis of pathogenic variants across
inborn errors of immunity genes using AlphaFold

proteome-wide structural mapping ClinVar pathogenic variants
immunodeficiency gene panel

AlphaFold structure based variant interpretation IUIS
inborn errors of immunity 500 genes
```

**판정 기준**

| 결과 | 다음 행동 |
|---|---|
| 선례 없음 | ✅ 주제 A 확정 → 4번으로 |
| 1~2개 유전자 단위만 있음 | ✅ 주제 A 확정 (우리가 하려는 건 전체 패널) |
| 전체 패널 연구가 이미 있음 | ⚠️ **주제 전환** → 주제 B(희귀질환 × DepMap 암 의존성) |

결과를 [iei_report.md](iei_report.md)에 기록하세요. 어느 쪽이든 몇 달을 아낍니다.

---

### - [ ] 4. IUIS 508개 유전자 목록 확보

CSV가 세상에 없습니다. 내가 만들어야 하고, **이것 자체가 1차 산출물**입니다.

- [ ] [IUIS 2024 유전형 분류 논문](https://rupress.org/jhi/article/doi/10.70962/jhi.20250003/277390/Human-inborn-errors-of-immunity-2024-update-on-the) PDF 받기
- [ ] 표를 CSV로 변환 → `data/iuis_2024_genes.csv`

필요한 칼럼:

```
gene, disease, iuis_category, inheritance, oniro_id
```

변환은 제가 도울 수 있습니다. PDF를 `~/workspace/input/`에 넣어주시면 파싱하겠습니다.

---

### - [x] 5. AlphaFold 구조 받기 — **자동화됨. 손 댈 것 없음**

**5GB tar 다운로드는 취소했습니다.** EBI FTP 실측 18KB/s → 완료까지 2일 17시간.

대신 **필요한 478개 유전자만** 받습니다. 데이터량 약 1/20, 8개 병렬.

**폴더를 열 때마다 자동으로 조금씩 진척됩니다.** VS Code 작업(`.vscode/tasks.json`, `runOn: folderOpen`)으로 걸어뒀고, 이미 받은 파일은 건너뛰므로 몇 번을 열어도 안전합니다.

- 중단해도 **받은 건 사라지지 않습니다.** 부분 파일은 `.part`로 받고 완료 시에만 이름을 바꿔서, 깨진 파일이 남지 않습니다.
- UniProt 매핑은 캐시에 저장 → 재실행 시 API를 다시 부르지 않습니다.

수동으로 돌리거나 진행률을 보려면:

```bash
cd ~/research/.worktrees/iei-structure-variant/iei_구조기반_변이해석
python3 scripts/fetch_structures.py            # 이어받기
python3 scripts/fetch_structures.py --status   # 진행률만
```

> 자동 실행을 끄려면: 명령 팔레트 → `Tasks: Manage Automatic Tasks` → Disallow

---

## 나중 (아직 필요 없음)

### - [ ] Kaggle 계정
무료 GPU 주 30시간. **현 설계상 GPU가 필요한 지점이 없습니다.** 급하지 않습니다.
→ [kaggle.com](https://www.kaggle.com/)

### - [ ] Anthropic API 키
Biomni용. **2단계(508개 확장)부터** 필요합니다. 종량제 과금이니 미리 만들 이유 없습니다.
→ [console.anthropic.com](https://console.anthropic.com/)

### - [ ] NCBI API 키
ClinVar 호출이 많아지면 속도 제한 완화용. 508개 돌릴 때쯤.
→ [NCBI 계정](https://account.ncbi.nlm.nih.gov/)

### - [ ] 멘토 확보
0~1단계 결과를 들고 교수에게 연락. **순서가 중요합니다** — 결과를 먼저, 그 다음 연락.
근거는 [iei_explainer.md](iei_explainer.md) "출판에 대한 솔직한 전망" 참조.

---

## 내가 하지 않아도 되는 것 (에이전트가 끝냄)

- [x] micromamba 설치 (sudo 우회)
- [x] Python 환경 13개 패키지
- [x] R 4.4 + tidyverse + Bioconductor 핵심
- [x] 구조분석 3종 (freesasa·dssp·biotite)
- [x] API 엔드포인트 5종 실호출 검증
- [x] 수집 파이프라인 작성 + 5유전자 실측
- [x] AlphaFold 벌크 경로 발견

---

## 막힌 채 대기 중

| 항목 | 무엇을 기다리나 |
|---|---|
| 구조 매핑 스크립트 | 위 5번 (구조 파일) — 그 전에 미리 작성 가능 |
| 1단계 재현 (RAG1/RAG2 98.3%) | 위 4번 + 5번 |
| 2단계 508개 확장 | 1단계 통과 |
| Bioconductor 추가 패키지 | 설치 진행 중 (에이전트가 확인) |

---

## 인수인계 — workspace 허브 세션에서 넘김 (2026-12-11)

이 아래는 허브 탭에서 작업하다 넘긴 것. **앞으로 이 연구는 Alt+R 탭에서만 진행한다.**

### - [ ] A. 중복 폴더 정리 (먼저 할 것)

`~/research/iei_구조기반_변이해석/` (본체 체크아웃, `study/free-topics` 브랜치)에
구버전 사본이 남아 있다. 이 worktree 쪽이 최신이다.

| 파일 | 본체 | 이 worktree |
|---|---|---|
| 유전자 CSV | 485개 (쓰레기 포함, 구버전) | **478개 (정리됨)** ← 최신 |
| 문서 | 한글 파일명 | 영어 파일명 ← 최신 |
| `fetch_structures.py` | 없음 | **있음** ← 최신 |
| `data/wget-log` | 중단된 tar 로그 | — |

본체 쪽은 커밋돼 있으므로 git 작업이 필요하다. 두 브랜치 중 어느 쪽을 남길지 정하고 정리할 것.

### - [ ] B. IUIS 유전자 31개 누락 보완

현재 **478/508 (93.9%)**. 핵심 유전자(RAG1·RAG2·BTK·MAGT1·TLR8·NLRP3·AIRE 등)는 전부 수록 확인됨.

**원인:** `scripts/parse_iuis_pdf.py`가 OMIM 6자리를 앵커로 삼는다 → **OMIM 없는 행은 구조적으로 못 본다.**

**보완 방향:** 표 영역에서 OMIM 없는 행도 훑도록 2차 패스를 넣거나, 누락 31개를 수작업으로 채운다.
염색체 결손(`11q23del`, `Del10p13-p14`)은 유전자가 아니므로 `is_gene` 칼럼으로 분리해 둠.

### - [ ] C. micromamba 규칙화 — CLAUDE.md 수정 필요

사용자 요청: 모든 research 연구에서 공용 환경을 쓰도록 규칙화.

**상충:** 현재 `~/research/CLAUDE.md`의 분석 규칙에 **"파이썬은 `.venv`만 쓴다"** 가 있다.
이 줄을 아래 내용으로 교체해야 한다.

```
- 파이썬·R 환경은 공용 micromamba 환경을 쓴다: `bioinfo-py`, `bioinfo-r`.
  (`~/micromamba`, sudo 불필요. 생성 스크립트는 iei_setup.md 참조)
  연구별 추가 패키지가 필요하면 `micromamba install -n bioinfo-py <pkg>` 후 iei_setup.md에 기록한다.
- 환경 재현: `micromamba env export -n bioinfo-py > env-py.yml`
```

### - [ ] D. 구조 매핑 스크립트 (미작성)

`fetch_structures.py`가 구조를 받은 뒤 실행할 것. 아직 없다.
- ClinVar 병원성 변이의 잔기 번호 추출
- 그 잔기의 SASA(`freesasa`) + 2차구조(`dssp`) 계산
- 1단계 목표: RAG1/RAG2 선행 수치 98.3% / 96.2% 재현

### 환경 설치 최종 상태

| | |
|---|---|
| `bioinfo-py` | 전부 설치 (biopython·freesasa·biotite·dssp 포함) |
| `bioinfo-r` | R 4.4·tidyverse·Biostrings·AnnotationDbi·biomaRt·org.Hs.eg.db·clusterProfiler·VariantAnnotation |
| 미설치 | `depmap`(주제 B용), `ComplexHeatmap`(선택) — 필요할 때 설치 |
| 디스크 | 7.4GB |
