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

> **2026-12-12 갱신 — 할 일이 바뀌었습니다.**
>
> Claude가 공개 API로 우회 검색을 마쳤습니다(PubMed, Consensus, Europe PMC 본문·프리프린트, Semantic Scholar 인용 추적). 기록은 [iei_gap-check.md](iei_gap-check.md)에 있습니다. 남은 것은 의미 기반 전문 검색(Undermind) 한 가지이고, 방법은 둘 중 하나입니다.
>
> **방법 A (권장): Undermind를 Claude Code에 연결.** 연결해 두면 다음 세션부터 Claude가 직접 검색합니다.
> 1. https://app.undermind.ai/signup 에서 무료 계정을 만듭니다.
> 2. 터미널에서 아래 두 명령을 실행합니다. 두 번째 명령이 브라우저를 열면 로그인하고 접근을 승인합니다.
>    ```bash
>    claude mcp add --transport http undermind https://mcp.undermind.ai/mcp
>    claude mcp login undermind
>    ```
>    (Undermind 공식 안내 https://undermind.ai/mcp 의 Claude Code 항목)
> 3. 새 Claude Code 세션을 열고 "Undermind로 0단계 검색해줘"라고 말합니다.
>
> **방법 B: 웹에서 직접 검색.** 아래 질의 3개를 https://app.undermind.ai 에 하나씩 넣습니다. 결과 보고서 내용을 `results/<날짜>_undermind-search/` 아래 `.md` 파일로 저장하거나 채팅에 붙여 주시면 Claude가 선별합니다.
>
> ```
> 1) Studies that systematically map pathogenic missense variants across many inborn
>    errors of immunity (IUIS) genes onto protein structures or protein complexes
>    (experimental or AlphaFold), especially protein–protein interfaces.
> 2) Analyses comparing the structural location of gain-of-function vs loss-of-function
>    missense variants specifically in immune or immunodeficiency genes
>    (e.g., STAT1, STAT3, PIK3CD, IKZF1, CARD11).
> 3) Enrichment of disease missense variants at protein–protein interfaces compared with
>    background residues in the same structured region or the same solvent exposure
>    (controlling for location effects).
> ```
>
> 판정 기준은 아래 표와 같습니다. 단, "1~2개 유전자 단위만 있음"에는 SAVI(유전자 5개, 개별 VUS 해석)도 포함해서 봅니다.

> 2026-12-12: Claude가 PubMed·Consensus로 1·2차 검색과 차별점 후보 검토를 함 → [iei_gap-check.md](iei_gap-check.md). IEI 패널을 정면으로 다룬 선행연구는 못 찾았지만, 방법론으로 새로운 후보는 없음. **결정 필요: 후보 3(IEI 복합체 결합면) 중심으로 갈지.** 아래 Undermind 검색은 여전히 필요.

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

### - [x] 5. AlphaFold 구조 받기 — **완료 (2026-12-12). 손 댈 것 없음**

`scripts/fetch_structures.py` 실행 결과: **457/478 유전자, 181.8 MB** → `data/structures/` (git 제외).

못 받은 21개:
- **RNA 유전자 5** (RMRP, RNU4ATAC, RNU7-1, SNORA31, TERC): 단백질이 없어 대상 아님.
- **파서 오류 8**: 잘린 이름(HMOX, OTUL, PSEN, IL-1R1)과 유전자가 아닌 토큰(AD, DN, GOF, T178P). → B항(파서 보완)에서 처리.
- **AF API에 없는 대형 단백질 8** (ATM, BRCA2, FAT4, KMT2A, KMT2D, LRBA, PRKDC, RANBP2): >2,700 aa라 프로테옴 tar에만 조각(F1…Fn)으로 있음. 필요하면 별도 처리.

12-11 자동 실행이 0개였던 원인: tasks.json 경로가 폴더 개명 전 이름이었고, 스크립트가 v6 PDB를 '내용이상'으로 버렸으며(첫 ATOM이 ~10KB 뒤), UniProt 요청 제한 실패를 '없음'으로 캐시했다. 셋 다 고침.

```bash
python3 scripts/fetch_structures.py --status   # 진행률
```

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

### - [x] A. 중복 폴더 정리 — **완료 (2026-12-11, 허브 세션)**

본체 체크아웃(`study/free-topics`)에 있던 구버전 사본을 제거했다.

- 커밋 `e1f5b9d` — 9개 파일 삭제, iei 폴더 외에는 건드리지 않음
- 미추적 `data/wget-log`(중단된 tar 로그) 삭제
- 내가 테스트하며 남긴 `scripts/__pycache__` 삭제
- `_hub` 링크 정상, 끊긴 심볼릭 링크 없음
- push 안 함

최신본은 이 worktree 하나뿐이다. 더 할 일 없음.

### - [ ] B. IUIS 유전자 31개 누락 보완

> 2026-12-12 갱신 (Claude)
> - 파서 중복 제거 기준을 (유전자, OMIM, 유전 양식)으로 바꿔 8행을 복구했다(STAT1 GOF 등).
> - UniProt 매핑은 HGNC로 전수 점검했다(`results/2026-12-12_gene-mapping-audit/`).
> - 2026-12-13: 파서 오류 토큰 8개 보정 완료(S0). 남은 일: PSMB10 유전 양식, TGFBR1/2 행 분리 문제. ~~파서 오류 토큰 8개를 실제 유전자로 바로잡기(GOF→PIK3CD, AD→PLCG2, HMOX→HMOX1, IL-1R1→IL1R1, PSEN/OTUL/DN/T178P는 원문 대조), IKZF1 GOF 행(OMIM NA) 추가, 후보 2를 할 경우 GOF/LOF 수작업 정리.~~ (GOF/LOF는 GLOF로 대체)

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

### - [x] D. 구조 매핑 스크립트 — **작성·1차 실행 완료 (2026-12-12)**
`scripts/map_variants_structure.py`, 결과 `results/2026-12-12_rag-structure-map/`. 아래는 원래 계획.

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
