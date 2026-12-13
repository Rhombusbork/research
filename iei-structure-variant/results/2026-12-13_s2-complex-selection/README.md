# 2026-12-13 · 2단계 S2: 실험 구조 선택

규칙: `iei_stage2-design.md` "S2·S3 규칙" (커밋 `23335d2`, 메타데이터를 받기 전에 고정)

```bash
python3 scripts/s2_select_complexes.py --outdir results/2026-12-13_s2-complex-selection
```

## 결과 (스크립트 출력)

| 단계 | 수 |
|---|---|
| RCSB 후보 항목 (2026-12-13 조회) | 7,538 |
| 자격 (X-ray/EM, ≤ 4.0 Å) | 6,802 |
| 구조가 있는 유전자 | 376 |
| 결합 정보가 있는 유전자 | 300 |
| (유전자, 상대) 쌍 | 1,254 (핵산 상대 80유전자) |
| 고유 선택 항목 | 3,310 |
| 추정 용량 | 0.79 GB |

중지 기준(항목 ≤ 4,000, 용량 ≤ 15 GB) 안이라 진행했다.

## 파일

| 파일 | 내용 |
|---|---|
| `selected_entries.tsv` | 유전자별 선택 항목: 역할(contact/coverage), 상대, 해상도, 원자 수 |
| `download_list.txt` | 받을 항목 ID |
| `rcsb_meta.json` | 메타데이터 캐시. git 제외, 스크립트가 다시 만든다 |
