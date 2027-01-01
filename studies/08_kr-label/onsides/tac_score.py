"""공개 모델을 TAC 2017 라벨로 채점한다.
사용: tac_score.py predict      TAC test(gold) 라벨 100건에 점수를 매겨 저장한다(노트북 CPU로 약 7시간)
      tac_score.py predict all  test + 모델이 안 본 train 라벨까지 (약 8시간, 추정)
      tac_score.py table        저장된 점수로 표를 만든다(몇 초)
      tac_score.py label <약>   test 라벨 하나를 정답과 나란히 본다
규칙(OnSIDES v2.1.1 저장소의 TAC 비교와 같다): 약마다 용어별 점수를 평균해 기준값과 비교하고,
사람이 붙인 PT 이름과 같으면 맞은 것으로 센다. micro는 전체 합산, macro는 라벨별 값의 평균이다."""
import collections
import glob
import json
import os
import random
import sys
import time

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from common import CUT, OUT, SECTION, TAC, Scorer, build_tree, find_candidates, load_vocab

P = f"{OUT}/tac_점수.json"
# 저자 수치: onsides v2.1.1 저장소 notebooks/Experiment 10E(bestepoch, TAC 45/5/50, AR, 공식 채점 스크립트)
AUTHOR = (91.50, 83.01, 87.05)
FILES = sorted(glob.glob(f"{TAC}/gold_xml/*.xml") + glob.glob(f"{TAC}/train_xml/*.xml"))


def is_gold(f):
    return "/gold_xml/" in f


def read(f):
    """약 이름, {섹션: 글}, {섹션: 정답 PT}, 라벨 전체 정답 PT"""
    from lxml import etree
    r = etree.parse(f).getroot()
    sid = {s.get("id"): SECTION[s.get("name")] for s in r.iter("Section")}
    text = {sid[s.get("id")]: s.text or "" for s in r.iter("Section")}
    norm = {x.get("str"): {n.get("meddra_pt").lower() for n in x if n.get("meddra_pt")} for x in r.iter("Reaction")}
    gold = {s: set() for s in text}
    for m in r.iter("Mention"):
        if m.get("type") == "AdverseReaction":
            gold[sid[m.get("section")]] |= norm.get(" ".join(m.get("str").lower().split()), set())
    return r.get("drug").upper(), text, gold, set().union(*norm.values())


def split():
    """onsides 저장소 train.py의 split_train_val_test(seed 222, 방법 24)를 그대로 따라 한다."""
    drugs = sorted({read(f)[0] for f in FILES})
    assert len(drugs) == 200, len(drugs)
    random.seed(222)
    random.shuffle(drugs)
    return {d: ("학습" if i < 160 else "검증" if i < 180 else "시험") for i, d in enumerate(drugs)}


def predict(with_unseen=False):
    """중간에 끊겨도 이어서 돈다: 라벨 20건마다 저장하고, 다시 부르면 남은 라벨만 센다."""
    t0 = time.time()
    pt, _ = load_vocab()
    tree, sp = build_tree(pt), split()
    todo = []
    for f in FILES:
        d, text, _, _ = read(f)
        if is_gold(f) or (with_unseen and sp[d] == "시험"):
            todo.append((d, text))
    os.makedirs(OUT, exist_ok=True)
    done = json.load(open(P))["점수"] if os.path.exists(P) else {}
    scored = {k.split("|", 1)[0] for k in done}
    left = [x for x in todo if x[0] not in scored]
    print(f"라벨 {len(todo)}건 중 {len(left)}건 남음", flush=True)
    sc = Scorer() if left else None
    for i in range(0, len(left), 20):
        part = left[i:i + 20]
        rows = [(f"{d}|{s}|{c.pt}", c.text) for d, text in part
                for s, t in text.items() for c in find_candidates(t, tree, pt)]
        for (k, _), x in zip(rows, sc.score([r[1] for r in rows])):
            done.setdefault(k, []).append(round(x, 4))
        json.dump({"초": round(time.time() - t0), "라벨": len(scored) + i + len(part), "점수": done},
                  open(P + ".tmp", "w"), ensure_ascii=False)
        os.replace(P + ".tmp", P)
        print(f"{i + len(part)}/{len(left)} 라벨 · {time.time() - t0:.0f}초 · 저장함", flush=True)
    print(f"저장 {P} · {time.time() - t0:.0f}초")


def prf(tp, fp, fn):
    p = 100 * tp / (tp + fp) if tp else 0
    r = 100 * tp / (tp + fn) if tp else 0
    return p, r, 2 * p * r / (p + r) if p + r else 0


