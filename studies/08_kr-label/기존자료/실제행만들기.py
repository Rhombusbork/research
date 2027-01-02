#!/usr/bin/env python3
"""실제행/*.md를 만든다. 원본은 data/에 있다(git 제외). 대조는 실제행대조.py가 다른 방식으로 한다."""
import csv, glob, html, json, re, sys, tarfile, zipfile
import xml.etree.ElementTree as ET
from 읽기 import rows

OUT = "실제행/"
# 고른 규칙: 프레가발린의 이상반응 여섯 가지. 자료마다 그 이름으로 처음 나오는 줄을 그대로 옮긴다.
KO = ["어지러움", "졸림", "두통", "체중 증가", "말초 부종", "흐린 시야"]
EN = ["Dizziness", "Somnolence", "Headache", "Weight increased", "Oedema peripheral", "Vision blurred"]
ES = ["Mareos", "Somnolencia", "Cefalea", "Aumento de peso", "Edema periférico", "Visión borrosa"]
RULE = "프레가발린 라벨에서 여섯 이상반응(어지러움, 졸림, 두통, 체중 증가, 말초 부종, 흐린 시야)을 찾아, 이름마다 처음 나온 줄을 옮겼다."


def cell(v):
    return str(v).replace("|", "\\|").replace("\n", " ")


def write(name, title, intro, head, body, raw, tail=""):
    t = f"# {title}\n\n{intro}\n\n| " + " | ".join(head) + " |\n|" + "---|" * len(head) + "\n"
    t += "".join("| " + " | ".join(map(cell, r)) + " |\n" for r in body)
    t += f"\n{tail}\n\n## 원본 줄 그대로\n\n```json\n" + "\n".join(json.dumps(r, ensure_ascii=False) for r in raw) + "\n```\n"
    open(f"{OUT}{name}.md", "w").write(t.replace("\n\n\n", "\n\n"))
    print(name, len(raw))


def farmatox():
    t = tarfile.open("data/farmatox/llama.tar.gz")
    reg = "1151021015"
    h = json.loads(t.extractfile("salida_70b/mapa_nregistro_hash.json").read())[reg]
    f = f"salida_70b/resultados/{h}.json"
    d = json.loads(t.extractfile(f).read())["reacciones"]
    got = [(k, next((r for r in d if r["reaccion"].lower() == s.lower()), None)) for k, s in zip(KO, ES)]
    miss = [k for k, r in got if not r]
    got = [(k, r) for k, r in got if r]
    write("farmatox", "FarmaTox: 스페인 허가사항의 프레가발린",
          f"스페인 허가번호 {reg}인 프레가발린 제품에서 컴퓨터(Llama 3.3 70B)가 뽑은 {len(d)}줄 가운데 일부다. {RULE}\n\n"
          "출처: [FarmaTox](https://doi.org/10.5281/zenodo.25165131), CC BY 4.0, 2027-01-02에 받음. 원문은 스페인 의약품청(AEMPS)의 CIMA 자료다.",
          ["우리말(붙인 것)", "이상반응", "몸의 계통", "빈도", "빈도를 얻은 곳"],
          [(k, r["reaccion"], r["sistema"], r["frecuencia"], r["frecuencia_fuente"]) for k, r in got],
          [{"파일": f, "줄": r} for _, r in got],
          "빈도는 Muy frecuente(매우 흔함), Frecuente(흔함)처럼 구간 이름으로 적혀 있다. 원문 문장과 MedDRA 번호는 없다."
          + (f" 이 이름으로는 찾지 못한 것: {', '.join(miss)}." if miss else ""))


def eu():
    H, got = None, {}
    for i, d in rows("data/eu/db.xlsx"):
        if i == 1:
            H = d
        elif d.get("A") == "Lyrica" and d.get("G") in EN and d["G"] not in got:
            got[d["G"]] = (i, {H[c]: v for c, v in d.items()})
    got = [(k, *got[e]) for k, e in zip(KO, EN) if e in got]
    write("eu_union_register", "유럽 시점별 자료: Lyrica(프레가발린)",
          f"유럽 중앙허가 제품 Lyrica의 줄이다. {RULE}\n\n"
          "출처: [UnionRegister_SmPCs_Database](https://github.com/mauriziosessaku/UnionRegister_SmPCs_Database), 2027-01-02에 받음. 저장소에 이용허락 표시가 없어서 여섯 줄만 인용한다.",
          ["우리말(붙인 것)", "뽑은 말", "라벨에 오른 날짜", "구분", "MedDRA 용어", "MedDRA 번호", "몸의 계통", "연결 방법"],
          [(k, r["LLM_extracted_AE"], r["Date Added"], r["Source"], r["MedDRA_PT_Term"], r["MedDRA_PT_Code"], r["MedDRA_SOC_Term"], r["MedDRA_Match_Method"]) for k, _, r in got],
          [{"엑셀줄": i, "줄": r} for _, i, r in got],
          f"표에는 36개 칸 가운데 7개만 옮겼다. 나머지 칸은 약 분류(ATC), 허가 절차, 적응증, 원문 PDF 주소다. 빈도 칸과 원문 문장 칸은 없다.")


