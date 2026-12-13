# 다중 유전자 약물을 분모에 넣는다 (다음 단계 2)

표현형 열이 2개 이상인 권고표를 같은 정의로 합성했다. 규칙은 실행 전에 보고서에 고정했다
(전이류 곱 — `cpic-drift_report.md` "다중 유전자 합성 규칙").

## 재현

```bash
cd /home/neojun6007/research/.worktrees/cpic-answer-key-drift
P=/home/neojun6007/research/.venv/bin/python; W=studies/01_answer-key-drift/work
$P -I -W ignore -u $W/scripts/cpic_multigene_drift.py \
    --rec-cache $W/data/rec_xlsx_2dates --dip-cache $W/data/dip_xlsx_cache \
    --out $W/results/2026-12-13_multigene > .../multigene_out.txt
$P -I $W/scripts/combine_denominator.py \
    --single $W/results/2026-12-12_screening-carryover \
    --multi  $W/results/2026-12-13_multigene --out $W/results/2026-12-13_multigene
```

캐시 두 개(`rec_xlsx_2dates`, `dip_xlsx_cache`)는 git 제외다. 다른 스크립트와 같은 폴더를 쓰지 않는다.

## 두 번 고친 결함 (둘 다 결과를 0으로 만들었다)

1. **이배체형 파일 색인.** CPIC 파일명은 `<유전자>_DIPLOTYPE_PHENOTYPE_TABLE.xlsx`다.
   파일명 전체를 유전자 기호로 색인해서 16개 전부 "파일 없음"이 됐다.
2. **"최신판"의 정의.** 전역 최신 날짜(2026-12-11)를 모든 파일에 넣었더니 404가 155건 났다.
   파일마다 현재 URL의 날짜가 다르다. 각 파일 자신의 현재판을 쓴다(기존 `cpic_recommendation_drift.py`와 같은 방식).

## 결과 (2022-01-28 → 각 파일의 현재판)

| | (약물×적응증) | 평가 유전형 | 지시 변경 | 등급 변경 |
|---|---|---|---|---|
| 단일 유전자 (기존) | 40 (변경 22) | 161,814 | 18,676 (11.54%) | 10,020 (6.19%) |
| 다중 유전자 (신규) | 15 (변경 15) | 34,901,695 | 1,917,286 (5.49%) | 635,168 (1.82%) |
| 합계 | 55 (변경 37) | 35,063,509 | 1,935,962 (5.52%) | 645,188 (1.84%) |

**세 번째 결함을 고친 뒤의 값이다.** 활성점수 열 정렬을 고치기 전에는 TCA 5종과 sertraline이
평가 0건이었고(그때 다중 유전자 분모가 136,495), 고친 뒤 34,901,695가 됐다. 같은 원자료에서
분모가 256배 커지면서 등급 변경 비율이 19.45% → 1.82%가 된다 — 조합 비율 지표의 성질을 보여준다.

**합계를 머리 숫자로 쓰면 안 된다.** 이유 셋:

1. **다중 유전자 10개는 서로 다른 약물이지만 유전자 표는 둘뿐이다** —
   NUDT15;TPMT(azathioprine·mercaptopurine·thioguanine)와 CACNA1S;RYR1(흡입마취제 6 + succinylcholine).
   같은 표 하나의 변화가 약물 수만큼 곱해져 들어간다.
2. **티오푸린 3약물은 100.00%다.** 42,570 유전형 전부 지시가 달라졌는데, 그중 **75.4%(32,095)가
   2022년에 `indeterminate`였던 유전형**이다. "답이 뒤집혔다"가 아니라 "답이 없던 자리에 답이 생겼다"다.
   순수 번복(양쪽 모두 확정, 등급 변경)은 azathioprine 363, thioguanine 6,219이다.
3. 넓은 기준(권고문 문자열)은 문구 손질을 포함한다. mercaptopurine은 100% 변경이지만
   **등급 변경은 0건**이다 — simvastatin 사례와 같은 함정이다.

→ 보고 가능한 수치는 **등급 변경**이고, 티오푸린은 `indeterminate` 기원을 떼고 적는다.

환자 비율(엄격 기준, 집단별 상위): thioguanine 동아시아 3.52% · 라틴 3.47% · 유럽 0.90%,
azathioprine 라틴 1.21% · 동아시아 0.77% · 유럽 0.12%.
HWE·유전자 간 독립 가정이고 Σp<1인 유전자에서는 하한이다.

평가하지 못한 (약물×적응증) 6개와 수신 실패 46건은 `multigene_summary.tsv`의 note 열,
`multigene_missing.json`에 있다.

산출: `multigene_drift.tsv`(전이별), `multigene_summary.tsv`(조합별 + 집단별 환자 비율),
`combined_denominator.tsv`, `multigene_out.txt`.
