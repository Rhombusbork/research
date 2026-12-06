# 이어가기 — 주제 03. PK 문헌의 유전형 보고 재사용성

새 세션에서 아래를 그대로 붙여넣는다.

---

```
브랜치 study/pgx-reporting 로 체크아웃하고,
studies/03_pgx_reporting_reusability/PLAN.md 와 RESUME.md 를 읽어.
진행 표에서 다음 세션을 찾아 그 세션만 끝까지 수행하고, 끝나면 커밋하고 진행 표를 갱신해.

배경이 필요하면 topics/02_pgx_reporting_reusability.md 를 읽어.
근거 꼬리표는 항상 붙이고, 비판은 내가 요청할 때만 해.
```

---

## 진행 표

| 세션 | 내용 | 상태 | 산출물 | 판정 |
|---|---|---|---|---|
| S1 | 큐레이터가 형식을 바꾸는가 (생사 판정) | **대기** | `work/results/s1_curation_fidelity.tsv` | — |
| S2 | 분류 체계 확정 | 대기 | `work/data/classified_rows.tsv` | — |
| S3 | 분모 확정 (기질-유전자 매핑) | 대기 | `work/results/s3_denominators.tsv` | — |
| S4 | 층별 분석 (연도·저널·유전자) | 대기 | `work/results/s4_strata.tsv` | — |
| S5 | PBPK 선례와 나란히 | 대기 | `work/results/s5_comparison.md` | — |
| S6 | 데이터셋 공개 + 체크리스트 | 대기 | `work/results/dataset/` | — |

## 다음 세션이 알아야 할 것

**S1이 생사를 가른다.** PK-DB 큐레이터가 원 논문의 보고 형식을 변환한다면
측정 대상이 문헌이 아니라 큐레이터가 된다. 검증 표본 10건 중 3건 이상 불일치면 주제를 바꾼다.

이미 확정된 것 (다시 세지 않는다):
- `pkdata/groups` 20,727행 전량 집계 완료. 유전형·표현형 **476행 / 85연구 / 11,059명**
- PK-DB 전체 803 studies 중 유전형 보유 85개 → **10.6%**
- CYP2D6은 **범주(137행·31연구)가 디플로타입(85행·13연구)의 2.4배**
- `*-not-reported` 통제 어휘가 존재하지만 집계에 잡히지 않았다 → 사용률 0 가능성
- 1차 자료가 이미 저장소에 있다: `resources/lit-sweep/round2/pkdb_genotype_rows.tsv`

성격: **자원·메타연구다.** 가설 검정이 아니다. 결론이 "재사용성이 낮다"로 수렴할 것이
거의 확실하므로, 기여는 **분류된 공개 데이터셋과 보고 체크리스트** 쪽에 둔다 [추론].

## 다른 주제 브랜치

| 브랜치 | 주제 |
|---|---|
| `study/cyp2d6-activity` | 02. CYP2D6 활성체계 심판 |
| `study/pgx-reporting` | 03. PK 문헌의 유전형 보고 재사용성 (이 브랜치) |
| `study/peak-digitization` | 04. PEAK 디지타이즈 검증 |