def table():
    sp, pred, cand, lab = split(), collections.defaultdict(set), collections.defaultdict(set), {}
    for k, v in json.load(open(P))["점수"].items():
        d, s, p = k.split("|", 2)
        cand[d, s].add(p)
        if sum(v) / len(v) > CUT[s]:
            pred[d, s].add(p)
    for f in FILES:
        d, _, gold, whole = read(f)
        lab[d] = (is_gold(f), gold, whole)
    test = [d for d in lab if lab[d][0]]
    groups = {"TAC test 전부": test,
              "  그중 모델이 학습한 라벨": [d for d in test if sp[d] == "학습"],
              "  그중 모델이 안 본 라벨": [d for d in test if sp[d] == "시험"],
              "안 본 라벨 전부(TAC train 포함)": [d for d in lab if sp[d] == "시험"]}
    out = []
    for name, ds in groups.items():
        ds = [d for d in ds if any(k[0] == d for k in cand)]   # 아직 점수를 안 매긴 라벨은 뺀다
        if not ds:
            continue
        for sec in ("AR", "전체"):
            c, hit, n = [], 0, 0
            for d in ds:
                ss = [s for s in lab[d][1] if sec in ("전체", s)]
                if not ss:
                    continue
                g = lab[d][2] if sec == "전체" else lab[d][1][sec]
                p = set().union(*(pred[d, s] for s in ss))
                c.append((len(g & p), len(p - g), len(g - p)))
                hit += len(g & set().union(*(cand[d, s] for s in ss)))
                n += len(g)
            mi = prf(*map(sum, zip(*c)))
            ma = [sum(x) / len(c) for x in zip(*(prf(*x) for x in c))]
            out.append(dict(묶음=name.strip(), 섹션=sec, 라벨=len(c), micro_P=mi[0], micro_R=mi[1], micro_F1=mi[2],
                            macro_P=ma[0], macro_R=ma[1], macro_F1=ma[2], 재현율_상한=100 * hit / n, 기준값=CUT["AR"]))
    json.dump(out, open(f"{OUT}/tac_채점.json", "w"), ensure_ascii=False, indent=1)
    print("섹션  라벨  정밀도  재현율  micro-F1  macro-F1  재현율상한  묶음")
    for r in out:
        print(f"{r['섹션']:<5}{r['라벨']:>4}{r['micro_P']:>9.2f}{r['micro_R']:>8.2f}{r['micro_F1']:>9.2f}{r['macro_F1']:>10.2f}{r['재현율_상한']:>10.2f}    {r['묶음']}")
    print("AR     99{:>9.2f}{:>8.2f}{:>9.2f}{:>10}{:>10}    저자 수치(v2.1.1 모델, TAC test를 학습에 안 씀)".format(*AUTHOR, "85.40", "-"))
    print("\n재현율상한: 정답 용어 가운데 우리 용어집으로 라벨에서 찾을 수 있는 비율. MedDRA 전체가 없어 논문보다 낮다.")


def one(drug):
    f = f"{TAC}/gold_xml/{drug}.xml"
    found = [x for x in FILES if is_gold(x) and os.path.basename(x)[:-4].upper() == drug.upper()]
    if not found:
        sys.exit(f"TAC test 라벨에 없는 이름이다({os.path.basename(f)}). 있는 이름: "
                 + ", ".join(os.path.basename(x)[:-4] for x in FILES if is_gold(x)))
    d, text, gold, _ = read(found[0])
    print(f"{d} · 공개 모델을 만들 때 이 라벨의 쓰임: {split()[d]}")
    score = json.load(open(P))["점수"]
    for s in text:
        p = {k.split("|", 2)[2] for k, v in score.items() if k.startswith(f"{d}|{s}|") and sum(v) / len(v) > CUT[s]}
        g = gold[s]
        print(f"\n[{s}] 정답 {len(g)}개, 모델 {len(p)}개, 일치 {len(p & g)}개")
        for title, x in (("맞음", p & g), ("더 찾음", p - g), ("놓침", g - p)):
            print(f"  {title}: {', '.join(sorted(x))}")


if __name__ == "__main__":
    a = sys.argv[1:]
    if a[:1] == ["predict"] and len(a) <= 2 and a[1:] in ([], ["all"]):
        predict(a[1:] == ["all"])
    elif a == ["table"]:
        table()
    elif len(a) == 2 and a[0] == "label":
        one(a[1])
    else:
        sys.exit(__doc__)
