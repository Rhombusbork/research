# 시뮬레이션 코드 프레임워크로 가능한 실험 수준 / AI 없이 가능한가 / GPU 필요한가

날짜: 2026-12-10. 절차: `.claude/skills/evidence-debate`

**스크립트·재현**: 이 회차는 `evidence_query.py` 도입 이전에 수행되어 `ledger.tsv`와 `raw/`가 없다.
조회는 전부 `WebSearch`와 `WebFetch`, Europe PMC REST 1회(Cao 2022 초록)로 했고, 검색어는 아래 원장 표에 있다.
2026-12-11에 정합성 작업을 하며 `debates/`에서 이 경로로 옮겼다. 다음 회차부터는
`.venv/bin/python studies/00_debates/work/scripts/evidence_query.py --run <날짜_주제> --claim <id> --role <역할> --url <URL>` 로 남긴다.
**reviewer 미검토** — 이 회차는 검토 절차 도입 전이다.

## steelman
시뮬레이션 코드 프레임워크를 충분히 잘 구축하면, 학습된 생성모델 없이도 최근 "AI로 암 항체 발견" 류 연구에 준하는
in silico 실험이 가능하다. 그렇다면 고성능 GPU 없이도 개인 수준에서 높은 레벨의 연구가 가능하다.

## 쟁점 (하중 있는 명제)
1. (F) 최근 AI로 암 표적 항체를 de novo 설계·검증한 연구가 실재한다
2. (C) 그 성과의 원인이 생성모델이며, 물리·에너지 기반 코드로는 같은 수준에 못 간다
3. (F) AI를 쓰지 않으면 고성능 GPU가 필요 없다
4. (P) 시뮬레이션 코드만으로 "발견"이 성립한다

## 증거 원장

| 명제 | 쿼리/소스 | DB | 날짜 | 역할 | 쓴 근거 |
|---|---|---|---|---|---|
| 1 | AI designed antibody cancer 2026 de novo experimental validation | WebSearch | 12-10 | 지지 | CD93-IGFBP7 (PMID 42592032, Antibody Therapeutics 2026-04, GeoFlow 독자모델, ~10^5 후보); nanobody vs novel cancer target (bioRxiv 2026.04.13.717816, nM~sub-nM, 미심사); Origin-1 (Absci, bioRxiv 2026.01.14.699389, IL36RA EC50 12.3 nM) |
| 1 | AI-designed antibody clinical trial first-in-human 2026 | WebSearch | 12-10 | 교차(임상 단계) | BHB810 (BigHat, 2026-09-01 첫 환자, CDH17 ADC, Phase 1); ABS-201 (Absci, Phase 1/2a 투여 개시); AU-007/imneskibart (Biolojic, 2022-05 첫 환자, 계산설계 항체 최초 임상 주장) — 전부 보도·보도자료 경유 |
| 2 | Rosetta de novo binder success rate vs RFdiffusion | WebSearch | 12-10 | 지지 | RFdiffusion (Nature 2023, s41586-023-06415-8): 실험 성공률 19%, 정의=양성대조 최대반응 50% 이상 결합. 이전 Rosetta 방식은 "수만 개 서열 테스트" 필요, "several orders of magnitude" 차이 주장(저자 자체 비교) |
| 2 | Cao 2022 DOI 조회 (abstract 원문 확인) | Europe PMC API | 12-10 | 지지 | 12개 표적, 65 aa 이하 결합체, "nearly half a million computational designs", 실험 최적화 후 nM~pM. 성공률 %는 초록에 없음 |
| 2 | 반증: RFdiffusion low success rate independent | WebSearch | 12-10 | 반증 | bioRxiv 2025.02.07.636769: 생화학 검출용 기능성 결합체에서 "did not exhibit a high success rate", 표적당 5개만 시험(소표본). 메타분석 bioRxiv 2025.08.14.670059 (결합체 3,766개): "design success remains very inconsistent" |
| 2 | 교차: 블라인드 전향 벤치마크 | WebSearch | 12-10 | 교차 | AIntibody (Nat Biotechnol 2026, s41587-026-03238-6): 29기관 511개 항체, 3과제, IgG 합성 후 독립 실험실 SPR/KinExA + 개발성 5종. Challenge1 165건/25기관 중 22건(13.3%) 단일자리수 nM. "successes were exceptions that did not transfer across tasks". "Except for one model, predicting high-affinity clones from clustered HCDR3 datasets was worse than random clone picking". ProBioGen의 **단순 통계 컨센서스**가 Challenge1 3위 |
| 2 | physics-based vs AI 동일조건 head-to-head | WebSearch | 12-10 | 교차(실패) | 미발견. 가장 가까운 것은 Bioinformatics 2025 btaf129 (AF2 결합 물리기반 도구 에피토프 매핑 53%, 항체설계 50%) — 본문 미확인, 발췌 깨짐 |
| 3 | ColabFold/AF2 consumer GPU VRAM runtime | WebSearch | 12-10 | 지지 | ColabFold 논문: 소비자용 GPU 1장으로 프로테옴(1000잔기 이하) 41시간. AF2 824잔기: CPU-only ~17h vs A40 ~2.5h; 16GB P100은 1441잔기에서 19GB 할당 요구로 OOM (UCSF ChimeraX 페이지, 블로그 등급) |
| 3 | RFdiffusion GPU 요구 | NVIDIA NIM docs | 12-10 | 지지 | 최소 12GB VRAM, compute capability >7.0. 검증 카드는 H100/A100/L40S/A10G/GB200 (소비자 카드 미포함, "조건 충족시 작동" 명시) |
| 3 | MD/FEP GPU 요구·처리량 | WebSearch | 12-10 | 반증·교차 | GROMACS 공식: FEP 켜면 PME 격자 추가·비최적 커널로 성능 하락. FAU HPC: 80,289원자에서 Ice Lake CPU 노드 87.5 ns/day vs V100 153.1 ns/day. 포럼: 80K원자 A4000 ~30 ns/day ≈ CPU 32 ns/day. 5만원자급은 대규모 병렬에서도 "tens of ns/day" |
| 3 | FEP 정확도 | WebSearch | 12-10 | 교차 | FEP+ 리간드 13,732 RBFE: pairwise RMSE 1.25 [1.17,1.33] kcal/mol, 실험 재현 하한 0.91. 단백-단백 점돌연변이 208건 벤치마크 존재, RMSE 미확인. 개발사(Schrödinger) 자체 평가 |
| 4 | — | 위 전부 | 12-10 | — | 모든 사례가 합성+실측으로 종결. AIntibody는 511개를 IgG로 합성해 측정 |

