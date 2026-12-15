# 이어가기 — 주제 03. PK 문헌의 유전형 보고 재사용성

새 세션에서 아래를 그대로 붙여넣는다.

---

```
브랜치 study/free-topics 로 체크아웃하고,
studies/03_pgx_reporting_reusability/CONTEXT.md, PLAN.md, NOTES.md 를 먼저 읽어.
진행 표에서 다음 세션을 찾아 그 세션만 끝까지 수행하고, 끝나면 NOTES.md에 기록 블록을 추가하고, 진행 표를 갱신해.
내 폴더 밖의 파일은 건드리지 마. 커밋은 내가 할게.

배경이 필요하면 topics/02_pgx_reporting_reusability.md 를 읽어.
근거 꼬리표는 항상 붙이고, 비판은 내가 요청할 때만 해.
```

---

## 진행 표

| 세션 | 내용 | 상태 | 산출물 | 판정 |
|---|---|---|---|---|
| S1 | 큐레이터가 형식을 바꾸는가 (생사 판정) | **완료** | `work/results/s1_verdict.md` | **통과** — 스키마가 형식 변환을 막는다. 단 큐레이터는 단위 오류를 교정·기록한다 |
| S2 | 분류 체계 확정 | **완료** (12-15) | `work/results/s2_verdict.md`, `s2_classification_rules.md`, `s2_counts.md`, `work/data/classified_rows.tsv` | **A 199 · B 200 · C 16 · D 61.** 형식은 연구가 아니라 유전자로 갈린다. `source` 열 비노출·코멘트 8개로 S1이 꼽은 축 둘 다 폐기, 대신 `descriptions` 192개가 열렸다 |
| S3 | 분모 확정 (기질-유전자 매핑) | 대기 | `work/results/s3_denominators.tsv` | — |
| S4 | 층별 분석 (연도·저널·유전자) | 대기 | `work/results/s4_strata.tsv` | — |
| S5 | PBPK 선례와 나란히 | 대기 | `work/results/s5_comparison.md` | — |
| S6 | 데이터셋 공개 + 체크리스트 | 대기 | `work/results/dataset/` | — |

## 다음 세션(S3)이 알아야 할 것

**S1·S2 둘 다 통과했다.** 다음은 S3(분모 확정). 받아 갈 것은 `work/results/s2_verdict.md` 6절이다.

1. **분모는 유전자마다 다른 체계를 쓴다.** A 199행 중 CYP2D6은 79행뿐이고, SLCO1B1·ABCB1에는 CPIC 활성값이 없다
2. **변이 수준 61행(D)을 버리지 않는다.** 수송체에서는 그 표기가 표준이다 — 네 번째 형식으로 센다
3. **10건 대조는 `work/data/study_descriptions.tsv`로 바로 한다.** 논문 전문이 필요 없다 (서술문 192개 / 연구 48개)
4. **S6은 설계를 바꿔야 한다.** 85개 연구 전부 `licence: closed`(`access: public`) — 원 행 재배포 불가, 파생 분류표만

이미 확정된 것 (다시 세지 않는다):
- `pkdata/groups` 20,727행 전량 집계 완료. 유전형·표현형 **476행 / 85연구 / 11,059명**
- PK-DB 전체 803 studies 중 유전형 보유 85개 → **10.6%**
- CYP2D6은 **범주(137행·31연구)가 디플로타입(85행·13연구)의 2.4배**
- `*-not-reported` 정식 어휘 사용 **0건**, `NR` 4행뿐 (S2에서 확정)
- **`source` 열은 API에 없다** (S2 전수 확인). "본문/표/그림" 축은 포기한다
- **큐레이터 코멘트는 85개 연구에 8개뿐**(5개 연구). 교정 빈도 축은 성립하지 않는다
- 1차 자료가 이미 저장소에 있다: `resources/lit-sweep/round2/pkdb_genotype_rows.tsv`

성격: **자원·메타연구다.** 가설 검정이 아니다. 결론이 "재사용성이 낮다"로 수렴할 것이
거의 확실하므로, 기여는 **분류된 공개 데이터셋과 보고 체크리스트** 쪽에 둔다 [추론].

