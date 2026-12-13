# 다섯 번째 키 정규화 결함 수정 후 전면 재계산 (개선 1)

## 무엇을 고쳤나
권고표의 **`HLA-B/HLA-A Allele Status` 열이 키에서 빠져 있었다.** 헤더가 `Phenotype`으로 끝나지 않아
`i_ph` 필터가 놓친다. 그 결과 같은 (표현형, 활성점수) 키를 여러 행이 가리키고 **마지막 행만 남았다**.

2021-06-14에 CPIC가 `No HLA*B15:02 result` 층을 더하자 마지막 행이 바뀌어
phenytoin·fosphenytoin에서 **가짜 등급 변경 2,184건**(환자 비율 100%·36.6%)이 나왔다.
층별로 비교하면 **실제 변경 0건**이다. 종전 분석은 이를 '구조 개편 의심' 깃발로 제외해 결론은
지켜졌지만, 근거가 틀렸다 — 구조 개편이 아니라 키 충돌이었다.

**수정:** 시트를 대립유전자 상태 층으로 쪼갠다(`<시트> | <allele status>`). 한쪽 릴리스에만 있는
층은 양끝 공통에서 빠지므로, 추가된 층은 '변경'이 아니라 '추가'로 센다(기존 분모 규칙과 같다).
스크립트 5개의 `read_rec`에 모두 같은 `stratum()`을 넣었다.

충돌 검사 결과 이 결함이 닿는 약물은 **phenytoin·fosphenytoin 둘뿐**이다
(2026-10-26 전 약물 109개 스캔, 충돌 시트 4개).

## 함께 확인한 것 — '구조 개편' 깃발에 참양성이 없다
| 깃발 | 실제 정체 |
|---|---|
| 2021-06-14 phenytoin·fosphenytoin 4건 | **키 충돌 인공물.** 층별 비교 시 변경 0건 |
| 2022-09-14 rasburicase 1건 | **문구 일괄 축약.** "contraindicated; alternatives include allopurinol" → "avoid use". 등급 변경 1건은 진짜(indeterminate에 권고 신설). 환자 0.0166% |
| 2026-02-03 티오푸린 3건 | **표 전체 재타이핑**(오타 `intiate`·`resuced` 포함). 비-indeterminate 키 16개 중 **등급 변경 4건은 진짜**(strong→moderate) |
깃발 규칙("공통 키의 권고문 100% 교체")은 구조 개편이 아니라 **일괄 재작성**을 잡는다. 셋 다 다시 넣는다.

## 실행
```bash
cd /home/neojun6007/research/.worktrees/cpic-answer-key-drift/studies/01_answer-key-drift/work
setsid nohup bash scripts/rerun_after_keyfix.sh < /dev/null \
  >> results/2026-12-13_keyfix-rerun/run.log 2>&1 &
```

| | |
|---|---|
| 로그 | `run.log` — 단계마다 시작·종료 한 줄, 누적 초 |
| 단계별 출력 | `<단계>/…_out.txt` (종전 폴더는 건드리지 않는다 — 비교용으로 남긴다) |
| 진행 확인 | `cat results/2026-12-13_keyfix-rerun/run.log` · `ls …/DONE.txt` |
| 끝 | `DONE.txt` — 종전 값 대 새 값 대조표 + 고칠 문서 위치 |
| 재개 | 같은 명령. 끝난 단계는 `<단계>/.ok`를 보고 건너뛴다 |

## 단계
1. `rec_change_dates.py --drugs all` — 등급 변경 약물·릴리스 수 (가장 긺, 109약물)
2. `release_patient_weight.py` — 릴리스별 환자 비율·깃발 (폐기 조건 1)
3. `cpic_recommendation_drift.py` — 단일 유전자 분모
4. `cpic_multigene_drift.py` + `combine_denominator.py` — 다중 유전자 분모
5. `patient_level_impact.py` → `individual_level_validation.py` — 사람 단위
6. `synthesis_all_releases.py` — 원인 분해 (전 릴리스)
7. `rec_gap_keys.py` — 인접 비교 결손
8. `cpic_indication_divergence.py` — 적응증 분기

표현형 층(`phenotype_*`)은 이배체형표만 읽으므로 이 결함과 무관하다 — 다시 돌리지 않는다.