## 판정

**명제 1 — 지지됨** (동료심사 + 임상 단계 교차 일치)
유도: CD93-IGFBP7 논문(동료심사, 2026-04) + 임상 진입 3건 ↓ 단일 보도가 아니라 논문·전임상·임상에 걸쳐 중복 ↓ 실재한다.
단 "AI가 발견했다"는 서술의 상당 부분이 기업 자체 평가·보도자료다(ABS-201, BHB810). CD93 논문의 "우월한 역가"도 저자 자체 결론이고 모델이 비공개여서 독립 검증 불가.

**명제 2 — 충돌** (과제에 따라 방향이 갈림)
유도: ① de novo 결합체 설계(표적 구조만 주어짐): Cao 2022는 12표적에 ~50만 설계를 계산해야 했고, RFdiffusion은 19% 성공률을 보고 → 생성모델 쪽 격차가 크다. ② 항체 친화도 성숙(AIntibody, 블라인드·전향·독립 실험실): 대부분 모델이 무작위 선택보다 못했고, 단순 통계 컨센서스가 3위 → 생성모델 우위가 사라진다.
→ 어느 한쪽을 고르지 않는다. 격차는 **과제 종류**에 달려 있다. "백지에서 접힘·결합 모드를 만드는 문제"에서는 AI 우위가 크고, "이미 있는 서열을 미세 최적화하는 문제"에서는 우위가 확인되지 않았다.
교차 실패: 동일 조건 head-to-head 비교 연구 미발견.

**명제 3 — 반대됨** (장비 1대 기준에서 방향이 역전)
유도: 자료 ① AI 경로는 추론 작업이고 중급 GPU 1장으로 돈다(ColabFold 프로테옴 41시간/소비자 GPU, RFdiffusion 최소 12GB) ↓ 병목은 연산량이 아니라 VRAM 상한(1441잔기 OOM) ↓ 자료 ② 물리 기반으로 결합 친화도까지 가려면 FEP/긴 MD가 필요하고, FEP는 GROMACS 처리량을 떨어뜨리며 8만 원자급이 수십~150 ns/day 수준 ↓ 결론: 같은 질문에 답하는 데 물리 기반이 더 많은 장비 시간을 요구한다.
단서: MD는 GPU 없이도 돌아간다(8만 원자 CPU 노드 87.5 ns/day ≈ V100의 57%). 따라서 "GPU 없이 가능"은 물리 기반 쪽에서 오히려 참이다. 틀린 부분은 **"AI를 빼면 하드웨어 부담이 줄어든다"**는 함의다.

**명제 4 — 반대됨**
유도: AIntibody는 511개를 IgG로 합성해 독립 실험실에서 SPR/KinExA로 측정했고, 성공이 과제 간 전이되지 않았다 ↓ in silico 순위가 실측 순위를 보장하지 못한다 ↓ 시뮬레이션은 후보를 줄이는 단계이고 종결은 실측이다.

## 연결 가정
"in silico 설계 성능 = 발견 능력"
별도 근거: **없음**. AIntibody가 정확히 이 연결을 시험했고 전이 실패를 보고했다.
공격: [근거] 코드가 아무리 좋아도 합성·측정 접근권이 없으면 명제 4에서 막힌다. 병목은 계산이 아니라 실험 처리량이다.

## 종합: PIVOT
가장 위험한 가정: 연구 수준의 병목이 **모델/계산 쪽**에 있다는 가정. 증거는 병목이 실측 쪽에 있다고 가리킨다.
검증 실험(저장소에서 실행 가능): ① 보유 장비에서 ColabFold 1건과 GROMACS 8만 원자 1 ns를 각각 돌려 ns/day·VRAM 실측 → 명제 3을 자기 장비에서 확인. ② PK/PD·인과추론 영역은 CPU로 충분한지 동일 방식으로 측정.
뒤집히는 조건: 동일 표적·동일 설계 수로 물리 기반과 생성모델을 비교해 동일 실험실에서 측정한 연구가 나오고, 거기서 물리 기반이 비슷한 적중률을 보이면 명제 2·3의 판정이 바뀐다.

## 판별 불가로 남긴 것
- "물리 기반만으로 AI급 de novo 항체 설계가 가능한가": **판별 불가**. 이유 — 동일 조건 비교 연구 미발견(검색 3회). 가능해지는 조건 — 같은 표적·같은 설계 수를 물리기반/생성모델로 각각 만들어 한 실험실에서 측정한 전향 연구.
- Rosetta 단독 실험 성공률의 정확한 %: **판별 불가**. Cao 2022 초록에 없고 본문·Extended Data 미확인(Nature 페이월, PMC는 캡차). 2차 요약의 "<1%", "10배 개선"은 미확인으로 둔다.
