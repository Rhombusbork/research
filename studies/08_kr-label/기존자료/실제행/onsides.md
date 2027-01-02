# OnSIDES: 미국 리리카 라벨과 일본 라벨 정답

미국 라벨은 `LYRICA (PREGABALIN) CAPSULE LYRICA (PREGABALIN) SOLUTION [PARKE-DAVIS DIV OF PFIZER INC]`이다. 프레가발린 라벨에서 여섯 이상반응(어지러움, 졸림, 두통, 체중 증가, 말초 부종, 흐린 시야)을 찾아, 이름마다 처음 나온 줄을 옮겼다.

출처: [OnSIDES](https://github.com/tatonetti-lab/onsides) v3.1.1, CC BY 4.0. 원래 라벨은 [DailyMed](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?60185c88-ecfd-46f9-adb9-b97c6b00a553)에 있다.

| 우리말(붙인 것) | MedDRA 용어 | MedDRA 번호 | 라벨 항목 | 찾은 방법 | pred0 | pred1 |
|---|---|---|---|---|---|---|
| 어지러움 | Dizziness | 10013573 | WP | PMB | 0.105574265122414 | 5.59432077407837 |
| 졸림 | Somnolence | 10041349 | WP | PMB | 0.346154808998108 | 5.67397022247314 |
| 두통 | Headache | 10019211 | AR | PMB | 0.0 | 5.57187271118164 |
| 체중 증가 | Weight increased | 10047899 | AR | PMB | 0.0 | 5.75787258148193 |
| 흐린 시야 | Vision blurred | 10047513 | AR | PMB | 0.0 | 5.65291786193848 |

`AR`은 이상반응 항목, `WP`는 경고 항목이라는 표시다. 모형 점수는 이상반응이 아닐 점수(pred0)와 이상반응일 점수(pred1)다. 빈도와 원문 문장은 없다. 이 라벨 하나에 18,988줄이 있고, 같은 이상반응이 여러 번 나온다(어지러움 423줄, 졸림 423줄). 쓰려면 겹치는 줄을 먼저 합쳐야 한다. 이 이름으로는 찾지 못한 것: 말초 부종.

## 일본 라벨 정답

사람이 검토한 일본 라벨 196개 가운데 `label_id` 63184의 줄이다. 서로 다른 말을 앞에서부터 여덟 개 옮겼다. 세 약(암로디핀, 프레가발린, 아토르바스타틴)의 이름이 글에 든 라벨은 없었고, 파일에 약 이름 칸도 없다.

| 우리말(붙인 것) | 일본어 표기 | MedDRA 번호 |
|---|---|---|
| 신경계 장애 | 神経系障害 | 10029202.0 |
| 두통 | 頭痛 | 10019211.0 |
| 졸림 | 傾眠 | 10041349.0 |
| 어지러움 | 浮動性めまい | 10013573.0 |
| 불면 | 不眠 | 10041017.0 |
| 피로 | 疲労 | 10016256.0 |
| 위장 장애 | 胃腸障害 | 10017944.0 |
| 복부 팽만 | 腹部膨満 | 10000060.0 |

이 라벨의 정답은 37줄인데 서로 다른 말은 24개다. 神経系障害(신경계 장애)는 원문 표에서 몸의 계통을 적은 제목인데 이상반응으로 들어가 있다. 원문 표에는 빈도(1〜5％未満 등)가 있지만 정답에는 없다.

## 원본 줄 그대로

```json
{"표": "product_adverse_effect.csv", "줄": {"product_label_id": "41380", "effect_id": "6558670", "label_section": "WP", "effect_meddra_id": "10013573", "match_method": "PMB", "pred0": "0.105574265122414", "pred1": "5.59432077407837"}}
{"표": "product_adverse_effect.csv", "줄": {"product_label_id": "41380", "effect_id": "6558671", "label_section": "WP", "effect_meddra_id": "10041349", "match_method": "PMB", "pred0": "0.346154808998108", "pred1": "5.67397022247314"}}
{"표": "product_adverse_effect.csv", "줄": {"product_label_id": "41380", "effect_id": "1845646", "label_section": "AR", "effect_meddra_id": "10019211", "match_method": "PMB", "pred0": "0.0", "pred1": "5.57187271118164"}}
{"표": "product_adverse_effect.csv", "줄": {"product_label_id": "41380", "effect_id": "1845738", "label_section": "AR", "effect_meddra_id": "10047899", "match_method": "PMB", "pred0": "0.0", "pred1": "5.75787258148193"}}
{"표": "product_adverse_effect.csv", "줄": {"product_label_id": "41380", "effect_id": "1845773", "label_section": "AR", "effect_meddra_id": "10047513", "match_method": "PMB", "pred0": "0.0", "pred1": "5.65291786193848"}}
{"표": "jp-annot.json", "label_id": 63184, "줄": ["神経系障害", "神経系障害", "10029202.0", "神経系障害", 10029202.0, 497, 240]}
{"표": "jp-annot.json", "label_id": 63184, "줄": ["頭痛", "頭痛", "10019211.0", "頭痛", 10019211.0, 497, 240]}
{"표": "jp-annot.json", "label_id": 63184, "줄": ["傾眠", "傾眠", "10041349.0", "傾眠", 10041349.0, 497, 240]}
{"표": "jp-annot.json", "label_id": 63184, "줄": ["浮動性めまい", "浮動性めまい", "10013573.0", "浮動性めまい", 10013573.0, 497, 240]}
{"표": "jp-annot.json", "label_id": 63184, "줄": ["不眠", "不眠", "10041017.0", NaN, NaN, 497, 240]}
{"표": "jp-annot.json", "label_id": 63184, "줄": ["疲労", "疲労", "10016256.0", "疲労", 10016256.0, 497, 240]}
{"표": "jp-annot.json", "label_id": 63184, "줄": ["胃腸障害", "胃腸障害", "10017944.0", "胃腸障害", 10017944.0, 738, 240]}
{"표": "jp-annot.json", "label_id": 63184, "줄": ["腹部膨満", "腹部膨満", "10000060.0", "腹部膨満", 10000060.0, 738, 240]}
```
