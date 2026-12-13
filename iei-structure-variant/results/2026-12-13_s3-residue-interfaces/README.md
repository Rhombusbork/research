# 2026-12-13 · 2단계 S3: 잔기별 결합면 계산

규칙: [iei_stage2-design.md](../../iei_stage2-design.md) "S2·S3 규칙" (커밋 `23335d2`, 구조 메타데이터를 받기 전에 고정).
조립체 1, 물·리간드·수소 제외, 상대 사슬 중원자 ≤ 4.5 Å, SIFTS 구간 안에서 `label_seq_id` → UniProt 선형 이동.

```bash
cd .worktrees/iei-structure-variant/iei-structure-variant
python3 scripts/s3_residue_interfaces.py fetch --sel results/2026-12-13_s2-complex-selection      # mmCIF + SIFTS 내려받기
~/micromamba/envs/bioinfo-py/bin/python scripts/s3_residue_interfaces.py compute \
    --sel results/2026-12-13_s2-complex-selection --outdir results/2026-12-13_s3-residue-interfaces
```

환경: 공용 micromamba `bioinfo-py` (biotite 2.0.0). 저장소 `.venv`에는 biotite가 없다.
실행 시간 297초(3,310항목). 원자료 `data/pdb_cif/`(3,310), `data/pdb_sifts/`(3,310)는 git 제외다.

## 결과 (스크립트 출력)

| 항목 | 수 |
|---|---|
| 내려받은 항목 | 3,310 / 3,310 (0바이트=404 없음) |
| 계산 성공 | 3,296 (99.6%) |
| 건너뜀: 조립체 원자 > 400,000 | 8 (`6LA5 6LA6 7C9W 7VY5 7VY6 8B8R 8JG5 9TF0`) |
| 건너뜀: 유전자 사슬을 UniProt 번호로 못 옮김 | 6 (`1YMM 5BW7 5JZI 6OKP 8DOK 8X3S`) |
| 구조 영역 R 잔기 | 155,785 (376유전자) |
| 1차 결합면 잔기 (`iface_protein` 또는 `iface_na`) | 24,767 (301유전자) |
| ├ 단백질 상대 | 22,143 |
| ├ 핵산 상대 | 3,009 |
| └ 동종 결합면 (1차에서 제외, 민감도 S-d용) | 12,026 |

- 400,000 원자 상한은 설계 규칙이 아니라 메모리 보호 장치다(스크립트 머리말에 기록). 건너뛴 14개 항목으로
  구조를 **전부** 잃은 유전자는 없다: 가장 비율이 큰 CD55도 19항목 중 5항목만 빠지고 R 잔기 255개가 남는다.
- R이 S1 병원성 잔기 3,769개 중 **2,777개(73.7%, 236유전자)** 를 덮는다. 그중 1차 결합면은 462개다.
  이 수가 H1의 실질 표본 크기다.

## 스크립트 수정 (결과에 영향 없음)

파트너 사슬을 식별하는 집합 내포에서 `unit[pm]`(최대 40만 원소 배열)을 이웃 원자마다 다시 슬라이스하고 있었다.
단위 인덱스(`np.searchsorted`)로 벡터화하고 이웃 조회를 두 번에서 한 번으로 줄였다. 출력 정의는 그대로다.

## 파일

| 파일 | 내용 |
|---|---|
| `residue_interfaces.tsv` | (유전자, UniProt 위치)별 구조 영역 포함 여부, 결합면 종류, 관측 항목 수, 단백질 상대 목록 |
| `entry_log.tsv` | 항목별 처리 상태와 조립체 원자 수 |
