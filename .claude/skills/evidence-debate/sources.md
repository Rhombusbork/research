# 소스 사다리

2026-12-10 이 환경에서 HTTP 응답 코드를 직접 확인했다(아래 "확인" 열). 조회 전에 다시 확인할 필요는 없지만, 실패하면 이 표를 고친다.

## 명제 타입별 1차 소스

| 명제 | 먼저 볼 곳 |
|---|---|
| 약물-유전자 임상 권고 | CPIC API, DPWG(문헌), FDA 라벨(openFDA label) |
| 변이-표현형 연관 | GWAS Catalog v2, ClinVar, gnomAD(빈도) |
| 임상 결과·시험 설계 | ClinicalTrials.gov v2, 동료심사 논문 |
| 이상반응 신호 | openFDA FAERS (보고 편향 명시 필수) |
| PK 파라미터·모델 | PK-DB, 문헌 |
| 선행연구 유무 | Europe PMC + OpenAlex + PubMed 3곳 교차. 1곳만으로 "없다" 쓰지 않는다 |
| 도구·코드 실재 | GitHub API(스타·최근 커밋·라이선스), PyPI JSON |

## 확인된 엔드포인트

| 소스 | 엔드포인트 | 확인 |
|---|---|---|
| Europe PMC | `https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=…&format=json` | 200 |
| PubMed E-utilities | `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/esearch.fcgi?db=pubmed&term=…&retmode=json` | 200 |
| ClinVar | 같은 E-utilities, `db=clinvar` | 200 |
| ClinicalTrials.gov | `https://clinicaltrials.gov/api/v2/studies?query.term=…` | 200 |
| openFDA FAERS | `https://api.fda.gov/drug/event.json?search=…&limit=…` | 200 |
| openFDA 라벨 | `https://api.fda.gov/drug/label.json?search=openfda.generic_name:…` | 200 |
| CPIC | `https://api.cpicpgx.org/v1/gene?symbol=eq.…` (PostgREST 문법) | 200 |
| GWAS Catalog | `https://www.ebi.ac.uk/gwas/api/v2/studies?size=…` | 200 |
| PK-DB | `https://pk-db.com/api/v1/studies/?format=json` | 200 |
| OpenAlex | `https://api.openalex.org/works?search=…` | 200 |
| Crossref | `https://api.crossref.org/works?query=…` | 200 |
| DailyMed | `https://dailymed.nlm.nih.gov/dailymed/services/v2/spls.json?drug_name=…` | 200 |
| gnomAD | `https://gnomad.broadinstitute.org/api` (GraphQL POST) | 200 |
| Open Targets | `https://api.platform.opentargets.org/api/v4/graphql` (GraphQL POST; GET는 400) | 400/도달 |

## 작동하지 않은 것

| 소스 | 상태 | 대체 |
|---|---|---|
| PharmGKB API `api.pharmgkb.org/v1/...` | 000 (이 환경에서 응답 없음, 2026-12-10) | CPIC API + PharmGKB 다운로드 파일 또는 브라우저 |
| GWAS Catalog `rest/api`, `summary-statistics/api` | 410 Gone | v2 API |
| Semantic Scholar | 429 (키 없이 레이트리밋) | OpenAlex, Crossref |

## 저장소에 이미 있는 자료
`resources/`의 이전 조사 회차를 먼저 본다. 같은 질문을 다시 검색하기 전에 `grep -ri` 로 확인한다.

## 규칙
- 쿼리·DB·날짜·히트 수를 증거 원장에 남긴다. 재현 불가능한 조회는 근거가 아니다.
- API 키·토큰은 커밋하지 않는다(CLAUDE.md).
- FAERS·보고 기반 자료는 분모 없음·보고 편향을 판정문에 함께 쓴다.
