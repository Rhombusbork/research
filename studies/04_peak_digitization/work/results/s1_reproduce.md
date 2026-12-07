# S1 판정 — 주제 04

**판정: 중단(막힘). 폐기는 아니다.** 저장소를 찾지 못했다. **사용자 한 동작으로 풀린다.**

## 찾지 못했다 — 시도한 경로 전부

| 경로 | 결과 |
|---|---|
| bioRxiv 초록 (API) | **링크 없음.** `github`·`gitlab`·`zenodo`·`http` 문자열이 초록에 없다 |
| bioRxiv 전문 HTML·PDF | **HTTP 403** (Cloudflare). Data/Code Availability 문장을 읽을 수 없다 |
| **Europe PMC** | 프리프린트는 색인됨(`PPR1381475`)이나 **`isOpenAccess=N`, pmcid 없음** → 전문 없음 |
| GitHub 저장소 검색 | `PEAK pharmacokinetic extraction` total=**0** · `pharmacokinetic extraction articles knowledgebase` **0** · `PEAK in:name pharmacokinetic` 1건(무관한 Python 게임) · `pharmacokinetic digitization LLM` **0** |
| Zenodo 검색 | 3개 질의 모두 무관한 결과만 |

검색일: 2026-12-07 [근거].

**저자:** Xu X · Engel N · Kapeljushnik O · Li O · Dumond J · Tropsha A · Cottrell M · DeLuca M.
(Tropsha·Dumond·Cottrell은 UNC 소속으로 보인다 [추론, 기억상·미확인])

## 이것이 뜻하는 것

논문은 **"오픈소스 · FAIR · CC0"**이고 **"라이선스나 접근 문제 없이 즉시 쓸 수 있다"**고 적었다 [근거, 초록].
그런데 게시 **9일 뒤에도 저장소가 발견되지 않는다** [근거, 위 표].

세 가능성이 있다 [추론]:
1. Data/Code Availability에 주소가 있고 **전문이 403이라 내가 못 읽는다** ← 가장 가능성 높다
2. 저장소가 비공개이거나 아직 공개되지 않았다
3. 기관 내부 호스팅이라 공개 검색에 안 걸린다

## ★ 막힘을 푸는 한 동작 (사용자)

브라우저로 아래를 열어 **Data/Code Availability 절**의 주소를 알려주면 S1을 바로 재개한다.

```
https://www.biorxiv.org/content/10.64898/2026.11.28.769914v1
```

PDF를 받아 `studies/04_peak_digitization/work/data/peak_preprint.pdf`에 두어도 된다
(**커밋하지 않는다** — 내려받은 논문 원문은 커밋 금지).

## 비용 판정: 여전히 미확정

PEAK는 캡션·본문을 LLM으로 읽어 그림을 분류한다 [근거, 초록].
저장소를 못 봤으므로 **모델·토큰 사용량을 알 수 없다** [모름].
**이 주제를 "$0"으로 분류한 것은 아직 근거가 없다.**

## 공통 장애물에 대한 추가 사실 — S3·S4가 더 깊이 막혔다

주제 02 작업에서 확인된 것을 여기에 옮긴다 [근거]:

- PK-DB의 관측 PK 값은 **쿼리 문법 문제가 아니라 `licence: "closed"` 게이트로 보인다** [추론]
- `studies/<sid>/`는 `outputset.outputs`로 **output PK 목록을 준다**(Wu2014 508개)
  그런데 `outputs/<pk>/`는 **404**, 모든 리스트 필터는 **count=0**, `files`는 **빈 배열**
- CYP2D6 유전형 보유 13개 연구 **전부** `licence: closed`

→ S3·S4는 PK-DB 관측값을 전제한다. **저장소를 찾아도 이 벽이 남는다.**
우회 경로는 **원 논문에서 직접 값을 읽는 것**이고, 그러면 PEAK의 용도와 겹친다
(PEAK가 바로 그 일을 하는 도구다) — 설계를 다시 생각해야 한다 [추론].

## 뜻밖의 수확: 인접·경쟁 자원

Zenodo·EPMC 검색에서 나왔다 [근거]:
- **Pharmacokinetic Relation Extraction Database (PRED)** — Zenodo, 2024-05-13
- **Pharmacokinetic Table Cell-Type Classification and Named Entity Recognition** — Zenodo, 2026-07-26

둘 다 **표에서 PK 정보를 뽑는 자원**이다. PEAK는 **그림**을 다루므로 직접 경쟁은 아니지만,
"표는 이미 되어 있다"는 뜻이라 PEAK의 기여 위치를 좁힌다 [추론]. S2에서 확인할 가치가 있다.

## 다음 세션(S2)이 알아야 할 것

1. **저장소 주소가 없으면 S2를 시작하지 마라.** 사용자에게 위 한 동작을 요청하는 것이 먼저다
2. 주소를 얻으면 S1의 나머지(재현·비용)를 먼저 끝낸다.
   대조할 수치: 논문 153편 → 기록 **217건**, 정확도 선형 **95.1%** / 로그 **87.3%** / 전체 85.7%, r > 0.93
3. **설계 재검토가 필요하다.** S3·S4가 PK-DB 관측값에 걸려 있는데 그것이 비공개다.
   대안: (a) PK-DB `timecourse_count`가 있는 연구의 **원 논문 그림**을 정답지로 쓴다 —
   단 그러면 정답지를 사람이 만들어야 한다 (b) PRED 등 표 기반 자원을 정답지로 쓴다
   (c) 주제를 접고 02·03번에 집중한다
4. 세 자원(PRED, PK Table Cell-Type, PEAK)의 관계를 정리하면 그 자체로 S2의 산출물이 된다
