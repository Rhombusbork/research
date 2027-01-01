"""약 이름 하나로 미국 라벨을 받아 OnSIDES 모델을 돌린다.
사용: bash 해보기.sh 모델 <약 영어 이름>"""
import collections
import csv
import json
import os
import sys
import time
import urllib.error
import urllib.parse
import urllib.request

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from common import CUT, OUT, Scorer, build_tree, find_candidates, load_vocab


def fetch(drug):
    q = f'openfda.generic_name:"{drug}" AND openfda.product_type:"PRESCRIPTION" AND _exists_:adverse_reactions'
    u = "https://api.fda.gov/drug/label.json?" + urllib.parse.urlencode({"search": q, "sort": "effective_time:desc", "limit": 50})
    try:
        r = json.load(urllib.request.urlopen(u, timeout=60))["results"]
    except urllib.error.HTTPError as e:
        if e.code == 404:
            sys.exit(f"'{drug}' 이름의 미국 처방약 라벨을 찾지 못했다. 영어 성분명을 확인한다.")
        raise
    # 성분 수가 적은 라벨 우선, 그다음 최신 개정
    return min(r, key=lambda x: (len(x["openfda"].get("substance_name", [])) or 99, -int(x["effective_time"])))


def main():
    drug = " ".join(sys.argv[1:]).strip().lower()
    if not drug:
        sys.exit(__doc__)
    t0 = time.time()
    lab = fetch(drug)
    of = lab["openfda"]
    sec = {"AR": lab.get("adverse_reactions"), "BW": lab.get("boxed_warning"),
           "WP": lab.get("warnings_and_cautions") or lab.get("warnings")}
    print(f"라벨: {of.get('brand_name', ['?'])[0]} ({', '.join(of.get('substance_name', []))}) · 개정 {lab['effective_time']} · set_id {lab['set_id']}")
    pt, _ = load_vocab()
    tree = build_tree(pt)
    rows = [(s, c) for s, t in sec.items() if t for c in find_candidates(" ".join(t), tree, pt)]
    print(f"후보 {len(rows)}곳을 찾았다. 모델이 점수를 매긴다 …", flush=True)
    g = collections.defaultdict(list)
    for (s, c), v in zip(rows, Scorer().score([c.text for _, c in rows])):
        g[s, c.pt].append(v)
    table = sorted(((s, p, sum(v) / len(v), len(v)) for (s, p), v in g.items()), key=lambda x: (x[0], -x[2]))
    os.makedirs(OUT, exist_ok=True)
    path = f"{OUT}/{drug.replace(' ', '_').replace('/', '_')}.tsv"
    with open(path, "w", newline="", encoding="utf-8") as fh:
        w = csv.writer(fh, delimiter="\t")
        w.writerow(["섹션", "용어", "평균점수", "기준값", "나온횟수", "판정"])
        w.writerows([s, p, f"{v:.3f}", CUT[s], n, "이상반응" if v > CUT[s] else "아님"] for s, p, v, n in table)
    for s, name in (("BW", "박스 경고"), ("WP", "경고·주의"), ("AR", "이상반응")):
        r = [x for x in table if x[0] == s]
        if not r:
            print(f"\n[{name}] 이 섹션이 없거나 후보가 없다")
            continue
        yes, no = [x for x in r if x[2] > CUT[s]], [x for x in r if x[2] <= CUT[s]]
        print(f"\n[{name}] 후보 용어 {len(r)}개 → 이상반응 {len(yes)}개, 아님 {len(no)}개 (기준값 {CUT[s]})")
        for title, part in (("이상반응", yes), ("아님", no)):
            print(f"  {title}: " + ", ".join(f"{p} {v:.2f}" for _, p, v, _ in part[:12]) + (" …" if len(part) > 12 else ""))
    print(f"\n전체 표: {path}\n걸린 시간 {time.time() - t0:.0f}초")


main()
