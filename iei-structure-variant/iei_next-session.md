# 다음 세션에서 할 일 — iei (IEI 복합체 결합면)

**이 문서만 읽고 시작할 수 있게 쓴 인수인계.** 2026-12-13 작성.
다른 연구(cpic-drift)와 섞지 않기 위해 이 연구를 별도 세션으로 넘긴다.

```bash
cd /home/neojun6007/research/.worktrees/iei-structure-variant/iei-structure-variant   # 브랜치 study/iei-structure-variant
```

판정과 수치는 [iei_report.md](iei_report.md), 설계와 사전 기준은 [iei_stage2-design.md](iei_stage2-design.md).
**설계는 고정됐다. 결과를 본 뒤 정의를 바꾸지 않는다** (변경 기록은 설계 문서 "변경 기록"에만 남긴다).

---

## 0. 먼저 확인 — 다운로드가 끝났는가

2026-12-13 세션에서 S3 mmCIF 다운로드를 백그라운드로 재개했고 **끝났다 — 3,310/3,310**
(중단 지점 129개에서 이어받음). 그래도 아래 한 줄로 다시 확인하고 시작한다.

```bash
ls data/pdb_cif | wc -l     # 목표 3310 (results/2026-12-13_s2-complex-selection/download_list.txt 행 수)
pgrep -af s3_residue_interfaces   # 아무것도 안 나오면 끝났거나 죽은 것
```

- 3310 미만이고 프로세스가 없으면 **같은 명령을 다시 돌린다**(받은 파일은 건너뛴다):
  ```bash
  python3 -u scripts/s3_residue_interfaces.py fetch --sel results/2026-12-13_s2-complex-selection
  ```
- 빈 파일(0바이트)은 "RCSB에 없음(404)" 표시다. 정상이다.
- `data/pdb_cif/`·`data/pdb_sifts/`는 git 제외다. 커밋되지 않는다.

## 1. S3 — 잔기별 결합면 계산 (여기서 시작)

```bash
~/micromamba/envs/bioinfo-py/bin/python scripts/s3_residue_interfaces.py compute \
    --sel results/2026-12-13_s2-complex-selection \
    --outdir results/2026-12-13_s3-residue-interfaces
```

- 환경: 공용 `bioinfo-py` (biotite 2.0.0 확인). 저장소 `.venv`에는 biotite가 없다.
- 계산 스크립트는 15개 항목으로 시험만 했다 — **아직 결과가 아니다.**
- 산출: `residue_interfaces.tsv`, `entry_log.tsv`.
- 규칙(설계 §S3 고정): 조립체 1, 물·리간드·수소 제외, 상대 사슬 중원자 ≤ 4.5 Å,
  SIFTS 구간 안에서 `label_seq_id` → UniProt 번호 선형 이동.
  1차 결합면 = `iface_protein` 또는 `iface_na` (`iface_homo`는 민감도 S-d에만).
- 끝나면 `results/2026-12-13_s3-residue-interfaces/README.md`에 스크립트 경로·실행 명령·건수를 적고,
  스크립트와 결과를 **한 커밋**으로 묶어 `study/iei-structure-variant`에 커밋·push한다.

**볼 것:** 수신 실패 항목 수, UniProt 번호로 못 옮긴 사슬 비율, 구조 영역 R에 들어온 잔기 수(유전자별).
R이 S1 병원성 잔기 3,769개 중 몇 개를 덮는지가 H1의 실질 표본 크기다.

## 2. S4 — AlphaFold 단량체 RSA·pLDDT

이미 받은 `data/structures/`(457유전자, 185 MB)로 계산한다. `scripts/map_variants_structure.py`가
같은 일을 하므로 재사용·확장한다. 기준: RSA 0.25로 묻힘/노출 분리.

## 3. S5 — 1차 검정 H1 (한 번만)

- H1: 구조 영역 안에서 **노출도를 맞추면** 병원성 잔기는 결합면에 농축된다. 공통 OR > 1.
- 층화: 유전자 × 노출 층. Mantel–Haenszel 공통 OR + 95% CI. 음성 대조(양성만 있는 잔기) OR ≈ 1 확인.
- 판정은 설계 §6에 미리 적혀 있다. **CI가 1을 포함해도 보고 가치가 있는 결과다** — 그때의 결론은
  "IEI 병원성 변이의 구조적 특이성은 대부분 위치 효과".
- Y=0은 구조 영역 안의 **그 밖의 모든 잔기**다(양성만 있는 잔기만이 아님).
- 병원성 잔기 = IUIS 유전자의 모든 ClinVar P/LP 잔기(3,769). IEI 맥락만 쓰는 것은 민감도 S-f.
- **H2(GOF/LOF 결합면 차이)는 탐색적으로 낮췄다.** BH-FDR 집합에서 빼고, PSEN1 포함·제외를
  둘 다 보고해 같은 방향일 때만 해석한다.
- 1차 검정을 돌리기 전에 ClinVar 전사체 번호 보정(설계 변경 기록 2026-12-13 두 줄)이
  S1 패널에 적용돼 있는지 확인한다.

## 4. S6 — 민감도 S-a~e, 그리고 S5와 같은 폴더에

---

## 이 세션에서 하지 말 것

- **다른 연구 파일을 건드리지 않는다.** 커밋 전에 `git status`가 `iei-structure-variant/` 아래만
  보이는지 확인한다(이 워크트리에는 분기 이전 커밋 때문에 다른 연구 파일도 보인다).
- main으로 merge하지 않는다. push는 `study/iei-structure-variant`로만.
- 서브에이전트(Agent/Task)는 훅이 막는다. `web-fetch`만 예외다. 직접 Bash·grep으로 한다.
- 분석이 끝나면 스크립트와 결과를 직접 다시 읽어 검토한 뒤 커밋한다(입력 건수, 분모, 결측 처리,
  보고 숫자가 출력과 일치하는지).

## 사용자가 해야 하는 것 (대신 할 수 없음)

[iei_todo.md](iei_todo.md) 1~4번이 그대로 남아 있다. 그중 S3~S5를 막는 것은 **없다.**
- 1·2번(셸 설정·설치 확인): 안 해도 위 명령은 절대경로라 돈다.
- 3번(Undermind 선행연구 검색): 0단계 공백 검증의 마지막 한 칸. **결과가 나오기 전까지 H1 결과의
  신규성은 [모름]이다.** 분석 자체는 막지 않는다.
- 4번(IUIS 508개 목록): 현재 478/508. 누락 31개는 OMIM 없는 행이라 파서가 구조적으로 못 본다.
