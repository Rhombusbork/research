#!/usr/bin/env python3
"""실제행/*.md의 원본 줄과 표를 원본 파일과 맞춰 본다. 만들 때와 다른 방식으로 다시 읽는다."""
import glob, html, json, re, sqlite3, subprocess, sys, tarfile, zipfile
import xml.etree.ElementTree as ET
bad = n = 0


def chk(ok, what):
    global bad, n
    n += 1
    if not ok:
        bad += 1
        print("어긋남:", what)


def load(name):
    t = open(f"실제행/{name}.md").read()
    R = [json.loads(l) for l in t.split("```json\n")[1].split("\n```")[0].splitlines()]
    flat = []
    def walk(v):
        if isinstance(v, dict): [walk(x) for x in v.values()]
        elif isinstance(v, list): [walk(x) for x in v]
        else: flat.append(str(v))
    walk(R)
    return t, R, set(flat)


def table(t, flat, skip, sec=0):
    """표의 칸이 원본 줄에 있는 값인지 본다. skip은 붙인 칸의 번호."""
    L = [l for l in t.split("## 원본 줄")[0].split("\n\n|")[sec + 1].splitlines() if l.startswith("|")]
    for l in L[1:]:
        for i, c in enumerate(re.split(r"(?<!\\) \| ", l.strip()[2:-2])):
            if i not in skip:
                chk(c.replace("\\|", "|") in flat, f"표 칸 {c[:40]}")



def on(name):
    return len(sys.argv) < 2 or name in sys.argv[1:]


if on("farmatox"):
    t, R, F = load("farmatox")
    tar = tarfile.open("data/farmatox/llama.tar.gz")
    for r in R:
        s = re.sub(r"\s+", "", tar.extractfile(r["파일"]).read().decode())
        chk(re.sub(r"\s+", "", json.dumps(r["줄"], ensure_ascii=False)) in s, r["줄"]["reaccion"])
    table(t, F, {0})

if on("eu_union_register"):
    t, R, F = load("eu_union_register")
    z = zipfile.ZipFile("data/eu/db.xlsx"); N = "{http://schemas.openxmlformats.org/spreadsheetml/2006/main}"
    ss = ["".join(x.text or "" for x in si.iter(N + "t")) for si in ET.parse(z.open("xl/sharedStrings.xml")).getroot()]
    want = {str(r["엑셀줄"]): r["줄"] for r in R}; head = {}; seen = 0
    for _, e in ET.iterparse(z.open("xl/worksheets/sheet1.xml")):
        if e.tag != N + "row": continue
        i = e.get("r")
        if i == "1" or i in want:
            d = {}
            for c in e:
                v = c.find(N + "v")
                if v is not None: d[re.sub(r"\d", "", c.get("r"))] = ss[int(v.text)] if c.get("t") == "s" else v.text
            if i == "1": head = d
            else:
                seen += 1; chk({head[k]: v for k, v in d.items()} == want[i], f"엑셀 {i}줄")
        e.clear()
    chk(seen == len(R), "엑셀 줄 수")
    table(t, F, {0})

if on("onsides"):
    t, R, F = load("onsides")
    m = sqlite3.connect("file:../data/onsides/onsides.db?mode=ro", uri=True); m.row_factory = sqlite3.Row
    J = open("../data/onsides/release/annotations/jp-annot.json").read()
    jp = {x["label_id"]: x["adverse_events"] for x in json.loads(J)}
    for r in R:
        if r["표"] == "jp-annot.json":
            chk(json.dumps(r["줄"]) in [json.dumps(a) for a in jp[r["label_id"]]], r["줄"][0])
        else:
            w = r["줄"]; q = dict(m.execute("select * from product_adverse_effect where effect_id=?", (w["effect_id"],)).fetchone())
            chk(set(q) == set(w) and all(str(q[k]) == w[k] or abs(float(q[k]) - float(w[k])) < 1e-6 for k in w), w["effect_id"])
            F.add(m.execute("select meddra_name from vocab_meddra_adverse_effect where meddra_id=?", (w["effect_meddra_id"],)).fetchone()[0])
    table(t, F, {0}); table(t, F, {0}, 1)

if on("tac2017"):
    t, R, F = load("tac2017")
    for r in R:
        raw = open("../" + r["파일"]).read(); w = r["줄"]
        chk("<Mention " + " ".join(f'{k}="{v}"' for k, v in w.items()) + " />" in raw, w["id"])
        s = re.search(r'<Section [^>]*id="%s"[^>]*>(.*?)</Section>' % w["section"], raw, re.S)[1]
        s = html.unescape(s); got = " ".join(s[int(a):int(a) + int(b)] for a, b in zip(w["start"].split(","), w["len"].split(",")))
        chk(" ".join(got.split()) == " ".join(w["str"].split()), f'{w["id"]} 글자 위치 {got!r}')
    for x in re.findall(r'meddra_pt="([^"]*)" meddra_pt_id="(\d+)"', raw): F.update(x)
    F.add("")
    table(t, F, {0, 6, 8})

if on("mfds_api"):
    t, R, F = load("mfds_api")
    for r in R:
        d = json.load(open("../" + r["파일"]))
        chk(all(d[k] == v for k, v in r["줄"].items()), r["파일"]); chk(r["NB_DOC_DATA 일부"] in d["NB_DOC_DATA"], r["파일"] + " 글")
        chk(f'{len(d["NB_DOC_DATA"]):,}자' in t, "길이")
    table(t, F, {0, 5})

if on("e약은요"):
    t, R, F = load("e약은요")
    x = zipfile.ZipFile("data/eyak/guide.docx").open("word/document.xml"); W = "{http://schemas.openxmlformats.org/wordprocessingml/2006/main}"
    g = "".join(e.text or "" for e in ET.parse(x).getroot().iter(W + "t"))
    for k, v in R[0]["줄"].items(): chk(v.replace("\n", "") in g, k)
    table(t, F, set())
print(f"대조 {n}건, 어긋남 {bad}건")
sys.exit(bool(bad))
