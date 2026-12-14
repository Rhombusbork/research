# 결과 폴더

모든 결과는 GitHub Actions(`.github/workflows/prior-research-collect.yml`)가 만든다. 같은 명령을 로컬에서도 돌릴 수 있다.

| 폴더 | 작업 | 설정 | 실행 |
|---|---|---|---|
| `2026-12-13_top-trial/` | 1단계 시험: Nature Methods 2025-11 | `../fields/top-trial.json` | `cd ../scripts && python -I collect.py --job top-trial` |
| `2026-12-14_utility/` | 코드 효용 분류: 1단계 전 저장소 | `../fields/utility.json` | `cd ../scripts && python -I utility_axes.py ../results/2026-12-13_top ../results/2026-12-14_utility --no-push` |
| `2026-12-13_top/` | 1단계 본 실행: 1등급 9개 학술지, 2023-12-13 ~ 2026-12-13 | `../fields/top.json` | `cd ../scripts && python -I collect.py --job top` |

- 실행 요청: `../queue/<작업>.run`을 푸시. 끝나면 그 파일이 지워진다.
- 진행: `progress.md`. 결과: `summary.md`(깔때기·등급·상위 30), `ranked.tsv`(전체 순위).
- 원자료 열: `papers.tsv`(S1), `links.tsv`·`access.tsv`(S2), `repos.tsv`(S3). 재현 등급은 자동 판정이며 표본 판독 전에는 후보다.
