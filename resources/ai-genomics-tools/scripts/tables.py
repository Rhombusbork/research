"""논문 HTML(arXiv)·XML(PMC)에서 표와 표 캡션, 모델 이름이 든 문장을 텍스트로 뽑는다.

사용:  python3 -I tables.py <파일> [키워드 정규식]
축 2-9(기반 모델 비교)에서 모델별 점수표를 사람이 읽기 쉽게 꺼내는 용도.
"""
import html, re, sys

path = sys.argv[1]
kw = re.compile(sys.argv[2] if len(sys.argv) > 2 else r"GPT|Claude|Gemini|Opus|Sonnet|Llama|DeepSeek|Qwen|Grok", re.I)
raw = open(path, encoding="utf-8", errors="ignore").read()


def clean(s):
    s = re.sub(r"<(script|style|math)[^>]*>.*?</\1>", " ", s, flags=re.S)
    s = re.sub(r"<annotation[^>]*>.*?</annotation>", " ", s, flags=re.S)
    s = re.sub(r"</t[dh]>", " | ", s)
    s = re.sub(r"</tr>", "\n", s)
    s = re.sub(r"<[^>]+>", " ", s)
    s = html.unescape(s)
    return re.sub(r"[ \t]+", " ", s)


tables = re.findall(r"<(?:figure|table-wrap)[^>]*>.*?</(?:figure|table-wrap)>", raw, flags=re.S)
n = 0
for t in tables:
    if "<table" not in t:
        continue
    txt = clean(t)
    if not kw.search(txt):
        continue
    n += 1
    lines = [l.strip() for l in txt.splitlines() if l.strip()]
    print(f"\n===== 표 {n} =====")
    print("\n".join(lines)[:3500])

body = clean(raw)
sents = re.findall(r"[^.]{20,400}\.", body)
print("\n===== 모델 이름이 든 문장 (최대 40) =====")
for s in [s.strip() for s in sents if kw.search(s)][:40]:
    print("- " + s)
