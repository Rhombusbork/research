# 방향 1 사례 — FAERS (미국 FDA 이상사례 보고)

`directions.md` 방향 1의 구체 사례. 작성 2026-12-15.

## 1. 자료가 재생산되는 방식

제조사(의무 보고)와 의료인·소비자(자발 보고)가 FDA에 이상사례를 보낸다. FDA는 이를 **분기마다** 같은 형식의 표 7개(인구정보·약물·반응·결과·보고자·투여기간·적응증)로 공개한다. 반응과 적응증은 MedDRA 선호용어로 코딩되고, 파일은 누적이 아니라 해당 분기분이다[^fa]. 현재 AEMS로 통합 중이라 형식이 바뀔 수 있다[^fa].

## 2. 현장에 쓰이는 경로

- **FDA 내부**: 분기마다 "잠재적 중대 위험 신호" 목록을 게시하고, 평가 뒤 라벨 변경이나 "조치 불필요"로 닫는다. 예: Beyfortus 경고·주의에 중대 과민반응 추가, Gilenya 용혈성 빈혈 추가(2019-12), adenosine 용기 라벨을 투약오류 방지로 개정[^sg]. 자료 → 신호 → 라벨의 경로는 실재한다.
- **외부 연구자**: 불균형 분석이 표준이다. 약물 $D$와 반응 $E$의 2×2 표에서

$$\mathrm{ROR}=\frac{a/b}{c/d}$$

($a$: $D$이면서 $E$, $b$: $D$이면서 다른 반응, $c$: 다른 약이면서 $E$, $d$: 나머지).

## 3. 모델링이 유의미한가 — 비판

1. **분모가 없다.** 보고 건수만 있고 복용자 수가 없어 발생률을 낼 수 없다. READUS-PV는 "불균형 분석만으로 인과나 발생률을 말할 수 없다"고 적도록 요구한다[^rd].
2. **방향 1이 이미 과잉 수확된 분야다.** 불균형 분석 논문은 2017년부터 가속적으로 늘었고[^cm], 발표된 연구의 75% 이상이 재현에 필요한 요소를 보고하지 않아 보고 지침(READUS-PV, 34명 델파이)이 만들어졌다[^rd]. 지침도 교란·보고 편향 같은 방법의 한계는 고치지 못한다[^cm]. "파이프라인 하나로 논문 여러 편"이 실제로 일어나면 이렇게 된다.
3. **현장을 움직이는 주체는 외부 모델이 아니라 FDA 평가다**[^sg]. 외부 분석이 라벨 변경을 일으킨 비율은 [모름] — 분기 게시물을 하나씩 모아 세어야 안다.
4. **PGx와 직접 연결되지 않는다.** 표 7개 구조상 유전형 칸이 없다[추론, 표 구성에서].

## 4. 판정

| 질문 | 판정 |
|---|---|
| 자료가 같은 형식으로 계속 재생산되나 | 그렇다[^fa] |
| 현장에 쓰이나 | FDA 신호 평가 → 라벨 경로로 쓰인다[^sg] |
| 외부 모델링이 유의미한가 | 약하다. 기본 분석은 포화됐고 품질 문제로 지침이 나왔다[^rd][^cm] |
| 모델링이 남은 자리 | 신호 → 라벨 변경 여부를 미리 예측하고 다음 분기 게시물로 채점하는 형태라면 정답지가 예측보다 나중에 생긴다[추론]. 선행 여부 [모름] — `prior-art-first.md`로 확인 필요 |

[^fa]: FDA, FAERS quarterly data files. https://www.fda.gov/drugs/fdas-adverse-event-reporting-system-faers/fda-adverse-event-reporting-system-faers-latest-quarterly-data-files
[^sg]: FDA, Potential signals of serious risks (2018·2023 분기 게시물). https://www.fda.gov/drugs/fdas-adverse-event-reporting-system-faers/october-december-2023-potential-signals-serious-risksnew-safety-information-identified-fda-adverse
[^rd]: Fusaroli et al. 2024, Drug Safety, READUS-PV. 10.1007/s40264-024-01421-9 (PMID 38713346)
[^cm]: READUS-PV 논평 2025, Front Pharmacol. https://www.ncbi.nlm.nih.gov/pmc/articles/PMC12014456/
