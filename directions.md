# 가능한 방향성

주제를 낳는 **구조**만 적는다. 판정 기준은 `research-goals.md`. 갱신 2026-12-15.

## 1. 표준화된 자료가 계속 재생산되는 분야

형식이 고정된 자료가 정기적으로 들어오면 파이프라인 하나로 갱신마다 거둔다. 예측을 먼저 기록하고 다음 릴리스로 채점하면 순환이 없다.

| 자료원 | 형식 | 유입 |
|---|---|---|
| ClinVar | VCV/RCV XML, VCF | 웹 주 1회, 보관 릴리스 월 1회[^cv] |
| DailyMed | SPL(XML) 의약품 라벨 | 주 1,551~1,973건, 월 9,479건(2025-11~12)[^dm] |
| FAERS | 분기 7표, MedDRA PT | 분기, 비누적[^fa] |
| ClinicalTrials.gov | 고정 스키마 등록 | 누적 492,685건(2024-04), 단계 있는 중재연구 2025년 시작 10,261건[^ct] |
| GWAS Catalog | GWAS-SSF(2023-04~) | 요약통계 4만+, 출판 GWAS의 66%[^gw] |
| PDB | mmCIF | 2025년 16,385구조[^pdb] |
| Open Targets | 통합 표 | 분기 릴리스[^ot] |

- 한계: 고정된 것은 그릇이지 내용이 아니다. PGx 라벨 문구는 10~19년 불변이었고(`label-lag-gate.md`), CPIC 90릴리스 중 환자에 닿은 변화는 사실상 1회였다(`studies-status.md` §2). 큰 흐름일수록 이미 거두는 집단이 있다(Open Targets 자체가 그 사례).
- 다음 확인: 자료원별 "릴리스 간 의미 있는 변화 건수"(예: ClinVar VUS 재분류).

## 2. 만드는 것 자체가 효용인 분야 (창작형)

소설처럼 산출물이 소비되는 순간 가치가 생긴다. 단 과학 산출물은 틀리면 효용이 음수다. 그래서 **제작 시점에 정합성을 스스로 확인할 수 있는 것**만 이 조건에 든다.

| 유형 | 정합성 확인 | 성공 난이도 | 판정 |
|---|---|---|---|
| 오픈소스 도구 | 테스트로 가능 | 오믹스 도구 36,702개 중 28% URL 소실, 98개 중 28% 설치 실패[^mg] | 부합, 생존 어려움 |
| 큐레이션 자원·DB | 원자료 대조로 가능 | NAR DB 1,727개 출현[^im], 생존율 미확인 | 부합 (pgx-reporting이 이 형태) |
| 교육용 시뮬레이터·시각화 | 교과 지식으로 가능 | [모름] | 부합, 연구·사업 가치 낮음[추론] |
| 지식 지도·리뷰 | 인용 대조로 가능 | 선점 위험 — ai-genomics-patterns가 5배 규모 선행 리뷰에 밀림(`studies-status.md` §4) | 부합, 선점 확인 필수 |
| 통합 모델(가상 세포 등) | 실측 대조가 필요 | 525유전자·900+출처·28하위모델·1,900+매개변수[^wc] | 혼자 불가[추론] |
| 생성 설계(분자·단백질) | 합성·실험 뒤에만 | — | 불부합(습식 실험) |

- 핵심 긴장: 혼자 만들 수 있는 것일수록 남도 만든다. 효용은 "채택"에서 나오고 채택이 예술처럼 어렵다.

[^cv]: https://ncbi.nlm.nih.gov/clinvar/docs/maintenance_use/ (2026-12-15)
[^dm]: https://dailymed.nlm.nih.gov/dailymed/spl-resources-all-drug-labels.cfm (캐시 2025-12)
[^fa]: https://www.fda.gov/drugs/fdas-adverse-event-reporting-system-faers/fda-adverse-event-reporting-system-faers-latest-quarterly-data-files
[^ct]: https://classic.clinicaltrials.gov/ct2/resources/trends ; https://www.appliedclinicaltrialsonline.com/view/protocol-complexity-clinical-trial-design-evolution (AACT 2026-04)
[^gw]: https://www.ebi.ac.uk/gwas/docs/methods/summary-statistics/ ; bioRxiv 10.1101/2024.10.23.619767
[^pdb]: https://www.rcsb.org/stats/growth/growth-released-structures
[^ot]: https://community.opentargets.org/t/open-targets-platform-will-now-release-quarterly/1018
[^mg]: Mangul et al. 2019, PLoS Biol, PMC6605654
[^im]: Imker 2018, Front Res Metr Anal, 10.3389/frma.2018.00018
[^wc]: Karr et al. 2012, Cell, PMID 22817898
