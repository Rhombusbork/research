#!/usr/bin/env python3
"""data/api/*.json(식약처.py 받기)에서 약 몇 개를 골라 원문 그대로 mfds-api-samples.md로 옮긴다."""
import json, pathlib, re
H = pathlib.Path(__file__).resolve().parent
PICK = [("타이레놀", "202106092"), ("노바스크", "200610660"), ("아스피린프로텍트", "200108429"),
        ("쿠파린(와파린)", "200600456"), ("리리카", "200511057"), ("글루코파지", "200401015"), ("리피토", "200410090")]
DOCS = {"EE_DOC_DATA": "효능효과", "UD_DOC_DATA": "용법용량", "NB_DOC_DATA": "사용상의주의사항", "PN_DOC_DATA": "주의사항(전문)"}
nl = lambda s: s.replace("\r\n", "\n")
out = ["# 식약처 API가 준 데이터, 그대로", "",
       "출처: 식품의약품안전처 「의약품 제품 허가정보」 API의 허가 상세정보, 2027-01-02에 받음. 내용과 태그는 고치지 않았다. "
       "긴 글이 든 칸만 「아래 원문」이라고 적고 바로 밑에 펼쳐 놓았다. `null`은 빈칸이다.", "",
       "| 약 | 제품명 | 구분 | 주의사항 길이 | 마지막 변경일 |", "|---|---|---|---|---|"]
data = [(n, json.loads((H.parent / f"data/api/{s}.json").read_text())) for n, s in PICK]
for n, x in data:
    out.append(f'| {n} | {x["ITEM_NAME"]} | {x["ETC_OTC_CODE"]} | {len(x["NB_DOC_DATA"]):,}자 | {x["CHANGE_DATE"]} |')
for n, x in data:
    short = {k: (f"(아래 원문: {DOCS[k]})" if k in DOCS and v else v) for k, v in x.items()}
    out += ["", f"## {n}", "", "```json", json.dumps(short, ensure_ascii=False, indent=2), "```"]
    for k, t in DOCS.items():
        if x.get(k):
            out += ["", f"### {n} · {t} `{k}`", "", "```xml", nl(x[k]), "```"]
text = "\n".join(out) + "\n"
(H / "mfds-api-samples.md").write_text(text)
# 검사: 모든 원문이 글자 하나 빠짐없이 들어갔는가
for n, x in data:
    for k in DOCS:
        assert not x.get(k) or nl(x[k]) in text, (n, k)
assert text.count("```") == 2 * (len(data) + sum(bool(x.get(k)) for _, x in data for k in DOCS))
print("원문 일치 확인,", len(data), "개,", len(text), "자")
