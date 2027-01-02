"""라벨 원본(PDF)과 변환 데이터(XML, OnSIDES)를 사진과 텍스트로 나란히 보이는 문서를 만든다.
사용: python3 label-to-data/만들기.py <라벨.pdf>   (PDF: DailyMed downloadpdffile.cfm?setId=<SETID>)"""
import re, sqlite3, subprocess, sys
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont
D = Path(__file__).resolve().parent; B = D.parent; G = D / "그림"
SETID, LABEL = "4b286ec6-68a7-4ec0-af07-5a27ec9cb35d", 31996
PDF = sys.argv[1]; R = 110

def page(p, out, box=None, mark=None):
    subprocess.run(["pdftoppm", "-r", str(R), "-f", str(p), "-l", str(p), "-png", "-singlefile", PDF, str(G / out)], check=True)
    f = G / f"{out}.png"; im = Image.open(f).convert("RGB")
    if mark: ImageDraw.Draw(im).rectangle(mark, outline=(210, 30, 30), width=3)
    (im.crop(box) if box else im).save(f, optimize=True)

def text_png(lines, out, hot=()):
    f = ImageFont.truetype("/usr/share/fonts/truetype/nanum/NanumGothicCoding.ttf", 20)
    w = int(max(f.getlength(l) for l in lines)) + 40
    im = Image.new("RGB", (w, 28 * len(lines) + 30), "white"); d = ImageDraw.Draw(im)
    for i, l in enumerate(lines):
        y = 15 + 28 * i
        if any(h in l for h in hot): d.rectangle((8, y - 3, w - 8, y + 24), fill=(255, 236, 170))
        d.text((20, y), l, font=f, fill="black")
    im.save(G / f"{out}.png", optimize=True)

x = (B / f"askfdalabel/data/xml/{SETID}.xml").read_text(encoding="utf-8").split("\n")
i = next(k for k, l in enumerate(x) if 'code="34084-4"' in l) - 2
j = next(k for k, l in enumerate(x) if "Dizziness" in l) - 2
def cut(a, b):
    s = [l.rstrip() for l in x[a:b]]; n = min(len(l) - len(l.lstrip()) for l in s if l.strip())
    return [l[n:] if len(l[n:]) < 105 else l[n:][:102] + "..." for l in s]
xml = cut(i, i + 5) + ["...", *cut(j, j + 12)]
c = sqlite3.connect(f"file:{B}/data/onsides/onsides.db?mode=ro", uri=True)
Q = ("select a.effect_id,a.label_section,a.effect_meddra_id,m.meddra_name,round(a.pred1,2) from product_adverse_effect a join "
     "vocab_meddra_adverse_effect m on m.meddra_id=a.effect_meddra_id where product_label_id=? and label_section='AR' order by 1")
rows = c.execute(Q, (LABEL,)).fetchall()
s = next(k for k, r in enumerate(rows) if r[3] == "Drug hypersensitivity")
e = next(k for k, r in enumerate(rows) if k > s and r[3] == "Vomiting")
t2 = rows[s:e + 1]
DRUG = c.execute("select i.rxnorm_name from product_to_rxnorm p join vocab_rxnorm_ingredient_to_product q on q.product_id=p.rxnorm_product_id "
                 "join vocab_rxnorm_ingredient i on i.rxnorm_id=q.ingredient_id where p.label_id=?", (LABEL,)).fetchone()[0]
fmt = lambda r: f"{DRUG:<10}{LABEL:<18}{r[0]:<11}{r[1]:<9}{r[2]:<11}{r[3]:<24}{r[4]:>5}"
tab = [f"{'drug':<10}{'product_label_id':<18}{'effect_id':<11}{'section':<9}{'meddra_id':<11}{'meddra_name':<24}{'score':>5}"] + [fmt(r) for r in t2]
k = R / 72
page(3, "1_라벨원본", (40, 440, 900, 1155))
text_png(xml, "2_라벨_XML", ("34084-4", "Dizziness", "6%"))
page(8, "3_이상반응원본", (40, 85, 900, 735), (62, 509, 872, 532))
text_png(tab, "4_OnSIDES", ("Dizziness",))
nl = "\n"
(D / "label-to-data.md").write_text(f"""# 라벨 원본과 변환 데이터, 실물 네 장

같은 라벨 하나를 따라간다. abacavir 정제(HIV 치료제), Major Pharmaceuticals, [DailyMed 원본](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid={SETID}).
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
{nl.join(xml)}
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
{nl.join(tab)}
```

## 3번과 4번을 비교하면

| 라벨 표 2 | OnSIDES | 달라진 것 |
|---|---|---|
| Dizziness 6% / 6% | Dizziness, 10013573 | 용어는 남고 **빈도와 비교군은 사라졌다** |
| Rashes | Rash | 표준 용어로 바뀌었다 |
| Headaches/migraine | Headache | migraine이 빠졌다 |
| Dreams/sleep disorders 10% / 10% | 없음 | 표에서 가장 흔한 항목이 빠졌다 |

이 라벨의 이상반응 항목 전체로는 {len(rows)}행, 서로 다른 용어 {len({r[2] for r in rows})}개다. 그중에는 `Cl`처럼 이상반응으로 보기 어려운 것도 있다.

주의: OnSIDES(v3.1.1)는 이 라벨의 5판에서 뽑은 것으로 보이고(제품 번호 끝이 `.5`), 1~3번은 7판(2026-12-04)이다. 그래서 차이 일부는 판이 달라서일 수 있다(5판은 확인하지 않았다).

만든 방법: `만들기.py`. 자료: DailyMed PDF·XML, OnSIDES v3.1.1 `product_adverse_effect`.
""", encoding="utf-8")
print(nl.join(tab)); print(nl.join(xml)); print(len(rows))
