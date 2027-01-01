#!/usr/bin/env python3
"""보충자료 xlsx에서 정답표를 뽑는다. 사용: python3 -I code/보충자료_정답표.py data
  MOESM3 -> truth.json      (DILI 226약: 약이름, 사람주석, 논문출력, 근거, SETID)
  MOESM4 -> truth_dict.json (DICT 1,184약: 상품명, 성분명, 근거, SETID, 논문출력, DICT_Concern)
  MOESM5 -> truth_ae.json   (AE 추출 187약: 입력, SETID, 정답 용어, 논문 P/R/F1)
원본은 건드리지 않는다. xlsx는 zip+xml이므로 표준 라이브러리만으로 읽는다."""
import html, json, os, re, sys, zipfile

SRC = os.path.expanduser(f"{os.path.dirname(os.path.dirname(os.path.abspath(__file__)))}/../data/askfdalabel")
OUT = sys.argv[1] if len(sys.argv) > 1 else "data"


def sheet_rows(path, sheet="sheet2.xml"):
    z = zipfile.ZipFile(path)
    ss = [html.unescape("".join(re.findall(r"<t[^>]*>([^<]*)</t>", x)))
          for x in re.findall(r"<si>(.*?)</si>", z.read("xl/sharedStrings.xml").decode(), re.S)]
    rows = []
    for r in re.findall(r"<row .*?</row>", z.read(f"xl/worksheets/{sheet}").decode(), re.S):
        cells = {}
        for a, b in re.findall(r'<c ([^>]*?)(?:/>|>(.*?)</c>)', r, re.S):
            ref = re.search(r'r="([A-Z]+)\d+"', a)
            v = re.search(r"<v>(.*?)</v>", b or "")
            v = v.group(1) if v else ""
            cells[ref.group(1) if ref else ""] = ss[int(v)] if 't="s"' in a and v != "" else v
        n = max((len(k) * 26 + ord(k[-1]) - 65 for k in cells if k), default=-1)
        rows.append([cells.get(col_name(i), "") for i in range(n + 1)])
    return rows


def col_name(i):
    s = ""
    i += 1
    while i:
        i, r = divmod(i - 1, 26)
        s = chr(65 + r) + s
    return s


def dump(name, obj, note):
    json.dump(obj, open(f"{OUT}/{name}", "w"), ensure_ascii=False, indent=1)
    print(f"{name}: {len(obj)}행 · {note}")


def main():
    r3 = sheet_rows(f"{SRC}/MOESM3.xlsx")
    dump("truth.json", [r[:6] for r in r3[1:] if r and r[0]], "DILI (약, 사람주석, 논문출력, 근거, SETID, 제품용도)")
    r4 = sheet_rows(f"{SRC}/MOESM4.xlsx")
    dump("truth_dict.json", [r[:7] for r in r4[1:] if r and r[0]],
         "DICT (상품명, 성분명, 근거, SETID, 제품용도, 논문출력, DICT_Concern)")
    r5 = sheet_rows(f"{SRC}/MOESM5.xlsx")
    dump("truth_ae.json", [r[:12] for r in r5[1:] if r and r[0]],
         "AE 추출 (입력, 약-용도, SETID, 정답용어, 논문답, 놓친용어, 새발견, 정답수, 실제놓침, P, R, F1)")


main()
