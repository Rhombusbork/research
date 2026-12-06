# 이어가기 — 주제 04. PEAK 디지타이즈 검증과 파라미터 전파

새 세션에서 아래를 그대로 붙여넣는다.

---

```
브랜치 study/peak-digitization 로 체크아웃하고,
studies/04_peak_digitization/PLAN.md 와 RESUME.md 를 읽어.
진행 표에서 다음 세션을 찾아 그 세션만 끝까지 수행하고, 끝나면 커밋하고 진행 표를 갱신해.

배경이 필요하면 topics/03_peak_digitization_validation.md 를 읽어.
근거 꼬리표는 항상 붙이고, 비판은 내가 요청할 때만 해.
```

---

## 진행 표

| 세션 | 내용 | 상태 | 산출물 | 판정 |
|---|---|---|---|---|
| S1 | PEAK 저장소 찾기 + 재현 (생사 판정) | **대기** | `work/results/s1_reproduce.md` | — |
| S2 | 대상 논문 집합 (생사 판정 2) | 대기 | `work/data/target_papers.tsv` | — |
| S3 | 추출과 일치도 | 대기 | `work/results/s3_concordance.tsv` | — |
| S4 | **하류 파라미터 전파 (핵심)** | 대기 | `work/results/s4_propagation.tsv` | — |
| S5 | 로그 축 열화 기전 (선택) | 대기 | `work/results/s5_logaxis.md` | — |
| S6 | 쓰기 | 대기 | `work/results/draft.md` | — |

## 다음 세션이 알아야 할 것

**S1의 첫 작업은 PEAK 저장소 주소를 찾는 것이다.** 논문에 "오픈소스·FAIR·CC0"라고만
적혀 있고 주소를 확인하지 못했다. bioRxiv 전문은 HTTP 403이므로 API로 초록만 받을 수 있다.

이미 확인된 사실 (다시 조사하지 않는다):
- PEAK 보고값: 테노포비르 논문 **153편 → 곡선 기록 217건**,
  정확도 선형 **95.1%** / 로그 **87.3%** / 전체 85.7%, 문헌값 대비 **r > 0.93**
- **테노포비르는 PK-DB에 없다** → 교집합 설계는 0이다. PEAK를 PK-DB 약물에 **새로 돌려야 한다**
- PK-DB: studies 803 · 물질 800종 · output 합 132,170 · output 300+ 물질 81종
- 후보 약물 output: 카페인 9,396 · 파라세타몰 7,695 · 미다졸람 4,201 ·
  오메프라졸 2,683 · 덱스트로메토르판 2,472 · 코데인 2,462
- **엔진은 변수가 아니다**: mapbayr 대 NONMEM이 4,000 프로파일에서 **98% 동일**,
  불일치 10% 초과 **1% 미만**. 그래서 S4는 도구를 하나만 쓴다
- 질문 1·2는 포화 장르다: DigitizerBench(2026) · PlotGround(2026) ·
  멀티모달 LLM 차트 추출 벤치마크(2026). **질문 3(파라미터 전파)만 독립 기여다**
- DigitizerBench 참고값(FPC-NRMSE, 낮을수록 좋음): WebPlotDigitizer 0.164 ·
  PlotDigitizer Pro 0.097 · LinePilot 확장 0.081 · Engauge 0.790

**비용 주의:** 이 주제는 "$0"으로 분류했지만 **PEAK가 그림 분류에 LLM을 쓴다.**
S1에서 비용을 세기 전까지 $0이라고 단정하지 않는다 [모름].

## 다른 주제 브랜치

| 브랜치 | 주제 |
|---|---|
| `study/cyp2d6-activity` | 02. CYP2D6 활성체계 심판 |
| `study/pgx-reporting` | 03. PK 문헌의 유전형 보고 재사용성 |
| `study/peak-digitization` | 04. PEAK 디지타이즈 검증 (이 브랜치) |
