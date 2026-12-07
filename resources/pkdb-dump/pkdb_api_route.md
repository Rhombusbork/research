# PK-DB 관측값 접근 경로 — 해부 결과 (2026-12-07)

소스 저장소의 `frontend/src/api/{search,results}.ts`와 `features/search/serialize.ts`를 읽어
웹 UI의 실제 호출 구조를 알아냈다 [근거].

## 구조: 2단계 검색

```
1단계  GET /api/v1/filter/?format=json&concise=false&<필터들>
       → {"uuid": "...", "studies": N, "groups": N, "individuals": N,
          "interventions": N, "outputs": N, "timecourses": N, "scatters": N}

2단계  GET /api/v1/<endpoint>/?uuid=<uuid>&page=1&page_size=N[&ordering=][&search_multi_match=]
       endpoint 매핑:  studies·groups·individuals·interventions → 같은 이름
                       measurements → outputs
                       timecourses  → subsets  (+ data_type=timecourse)
                       scatters     → subsets  (+ data_type=scatter)
```

**바로 호출하면 0이 나오는 이유: `uuid`가 없기 때문이다.** 쿼리 문법 문제였다.

## 필터 문법 (Django 중첩, 값은 `__`로 연결)

```
studies__licence__in=open__closed
studies__pkdb_id__in=PKDB00811
outputs__measurement_type_sid__in=thalf
outputs__{substance|tissue|measurement_type|method}_sid__in=<sid>
outputs__output_type__in=output__timecourse__array
groups__id__in=0          # 군을 제외할 때
individuals__id__in=0
```
`info_nodes/?search_multi_match=<q>&ntype=<kind>` 로 sid 후보를 찾는다.

## 실측 결과

| 호출 | 결과 |
|---|---|
| `filter/` (전체) | uuid 발급. **outputs 137,480 · timecourses 6,024 · scatters 164 · studies 802 · groups 2,417 · individuals 17,240** |
| `filter/?studies__licence__in=open` | **studies 88 · outputs 14,853 · timecourses 643** |
| `groups/?uuid=…` | **count=2,417, 행 정상 수신** ✓ |
| `outputs/?uuid=…` | **count=0** ✗ |
| `subsets/?uuid=…&data_type=timecourse` | **count=0** ✗ |
| 위 둘에 `ordering`·`concise`·licence 변형 | 전부 count=0 |

## 판정

**건수는 공개되고, 군·개인·연구 행도 공개되는데, 관측값(outputs·subsets) 행만 나오지 않는다.**

가장 유력한 설명: **로그인이 필요하다** [추론]. 근거는 프론트엔드에 인증 체계가 있다는 것이다 —
`api/v1/auth/verify`, `api/v1/auth/reset`, `api/v1/me`, `api/v1/me/sessions/`, `api/v1/me/studies`,
`api/v1/me/role`, `api/v1/admin/studies/` [근거, 프론트엔드 grep].

라이선스 가설은 **기각됐다**: `licence: "open"`인 연구(PKDB00811, output_count=160)에서도 행이 0이다 [근거].

## 다음 동작 (사용자)

1. **pk-db.com 에 계정을 만든다.** 무료인지 확인 필요 [모름].
   계정이 생기면 토큰·세션으로 outputs 조회가 되는지 시험한다.
   **토큰은 커밋하지 않는다** (CLAUDE.md 5번)
2. 또는 저자(`matthiaskoenig`)에게 익명 접근 범위를 문의한다
3. 우회: **원 논문에서 직접 값을 읽는다.** PK-DB가 어차피 그 논문들에서 큐레이션했다

## 영향

| 주제 | 영향 |
|---|---|
| 02 CYP2D6 활성체계 | S4(실측 노출 대조)가 막힌다. **S2·S3는 영향 없다** |
| 03 보고 재사용성 | **영향 없다.** `groups` 행이 공개되고 그것만 쓴다 |
| 04 PEAK 검증 | S3·S4가 막힌다. 저장소 미발견과 별개의 두 번째 벽 |