def onsides():
    D = "../data/onsides/release/csv/"
    lid = next(r for r in csv.DictReader(open(D + "product_label.csv")) if r["label_id"] == "41380")
    V = {r["meddra_id"]: r for r in csv.DictReader(open(D + "vocab_meddra_adverse_effect.csv")) if r["meddra_name"] in EN}
    got, n, tot = {}, {}, 0
    for r in csv.DictReader(open(D + "product_adverse_effect.csv")):
        if r["product_label_id"] == "41380":
            tot += 1
            if r["effect_meddra_id"] in V:
                e = V[r["effect_meddra_id"]]["meddra_name"]
                n[e] = n.get(e, 0) + 1
                got.setdefault(e, r)
    L = [(k, e, got[e]) for k, e in zip(KO, EN) if e in got]
    miss = [k for k, e in zip(KO, EN) if e not in got]
    J = json.load(open("../data/onsides/release/annotations/jp-annot.json"))
    x = next(x for x in J if x["label_id"] == 63184)
    seen, A = set(), []
    for a in x["adverse_events"]:
        if a[0] not in seen and len(A) < 8:
            seen.add(a[0]); A.append(a)
    uniq = len({a[0] for a in x["adverse_events"]})
    JK = {"神経系障害": "신경계 장애", "頭痛": "두통", "傾眠": "졸림", "浮動性めまい": "어지러움", "不眠": "불면", "疲労": "피로", "胃腸障害": "위장 장애", "腹部膨満": "복부 팽만"}
    tail = (f"`AR`은 이상반응 항목, `WP`는 경고 항목이라는 표시다. 모형 점수는 이상반응이 아닐 점수(pred0)와 이상반응일 점수(pred1)다. 빈도와 원문 문장은 없다. "
            f"이 라벨 하나에 {tot:,}줄이 있고, 같은 이상반응이 여러 번 나온다(어지러움 {n.get('Dizziness')}줄, 졸림 {n.get('Somnolence')}줄). 쓰려면 겹치는 줄을 먼저 합쳐야 한다."
            + (f" 이 이름으로는 찾지 못한 것: {', '.join(miss)}." if miss else "")
            + "\n\n## 일본 라벨 정답\n\n사람이 검토한 일본 라벨 196개 가운데 `label_id` 63184의 줄이다. 서로 다른 말을 앞에서부터 여덟 개 옮겼다. 세 약(암로디핀, 프레가발린, 아토르바스타틴)의 이름이 글에 든 라벨은 없었고, 파일에 약 이름 칸도 없다.\n\n"
            "| 우리말(붙인 것) | 일본어 표기 | MedDRA 번호 |\n|---|---|---|\n"
            + "".join(f"| {JK.get(a[0], '')} | {a[0]} | {a[2]} |\n" for a in A)
            + f"\n이 라벨의 정답은 {len(x['adverse_events'])}줄인데 서로 다른 말은 {uniq}개다. 神経系障害(신경계 장애)는 원문 표에서 몸의 계통을 적은 제목인데 이상반응으로 들어가 있다. 원문 표에는 빈도(1〜5％未満 등)가 있지만 정답에는 없다.")
    write("onsides", "OnSIDES: 미국 리리카 라벨과 일본 라벨 정답",
          f"미국 라벨은 `{lid['source_product_name']}`이다. {RULE}\n\n"
          f"출처: [OnSIDES](https://github.com/tatonetti-lab/onsides) v3.1.1, CC BY 4.0. 원래 라벨은 [DailyMed]({lid['source_label_url']})에 있다.",
          ["우리말(붙인 것)", "MedDRA 용어", "MedDRA 번호", "라벨 항목", "찾은 방법", "pred0", "pred1"],
          [(k, e, r["effect_meddra_id"], r["label_section"], r["match_method"], r["pred0"], r["pred1"]) for k, e, r in L],
          [{"표": "product_adverse_effect.csv", "줄": r} for _, _, r in L] + [{"표": "jp-annot.json", "label_id": 63184, "줄": a} for a in A], tail)


