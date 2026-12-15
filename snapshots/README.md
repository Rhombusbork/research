# snapshots — 보존되지 않는 기록의 주 1회 스냅샷

왜 하는지는 [permanence-screen.md](../permanence-screen.md) §3·§6에 있다. 한 줄로: **발행자가 과거판을 남기지 않는 출처만 모은다.**
FAERS·ClinVar처럼 과거를 통째로 내려받을 수 있는 출처는 여기 넣지 않는다 — 모아도 자산이 되지 않는다.

## 무엇이 도는가

| 작업 | 대상 | 산출 | 주기·비용 |
|---|---|---|---|
| `snapshot.py` | `sources.tsv`의 URL — 기관 권고 API·FDA 표·상용 패널·학술지 코드 공개 정책·**임상지침 목록(NICE·USPSTF)·블라인드 챌린지(CAMEO·CACHE)** | `log/sources.tsv`에 한 줄씩, `archive=1`이면 본문을 `blobs/<sha256>.gz`에 | 주 1회 · 1분 미만 |
| `new_repos.py` | 지난 7일에 **만들어진** 저장소 (주제어 8개) | `log/new-repos/<날짜>.tsv.gz` | 주 1회 · 1분 |
| `shortages.py` | 미국 의약품 품절 1,600건의 현재 상태(openFDA) | `log/shortages/<날짜>.tsv.gz` | 주 1회 · 1분 |
| `repo_liveness.py` | `seed/repos_*.tsv`의 저장소 4,050개를 GitHub API로 재고 | `log/repos/<날짜>.tsv.gz` 한 판 | 주 1회 · 10~20분 |
| `frozen/freeze.py` | CPIC 유전자 132개 구간의 AlphaMissense 점수 + 오늘의 ClinVar 기준선 | `frozen/predictions.tsv.gz`, `frozen/clinvar_baseline.tsv.gz` | **한 번만** · 30~60분 |
| `frozen/score.py` | 동결 뒤 ClinVar 에 새로 들어온 변이만으로 채점 | `log/frozen-score.tsv` 한 줄, `frozen/new/<날짜>.tsv.gz` | 매달 첫 월요일 · 20분 |

네 가지가 서로 다른 종류의 자산이다. 스냅샷은 **바뀐 날**을, 생존·신생 코호트는 **죽는 과정**을,
품절은 **시작과 해소의 시점**을, 동결 예측은 **나중에 온 정답지**를 만든다.
자세한 이유는 `frozen/README.md`와 permanence-screen §5에 있다.

품절을 넣은 이유: openFDA는 1,600건 중 `status=Resolved`가 60건뿐이다(2026-12-15 확인). 해소된 품절은 목록에서 빠지므로,
**언제 시작해 언제 풀렸는가**는 매주 받아 두지 않으면 영영 생기지 않는다. 자료원은 분야가 다르지만 판별식은 같다.

## 자동화되지 않는 것 (사용자 결정이 필요하다)

| 후보 | 왜 크론으로 못 거나 | 하려면 |
|---|---|---|
| FluSight(미국 독감 예보) 참여 | 매주 외부 저장소에 예측을 **제출**해야 한다 — 외부 공개 행위 | 사용자 승인. 걸면 정답지가 매주 자동으로 온다 |
| CACHE 챌린지 참여 | 라운드 등록과 분자 제출이 사람 손 | 공고 스냅샷으로 라운드 열리는 때를 잡고 결정 |
| 한국 HIRA 약가·MFDS 의약품 자료 | hira.or.kr 접속 거부, nedrug는 JS 리다이렉트(2026-12-15) | data.go.kr 공공데이터 API 키가 필요하다 |
| (해소됨) FDA 웹페이지 | 로컬에서는 404지만 **Actions 네트워크에서는 200**이다(첫 판에서 확인: fda-pgx-assoc 83 KB, fda-pgx-biomarkers 230 KB). 로컬 probe 결과를 믿지 않는다 | — |

주 1회 월요일 03:00 UTC에 Actions가 돈다(`.github/workflows/snapshot.yml`, **main 브랜치에 있다** — `schedule`은 기본 브랜치에서만 발화한다).
결과는 `study/free-topics`에 자동 커밋된다. Claude는 진행을 보지 않는다.

**새 작업은 YAML이 아니라 `snapshot.py`의 `extras()`에 붙인다.** main의 워크플로 파일은 고치지 않는 것이 규칙이라
(docs/commits.md 6번 예외), YAML은 `snapshot.py`와 `repo_liveness.py` 둘만 부르고 나머지 순서는 `snapshot.py`가 정한다.
같은 이유로 동결 자료는 `log/frozen/`에 쌓인다 — YAML이 `git add snapshots/log`만 하기 때문이다.

## 출처를 더하려면

`sources.tsv`에 한 줄 더한다: `id`(영문 소문자·하이픈) `archive`(1이면 본문 보관) `url` `note`.
**`archive=1`은 공문서·공개 API에만 쓴다.** 이 저장소는 공개라, 남의 저작물 본문을 그대로 두지 않는다. 상용 페이지는 `0`으로 해시만 남긴다.

## 로그 읽는 법

- `log/sources.tsv` — `sha256`이 바뀐 날이 그 출처가 개정된 날이다. `status`가 비정상이면 URL을 고친다.
- `log/repos/*.tsv.gz` — 날짜 사이 `status` 404 증가분이 소멸, `archived=True` 증가분이 동결이다.
- 기준선은 `seed/repos_2026-12-13.tsv`(선행연구 탐색 1단계, 4,050개). 그날의 단면이 시계열의 0번 점이다.
  이 4,050개는 **이미 살아남은 것들**이라 생존분석의 0일을 모른다. `log/new-repos/`가 출생일이 확실한 코호트를 따로 쌓는 이유다.
  신생 코호트의 재고는 아직 돌지 않는다 — 주당 수백 개가 쌓이므로, 1년쯤 뒤 표본을 떠서 재는 쪽이 싸다.
- `log/frozen-score.tsv` — 한 줄이 한 달. `new_variants`가 0에 가까우면 움직임 관문 탈락이다(`frozen/README.md`).

## 첫 실행에서 확인할 것

첫 판(2026-12-15) 결과: 12개 중 10개가 200, `cpnds`와 `panel-genesight`가 404 — 둘 다 상위 URL로 고쳤다.
저장소 재고는 4,016개 생존·38개 소멸(404)로 2026-12-13 단면과 일치한다.
새 출처를 더한 뒤에는 다음 판의 `log/sources.tsv`에서 `status`가 200이 아닌 줄을 다시 고친다. 고치기 전까지 그 출처는 빈 줄만 쌓인다.
