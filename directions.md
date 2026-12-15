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
- 사례: `direction-1-faers-example.md` (FAERS — 재생산·현장 경로는 실재, 외부 모델링은 포화).
- 다음 확인: 자료원별 "릴리스 간 의미 있는 변화 건수"(예: ClinVar VUS 재분류).

## 2. 만드는 것 자체가 효용이거나, 정성·감각 요소가 큰 분야

소설처럼 산출물이 소비되는 순간 가치가 생기는 쪽. 과학 산출물은 틀리면 효용이 음수라, **제작 시점에 정합성을 확인할 수 있거나 정답이 사람의 감각인 것**만 든다.

| 유형 | 정답·정합성 | 근거·한계 | 판정 |
|---|---|---|---|
| 오픈소스 도구 | 테스트 | 오믹스 도구 36,702개 중 28% URL 소실, 98개 중 28% 설치 실패[^mg] | 부합, 생존 어려움 |
| 큐레이션 자원·DB | 원자료 대조 | NAR DB 1,727개[^im], 생존율 미확인 | 부합 |
| 지식 지도·리뷰 | 인용 대조 | ai-genomics-patterns가 5배 규모 선행 리뷰에 밀림(`studies-status.md` §4) | 부합, 선점 위험 |
| 교육용 시뮬레이터·시각화 | 교과 지식 | 효용 근거 [모름] | 부합, 연구·사업 가치 낮음[추론] |
| **후각(향) 예측** | 사람 패널 | GNN이 전향 400분자에서 패널 중앙값보다 패널 평균에 가까움, 독립 재현 있음, 저자 일부가 Osmo 소속[^pom] | 근거 가장 강함. 효용은 향료 제품을 거쳐야 생김 |
| **미각(쓴맛·단맛) 예측** | 사람 패널·문헌 | 쓴맛 918/비쓴맛 1,510, 단맛 1,205/비단맛 1,171 분자 자료[^bs]. 소아 제형 쓴맛 차폐와 닿는다[추론] | 부합, 자료 작음 |
| 분자·세포 시각화, 형태 생성, 소리화 | 감상 | 연구 효용 근거 [모름] | 그 자체로 의미에 가장 가까움, 연구 가치 낮음[추론] |
| 통합 모델(가상 세포) | 실측 대조 | 525유전자·900+출처·28하위모델[^wc] | 혼자 불가[추론] |
| 생성 설계(분자·단백질) | 합성·실험 뒤 | — | 불부합(습식 실험) |

- 감각 분야의 긴장: 정답지가 사람 패널이라 비싸고 잡음이 크다. 모델은 패널 간 일치도를 넘어설 수 없다[추론].
- 공통 긴장: 혼자 만들 수 있는 것일수록 남도 만든다. 효용은 채택에서 나오고 채택은 예술처럼 어렵다.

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
[^pom]: Lee et al. 2023, Science 381:999–1006, "A principal odor map unifies diverse tasks in olfactory perception"
[^bs]: Tuwani et al. 2019, BitterSweet, PMC6509165
