# 희귀질환 유전체 (rare-disease-genomics)

`field-scoring-plan.md` §10 심층 평가를 희귀질환 유전체에 적용한 폴더. 정밀종양학(`../precision-oncology/`)과 비교하는 것이 목적. 2026-12-16 생성.
후보 선정 경위: `../applied-omics-fields/` 표의 A01.

| 파일 | 내용 |
|---|---|
| [vs-precision-oncology.md](vs-precision-oncology.md) | **처음 읽을 문서.** 9단계를 정밀종양학과 나란히 — 리뷰 고정, 직관 설명, 도구·자원·값, 사례, 빈도, 유형, 조건 대조와 결론 |
| [cases.md](cases.md) | 분석만으로 실린 사례 32건(공개 12 · 혼합 2 · 기관 자료 4 · 신청 14)과 결정적인 수 유형 |
| `survey/` | 체계 표본(`sample*.tsv`, 손 판정 `sample_labels.tsv`, 이중 판정 `second_coder.tsv`), 사례 검색식 `queries.tsv`와 결과 `Q1~Q4.tsv`, `expand_classified.tsv` |
| `prior-art/` | ClinVar 답지 감사 선행연구 4축 점검(`README.md` 판정, PubMed `hits.tsv`, 웹 `web_ledger.tsv`; 스크립트 `scripts/palist.py`) |
| `scripts/survey.py` | 정밀종양학 스크립트의 희귀질환판(검색식·층·분류 낱말만 바꿈, 429 재시도 추가) |
| `anchor_hits.tsv`, `scripts/queries.tsv` | 리뷰·자원 논문 PubMed 확인 (`python3 ../applied-omics-fields/scripts/pmq.py scripts/queries.tsv anchor_hits.tsv`) |

## 결정 기록

- 기준 리뷰: Marwaha 2022 *Genome Med* (PMID 35220969). 엑솜 이후 방법만 다뤄서 기본 4단계(호출·주석·우선순위·분류)를 내가 덧붙였다 — 비교 문서 §1의 ✚ 행.
- 정밀종양학 폴더와 달리 **따로 두지 않은 것**: `tools-explainer.md`·`tools-catalog.md`·`requirements-and-costs.md`·`compute-options.md` — 비교 문서 §2~§4에 합쳤다. 환경 설치는 하지 않았다. 링크 점검은 2026-12-16에 했다(`link_check.tsv`, `scripts/linkcheck.py`): 파일 참조 56개 모두 있음(맨 파일명은 `survey/`·`prior-art/`·`../precision-oncology/` 기준), 웹 URL 9개 중 200이 6개, 403이 3개(UKB 2·All of Us 1 — Cloudflare 챌린지 응답이라 죽은 링크가 아님), 인용 PMID 41개 모두 PubMed에 있음.
- 9단계 판정 문서(`<분야>_verdict.md`)는 비교 문서 §9로 대신한다.