def tac():
    f = "../data/tac2017/train_xml/HORIZANT.xml"
    r = ET.parse(f).getroot()
    sec = {s.get("id"): s.text for s in r.iter("Section")}
    norm = {}
    for a in r.iter("Reaction"):
        for z in a.iter("Normalization"):
            norm.setdefault(a.get("str"), (z.get("meddra_pt"), z.get("meddra_pt_id")))
    want = dict(zip(["dizziness", "somnolence", "headache", "weight increased", "peripheral edema", "vision blurred"], KO))
    got = {}
    for m in r.iter("Mention"):
        s = m.get("str").lower()
        if (s in want or m.get("type") != "AdverseReaction" and m.get("type") not in {x.get("type") for x in got.values()}) and s not in got:
            got[s] = m
    B = []
    for s, m in got.items():
        st = int(m.get("start").split(",")[0]); T = sec[m.get("section")]
        ctx = " ".join(T[max(0, st - 45):st + 45].split())
        pt = norm.get(s, ("", ""))
        B.append((want.get(s, ""), m.get("str"), m.get("type"), m.get("section"), m.get("start"), m.get("len"), pt[0], pt[1], ctx))
    write("tac2017", "TAC 2017: 미국 HORIZANT 라벨",
          "라벨 200개 안에 세 약(암로디핀, 프레가발린, 아토르바스타틴)의 라벨은 없다. 프레가발린과 같은 계열인 가바펜틴 에나카르빌(HORIZANT)로 대신했다. 여섯 이상반응과, 이상반응이 아닌 표시 종류를 종류마다 처음 나온 것 하나씩 옮겼다.\n\n"
          "출처: [Demner-Fushman 등 2018](https://pubmed.ncbi.nlm.nih.gov/29381145). 데이터의 이용허락은 (모름)이라 몇 줄만 인용한다.",
          ["우리말(붙인 것)", "표시한 말", "종류", "항목", "시작 글자", "길이", "MedDRA 용어", "MedDRA 번호", "그 자리의 앞뒤 글"],
          B, [{"파일": f[3:], "줄": dict(m.attrib)} for m in got.values()],
          "글자 위치가 있어서 원문의 그 자리로 돌아갈 수 있다. 빈도는 칸으로 없고 원문 글 속에만 있다."
          + (f" 이 이름으로는 찾지 못한 것: {', '.join(k for w, k in want.items() if w not in got)}." if set(want) - set(got) else ""))


def mfds():
    raw, B, T = [], [], ""
    for seq, k in (("200610660", "암로디핀"), ("200511057", "프레가발린"), ("200410090", "아토르바스타틴")):
        d = json.load(open(f"../data/api/{seq}.json")); s = d["NB_DOC_DATA"]
        i = re.search(r'<ARTICLE title="[^"]*이상반응', s).start()
        cut = s[i:i + 1100]
        cut = cut[:max(cut.rfind(">"), cut.rfind(".")) + 1]
        B.append((k, d["ITEM_SEQ"], d["ITEM_NAME"], d["ENTP_NAME"], d["ITEM_PERMIT_DATE"], f"{len(s):,}자"))
        raw.append({"파일": f"data/api/{seq}.json", "줄": {c: d[c] for c in ("ITEM_SEQ", "ITEM_NAME", "ENTP_NAME", "ITEM_PERMIT_DATE")}, "NB_DOC_DATA 일부": cut})
    write("mfds_api", "식약처 허가정보 API: 국내 제품 셋",
          "한 줄이 제품 하나다. 주의사항 전체가 `NB_DOC_DATA` 한 칸에 들어 있어서, 아래에는 그 칸에서 이상반응 항목이 시작하는 곳부터 1,100자 안쪽만 옮겼다.\n\n"
          "출처: [식품의약품안전처 의약품 제품 허가정보](https://www.data.go.kr/data/15095677/openapi.do), 2027-01-02에 받음.",
          ["성분(붙인 것)", "품목기준코드", "제품명", "업체명", "허가일", "주의사항 칸의 길이"], B, raw,
          "이상반응 이름, 빈도, 몸의 계통을 나눠 담은 칸은 없다. 항목 제목과 문단만 나뉘어 있고, 표는 문단 안에 HTML로 들어 있다.")


def eyak():
    x = zipfile.ZipFile("data/eyak/guide.docx").read("word/document.xml").decode()
    t = "\n".join(html.unescape(re.sub("<[^>]+>", "", p)) for p in re.split("</w:p>", x))
    g = lambda a, b: re.search(f"<{a}>(.*?)</{b}>", t, re.S)[1]
    r = {"entpName": g("entpName", "entpName"), "itemSeq": g("itemSeq", "itemSeq"), "itemName": g("itemName", "itemName"), "SE_QESITM": g("SE_QESITM", "SE_QESITM")}
    write("e약은요", "e약은요 API: 안내서에 실린 응답 예시",
          "공개 안내서에 실린 예시는 아스피린 제품 하나뿐이다. 세 약의 줄은 받지 않았다. API를 부르려면 인증키가 필요해서다.\n\n"
          "출처: [의약품개요정보(e약은요)](https://www.data.go.kr/data/15075057/openapi.do)의 `IROS_239_의약품개요정보(e약은요) 서비스_v1.0.docx`, 이용허락범위 제한 없음, 2027-01-02에 받음.",
          ["업체명", "품목기준코드", "제품명", "부작용 칸"], [tuple(r.values())], [{"파일": "data/eyak/guide.docx", "줄": r}],
          "부작용이 한 칸에 이어진 글로 들어 있다. 빈도는 「드물게」 같은 말로 글 속에 섞여 있고, 이상반응마다 나눈 칸은 없다.")


for f in (farmatox, eu, onsides, tac, mfds, eyak):
    if len(sys.argv) < 2 or f.__name__ in sys.argv[1:]:
        f()
