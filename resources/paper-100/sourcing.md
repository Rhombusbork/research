# 선정 기록 (재현용)

`paper-100-plan.md` §4의 규칙으로 100편을 확정한 과정. **검색식·날짜·시드·순번을 그대로 남긴다.**
한 편이라도 규칙 밖에서 들어오면 여기에 사유를 적는다. 버린 편은 `excluded.tsv`.

| 묶음 | 검색식 / 열거 경로 | 실행일 | 모집단 수 | 선정 수 | 비고 |
|---|---|---|---|---|---|
| C1 | PubMed `("reaction yield" OR "reaction performance" OR retrosynthe*) AND (benchmark OR "random features" OR baseline OR "data leakage" OR "scaffold split")`, pdat 2018–2026, sort=relevance(Best Match) 상위 20 | 2026-12-16 | 114 | 10 | 사전 점수 `bin/select.py`, 후보 원자료 `raw/C1.json`, 선정·탈락 전부 `selection.tsv`. 계획이 중심으로 기대한 Comment·반박문 계열은 이 검색식 상위 20에 들어오지 않았다 |

## 고정 난수 시드

- G(NAR 2026 Database Issue 무작위 10): seed `20261216`
- H(Europe PMC 무작위 10): seed `20261216`

## 공통 절차 (2026-12-16 기본값, 계획에 없던 것을 정함)

- **20편을 고르는 순서**: 계획에 정렬 기준이 없는 묶음은 PubMed Best Match 상위 20(재현 가능한 고정 순서).
- **사전 점수 S1~S5 판정**: 초록·메타데이터만 보고 `bin/select.py`의 정규식으로 기계 판정(R2·R3: 저자·소속은 읽지 않는다). S2는 기본 1, 초록에 실험·설비 단계가 보이면 0으로 수동 지정하고 여기 적는다. S5 = PMC 전문 존재.
- 수동 보정: C1 16위(36774523) S1=0 — 독점 사내 자료.
- **탈락군**은 `selection.tsv`의 `selected=N`. `excluded.tsv`는 전문 접근 실패로 대체된 편만.
- **네트워크 제약(2026-12-16)**: 이 세션에서 researchparasite.com(A)·Europe PMC(H·E·I)·academic.oup.com(G)을 열지 못했다. 이 묶음들은 접근이 열린 뒤에 하거나, PubMed로 대체할 때 대체 사실을 여기 적는다.
