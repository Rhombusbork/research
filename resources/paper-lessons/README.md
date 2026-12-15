# 논문별 교훈 데이터베이스

논문 하나마다 "무엇을 했고, 왜 통했거나 틀렸고, 우리가 얻을 교훈은 무엇인가"를 적어 둔다. 주제를 고를 때 `research-pitfalls.md` §8 점검표와 함께 본다.

| 파일 | 내용 |
|---|---|
| `lessons.yaml` | **원본.** 항목을 여기에만 추가·수정한다 |
| `paper-lessons.md` | 읽는 판(목록, 점검표 항목별, 단계별, 항목 카드). `build.py`가 만든다 |
| `paper-lessons.tsv` | 거르기·정렬용 평면 표. `build.py`가 만든다 |
| `build.py` | 필드 검사 후 위 두 파일을 만든다: `python3 build.py` |
| `candidates/retractions_honest_error.tsv` | 다음에 교훈을 쓸 후보: Retraction Watch에서 약리·독성·유전 분야 철회 중 정직한 오류 사유(자료·분석·방법 오류, 재현 불가 등)가 붙은 2,031건 |
| `candidates_rw.py` | 위 후보 목록을 만드는 스크립트(Crossref 공개 CSV 입력) |
| `fetch_notices.py` | 후보 다음 묶음의 철회 공지 본문을 PubMed·PMC에서 한 번에 받아 `candidates/notices.tsv`에 쌓는다 |

## 항목 필드

`id` · `kind`(성공·실패·메타연구·조언·선점) · `cite` · `ids`(DOI·PMID) · `stage`(주제 선택·자료·분석·코드·검증·출판) ·
`did`(한 일) · `data`(맞붙인 자료) · `result`(수치, 출처 그대로) · `why`(통한·틀린 이유) · `lessons`(교훈 1~4개, 행동으로 쓴다) ·
`checklist`(점검표 번호) · `advice`(조언 번호) · `evidence`(원문 확인·초록·검색 요약·이 저장소 기록) · `checked`(확인일)

## 추가하는 법

- Claude에게 "논문 교훈 추가해줘: <DOI 또는 제목>"이라고 하면 초록·철회 공지를 읽고 항목을 써서 `build.py`를 돌린다.
- 후보 목록에서 묶음으로 추가할 때는 "철회 후보 20개 교훈 추가해줘"처럼 개수를 정한다. 철회 공지만 읽으므로 한 건당 비용이 작다.
- 원문을 읽지 않은 항목은 `evidence`에 그대로 밝힌다.

## 어디서 늘리나 (2026-12-15 측정)

- **철회 공지는 수확이 적다.** 정직한 오류 후보 40건의 공지를 PubMed·PMC에서 받았더니 본문이 있는 것 13건, 원인이 적힌 것 2건이었다. 대부분 "저자 요청으로 철회" 한 줄이다(`candidates/notices.tsv`).
- **수확이 큰 곳은 원인이 공개 분석된 사례다.** 재분석 논문, 외부 검증, 상반된 시험, 대규모 재검정이 그렇다. 2026-12-15에 이렇게 14편을 더했다.
- 다음 후보(미확인): Open Science Collaboration 2015(심리학 재현), Ioannidis 2005, Surgisphere 자료로 낸 Lancet·NEJM COVID 논문 철회(2020, 자료 출처), CCLE·GDSC 일치 논쟁 후속, IBM Watson 종양학, ClinVar 조상 편향 재분류 연구, 약물유전 GWAS 재현 연구.
