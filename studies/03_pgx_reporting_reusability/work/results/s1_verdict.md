# S1 판정 — 주제 03

**판정: 통과, 단 질문을 정밀화해야 한다.** 큐레이터는 **형식을 변환하지 않지만 오류를 교정한다.**

## S1의 질문

PK-DB 큐레이터가 원 논문의 유전형 보고 형식을 변환하는가.
변환한다면 측정 대상이 문헌이 아니라 큐레이터가 되므로 주제가 성립하지 않는다.

## 증거 1: 큐레이션 스키마가 형식 변환을 막는다

PK-DB 소스 저장소의 큐레이션 fixture를 직접 읽었다 [근거, `resources/pkdb-dump/pkdb.zip`
→ `tools/curation_testing/fixture/caffeine/Demo2020/characteristica.tsv`].

열 구성:

```
study · source · subjects · measurement · calculation · substance · tissue · method ·
choice · time · time_unit · count · mean · sd · se · cv · gmean · gsd · gcv ·
median · min · max · unit · error_bar · error_type · comment
```

실제 행:

```
Demo2020  Text  all  age                       12  27  4        yr
Demo2020  Text  all  healthy          Y
Demo2020  Text  all  sex              MF
Demo2020  Text  all  smoking          N
Demo2020  Text  all  species          homo sapiens
Demo2020  Text  all  weight                    12  71  8        kg
```

세 가지가 이 주제에 결정적이다.

1. **`measurement` 열이 통제 어휘다.** 큐레이터는 `cyp2d6 genotype`과 `cyp2d6 phenotype` 중
   하나를 **고르는** 것이고, 없는 정보를 만들 자리가 없다 [추론, 스키마 구조상]
2. **`source` 열이 출처를 기록한다.** 값이 `Text`다 — 본문에서 왔다는 뜻.
   `Table`·`Figure`도 가능할 것으로 보인다 [추론]. **즉 출처 추적이 스키마에 내장돼 있다**
3. **`comment` 열이 있다.** 큐레이터 주석을 남길 자리다

→ **형식 변환(범주 ↔ 디플로타입)은 스키마가 허용하지 않는다.** 측정 대상은 문헌이다.

## 증거 2: 그러나 큐레이터는 오류를 교정하고 기록한다

주제 02 작업 중 발견했다 [근거, `studies/PKDB00111/` 의 `outputset.comments`]:

> "timecourse and cmax units ng/ml -> ng/µl. **Wrong units reported**"
> "image 3: Auc units typo in Morphine-3-glucuronide and Morphine-6-glucuronide"

→ 큐레이터가 **원 논문의 단위 오류를 고치고 코멘트로 남긴다.**
형식 변환은 아니지만 **무개입도 아니다.**

이것은 주제를 죽이지 않고 **오히려 재료를 준다**: 교정 코멘트를 세면
"출판된 약동학 문헌의 단위·표기 오류율"이라는 **두 번째 측정 대상**이 생긴다 [추론].

## 증거 3: 메타데이터가 원 논문 문장을 보존한다

`groupset.descriptions`에 **원 논문의 군 정의 문장이 그대로** 들어 있다 [근거].

> Wu2014: "Twenty-nine healthy Mongolian Chinese subjects … Group I, CYP2D6*1/*1, n=10;
> group II, CYP2D6*1/*10, n=10; and group III, CYP2D6 *10/*10, n=9."

→ **원문 대조가 API만으로 가능하다.** 10건 검증에 논문 PDF를 구할 필요가 없다.
`descriptions` 문장과 `measurement_type` 기록을 맞춰보면 충실도를 셀 수 있다.

## 아직 못 한 것

- **10건 대조표를 만들지 못했다.** 위 증거는 스키마·사례 수준이고, 체계적 10건 검증은 미완 [모름]
- `source` 열이 PK-DB API로 노출되는지 확인하지 못했다 [모름].
  노출되면 "본문/표/그림 중 어디서 왔는가"를 476행 전부에 대해 셀 수 있다 ← **큰 수확 후보**
- `*-not-reported` 어휘 사용률 미확인 [모름]

## 판정과 영향

| 항목 | 결과 |
|---|---|
| 설계된 죽는 조건 (10건 중 3건 이상 형식 불일치) | **해당 사례를 찾지 못했다.** 스키마가 변환을 막는다 |
| 주제 생존 | **생존** |
| 질문 정밀화 | 형식 변환이 아니라 **(a) 보고 형식 분포 + (b) 큐레이터 교정 빈도** 두 축으로 나눈다 |
| 새 측정 대상 | 큐레이터 교정 코멘트 → 문헌의 단위·표기 오류율 |

## 다음 세션(S2)이 알아야 할 것

1. **10건 대조는 API만으로 할 수 있다.** `groupset.descriptions`에 원문 문장이 있다.
   논문 전문을 구하지 않아도 된다
2. **`source` 열의 API 노출 여부를 먼저 확인하라.** 노출되면 분류 체계에
   "본문/표/그림" 축이 추가돼 주제가 훨씬 두꺼워진다
3. **교정 코멘트를 수집하는 스크립트를 S2에 넣어라.** 803개 연구의
   `outputset.comments`·`groupset.comments`를 긁으면 두 번째 측정 대상이 생긴다
4. 이 주제는 **라이선스 게이트에 걸리지 않는다** — PK 값이 필요 없고 메타데이터만 쓴다.
   주제 02·04가 막힌 그 벽을 피한다
