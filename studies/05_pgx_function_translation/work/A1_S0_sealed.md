# A1 · S0 — sealed design (2026-12-10)

봉인 원칙: 사용자의 문장을 **그대로** 둔다. 표현·맞춤법·불확실 표시를 다듬지 않는다
([METHOD.md](../METHOD.md) 원리 8). 이후 단계에서 저자 설계와 대조할 기준점이 이 문장들이다.

## 사용자 답안 (verbatim)

> protein stability can be measured by heat? catalytic competence can be measuered by checking whtether a certain reaction occurs and Idk what subtrate handling is. you need external confirmation. a similar experiment/paper, a real world data, or at least peer feedback. Idk? at least they should be similar? like hmm at least 50%~150% of the number reoccurring? using the wrong machine, methodology, data?

## 문항별 분해 (Claude가 나눈 것 — 원문은 위가 전부다)

| Q | 답안 | 상태 |
|---|---|---|
| Q1 mechanism → readout | stability → heat. catalytic competence → whether a certain reaction occurs. substrate handling → **"Idk"** | 2/3. 세 번째는 개념 공백 |
| Q2 ground truth + circularity | "you need external confirmation. a similar experiment/paper, a real world data, or at least peer feedback" | 방향 성립. **순환을 어떻게 탐지할지는 없음** |
| Q3 baseline | **"Idk?"** | 공백 |
| Q4 expected agreement | "at least they should be similar? like hmm at least 50%~150% of the number reoccurring?" | 질문 해석이 어긋남 — 재현 허용오차로 읽었다 |
| Q5 three analysis failures | "using the wrong machine, methodology, data?" | 측정 층위의 오류. **분석 층위는 없음** |

확신 등급은 적히지 않았다. 문장의 물음표를 그대로 보존했다.

## 이 봉인이 뒤에서 쓰이는 지점

- T1 Q5 → Q4의 예상치를 측정값과 대조
- T4 Q2 → Q3의 기준선 공백이 그대로 쟁점이 된다
- T5 Q5 → Q3이 다시 호출된다
- S3 → Q2의 순환 문제가 G6PD에서 실제로 발생한다
