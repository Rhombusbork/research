# 작업 기록

세션마다 아래 형식으로 **한 블록씩 추가**한다. 지우지 않는다.

```
## S<n> — <날짜>

**한 일.**
**결과.** (파일 경로와 수치)
**실패·생략.**
**판정.** (꼬리표 포함 한 줄)
**다음 세션이 알아야 할 것.**
```

---

## S1 — 2026-12-07

**한 일.** PEAK 저장소를 5개 경로로 탐색: bioRxiv 초록(API), bioRxiv 전문, Europe PMC, GitHub 저장소 검색 4종, Zenodo 검색 3종. 공통 장애물(PK-DB 관측값)의 성격을 주제 02 작업 결과로 보강.

**결과.** `work/results/s1_reproduce.md` · `work/results/s1_cost.md`
- **저장소를 찾지 못했다.** 초록에 링크 없음, bioRxiv 전문 403, EPMC는 색인했으나 `isOpenAccess=N`·pmcid 없음, GitHub 검색 total=0, Zenodo 무관
- 저자: Xu X, Engel N, Kapeljushnik O, Li O, Dumond J, Tropsha A, Cottrell M, DeLuca M
- 비용 판정 **철회**: "$0" 분류에 근거가 없다 [모름]
- 인접 자원 발견: PRED(2024), Pharmacokinetic Table Cell-Type Classification(2026) — 표 기반이라 PEAK의 그림 기여 위치를 좁힌다 [추론]

**실패·생략.** 재현(S1의 본체)을 시작하지 못했다. 저장소가 없으면 할 수 없다.

**판정.** **중단(막힘). 폐기는 아니다** [근거, 검색 5경로]. 논문은 "오픈소스·FAIR·CC0"라고 적었으나 게시 9일 뒤 저장소가 발견되지 않는다. 가장 가능성 높은 설명은 Data/Code Availability에 주소가 있고 전문이 403이라 내가 못 읽는 것이다 [추론].

**다음 세션이 알아야 할 것.** **사용자가 https://www.biorxiv.org/content/10.64898/2026.11.28.769914v1 를 브라우저로 열어 Data/Code Availability 주소를 알려주면 재개한다.** 그 전에는 S2를 시작하지 않는다. 그리고 주소를 얻어도 **설계 재검토가 필요하다** — S3·S4가 PK-DB 관측값을 전제하는데 그것이 `licence: closed`로 비공개다.
