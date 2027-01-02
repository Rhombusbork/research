# 라벨 원본과 변환 데이터, 실물 네 장

같은 라벨 하나를 따라간다. abacavir 정제(HIV 치료제), Major Pharmaceuticals, [DailyMed 원본](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=4b286ec6-68a7-4ec0-af07-5a27ec9cb35d).
노란 줄과 빨간 상자는 읽기 쉽게 표시한 것이고 원본에는 없다. 2번과 4번 사진은 실제 파일의 내용을 글자 그대로 그린 것이다.

## 1. FDA 라벨 원본 (사람이 읽는 문서)

35쪽짜리 PDF 중 3쪽, 박스 경고(Boxed Warning)다.

![라벨 원본](그림/1_라벨원본.png)

```text
WARNING: HYPERSENSITIVITY REACTIONS
Serious and sometimes fatal hypersensitivity reactions, with multiple organ involvement, have occurred with abacavir.
```

뜻: 심각하고 때로 치명적인 과민반응이 여러 장기에 걸쳐 나타난 적이 있다.

## 2. 라벨을 변환한 데이터 (XML)

같은 라벨을 컴퓨터가 읽는 형식으로 적은 파일이다. FDA 라벨은 이 형식으로도 공개된다.
`34084-4`는 "여기부터 이상반응 항목"이라는 번호다. AskFDALabel은 이런 번호로 필요한 항목만 골라 LLM에 준다.

![XML](그림/2_라벨_XML.png)

```xml
<section ID="Section_6">
   <id root="54eba749-78dc-4b3b-99c3-566f37335be4"/>
   <code code="34084-4" codeSystem="2.16.840.1.113883.6.1" displayName="ADVERSE REACTIONS SECTION"/>
   <title>6 ADVERSE REACTIONS</title>
   <text>
...
<tr>
   <td styleCode="Rrule Lrule Botrule " valign="middle">
      <paragraph> Dizziness <br/>
      </paragraph>
   </td>
   <td align="center" styleCode="Rrule Botrule " valign="middle">
      <paragraph>6% <br/>
      </paragraph>
   </td>
   <td align="center" styleCode="Rrule Botrule " valign="middle">
      <paragraph>6% <br/>
      </paragraph>
```

## 3. 라벨의 이상반응 부분 (원본)

같은 PDF의 8쪽, 이상반응 항목의 표 2다. 왼쪽 숫자가 abacavir를 쓴 군, 오른쪽이 비교군이다.

![이상반응 원본](그림/3_이상반응원본.png)

```text
Dizziness    6%    6%
```

## 4. 이상반응을 변환한 데이터 (OnSIDES)

OnSIDES가 3번 표에서 뽑은 것으로 보이는 행이다. 표와 순서가 같다.

- `drug`: 약 이름. OnSIDES는 이름을 다른 표에 두고 번호로 잇는다. 여기서는 알아보기 쉽게 이어 붙였다.
- `product_label_id`: 어느 약의 라벨인지. 31996이 이 abacavir 라벨이다.
- `effect_id`: 줄 번호. 같은 부작용이 라벨에 여러 번 나오면 줄마다 번호가 다르다.
- `section`: 라벨의 어느 항목에서 뽑았는지. AR은 이상반응 항목이다.
- `meddra_id`, `meddra_name`: 부작용 종류의 번호와 이름. 같은 부작용이면 늘 같다.
- `score`: 모형이 "이 말은 이 약의 이상반응이다"라고 본 정도. 환자에게 생기는 빈도가 아니다. 원래 칸 이름은 `pred1`이다.

![OnSIDES](그림/4_OnSIDES.png)

```text
drug      product_label_id  effect_id  section  meddra_id  meddra_name             score
abacavir  31996             22308045   AR       10013700   Drug hypersensitivity    5.71
abacavir  31996             22308046   AR       10019211   Headache                 3.82
abacavir  31996             22308047   AR       10028813   Nausea                   5.85
abacavir  31996             22308048   AR       10016256   Fatigue                  5.65
abacavir  31996             22308049   AR       10012727   Diarrhea                 5.82
abacavir  31996             22308050   AR       10037844   Rash                      5.7
abacavir  31996             22308051   AR       10000081   Abdominal pain           5.68
abacavir  31996             22308052   AR       10012399   Depressive disorder       5.5
abacavir  31996             22308053   AR       10013573   Dizziness                5.79
abacavir  31996             22308054   AR       10028391   Musculoskeletal pain     5.76
abacavir  31996             22308056   AR       10006451   Bronchitis                5.8
abacavir  31996             22308057   AR       10047700   Vomiting                 5.65
```

## 3번과 4번을 비교하면

| 라벨 표 2 | OnSIDES | 달라진 것 |
|---|---|---|
| Dizziness 6% / 6% | Dizziness, 10013573 | 용어는 남고 **빈도와 비교군은 사라졌다** |
| Rashes | Rash | 표준 용어로 바뀌었다 |
| Headaches/migraine | Headache | migraine이 빠졌다 |
| Dreams/sleep disorders 10% / 10% | 없음 | 표에서 가장 흔한 항목이 빠졌다 |

이 라벨의 이상반응 항목 전체로는 159행, 서로 다른 용어 36개다. 그중에는 `Cl`처럼 이상반응으로 보기 어려운 것도 있다.

주의: OnSIDES(v3.1.1)는 이 라벨의 5판에서 뽑은 것으로 보이고(제품 번호 끝이 `.5`), 1~3번은 7판(2026-12-04)이다. 그래서 차이 일부는 판이 달라서일 수 있다(5판은 확인하지 않았다).

만든 방법: `만들기.py`. 자료: DailyMed PDF·XML, OnSIDES v3.1.1 `product_adverse_effect`.
