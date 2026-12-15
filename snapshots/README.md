# snapshots — 보존되지 않는 기록의 주 1회 스냅샷

왜 하는지는 [permanence-screen.md](../permanence-screen.md) §3·§6에 있다. 한 줄로: **발행자가 과거판을 남기지 않는 출처만 모은다.**
FAERS·ClinVar처럼 과거를 통째로 내려받을 수 있는 출처는 여기 넣지 않는다 — 모아도 자산이 되지 않는다.

## 무엇이 도는가

| 작업 | 대상 | 산출 | 비용 |
|---|---|---|---|
| `snapshot.py` | `sources.tsv`의 URL (기관 권고 API·FDA 표·상용 패널 페이지) | `log/sources.tsv`에 한 줄씩, `archive=1`이면 본문을 `blobs/<sha256>.gz`에 | 1분 미만 |
| `repo_liveness.py` | `seed/repos_*.tsv`의 저장소 4,050개를 GitHub API로 재고 | `log/repos/<날짜>.tsv.gz` 한 판 | 10~20분 |

주 1회 월요일 03:00 UTC에 Actions가 돈다(`.github/workflows/snapshot.yml`, **main 브랜치에 있다** — `schedule`은 기본 브랜치에서만 발화한다).
결과는 `study/free-topics`에 자동 커밋된다. Claude는 진행을 보지 않는다.

## 출처를 더하려면

`sources.tsv`에 한 줄 더한다: `id`(영문 소문자·하이픈) `archive`(1이면 본문 보관) `url` `note`.
**`archive=1`은 공문서·공개 API에만 쓴다.** 이 저장소는 공개라, 남의 저작물 본문을 그대로 두지 않는다. 상용 페이지는 `0`으로 해시만 남긴다.

## 로그 읽는 법

- `log/sources.tsv` — `sha256`이 바뀐 날이 그 출처가 개정된 날이다. `status`가 비정상이면 URL을 고친다.
- `log/repos/*.tsv.gz` — 날짜 사이 `status` 404 증가분이 소멸, `archived=True` 증가분이 동결이다.
- 기준선은 `seed/repos_2026-12-13.tsv`(선행연구 탐색 1단계, 4,050개). 그날의 단면이 시계열의 0번 점이다.

## 첫 실행에서 확인할 것

FDA·PharmGKB·상용 패널 URL은 로컬에서 차단되거나 404였다(2026-12-15). Actions 네트워크에서는 다를 수 있다.
첫 판의 `log/sources.tsv`에서 `status`가 200이 아닌 줄을 골라 URL을 고친다. 고치기 전까지 그 출처는 빈 줄만 쌓인다.
