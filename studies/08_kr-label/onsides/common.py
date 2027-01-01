"""OnSIDES 실습 공통 부품: 용어집, 후보 찾기, 입력 문장 만들기, 모델 점수.
원본 코드 기준: tatonetti-lab/onsides 086f75f 의 construct_training_data.py (방법 14).
원본과 다른 점: MedDRA 전체 용어집은 계정·약관이 필요해 쓰지 못한다. 대신 릴리스 v3.1.1의
용어표와 TAC train 라벨 주석의 용어만 쓴다. test 라벨의 주석은 용어집에 넣지 않는다."""
import csv
import glob
import os
import sys
from collections import namedtuple

D = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
REL = f"{D}/data/onsides/release/csv"
TAC = f"{D}/data/tac2017"
MODEL = f"{D}/data/onsides-bert"
OUT = f"{D}/onsides/out"
# 기준값. ReLU를 거친 is_event 점수에 적용한다. 저자가 바로 이 모델의 검증 라벨에서 F1이 가장 높은 값으로 정했고
# (analyses/threshold.ipynb), 공개 데이터베이스를 내보낼 때도 쓴다(snakemake/onsides/export/threshold.sql).
# 모델 카드의 섹션별 값(AR 0.6926, BW 0.8713, WP 0.5878)은 이 모델에서 정밀도가 카드 수치만큼 나오지 않아 쓰지 않는다
# (채점/참고_2c-tac.md).
CUT = dict.fromkeys(("AR", "BW", "WP"), 3.258)
SECTION = {"adverse reactions": "AR", "boxed warnings": "BW", "warnings and precautions": "WP"}
Cand = namedtuple("Cand", "term pt start text")


def load_vocab():
    """{소문자 용어: PT 이름(소문자)}, PT를 모르는 하위 용어 집합"""
    from lxml import etree
    d, orphan = {}, set()
    for r in csv.DictReader(open(f"{REL}/vocab_meddra_adverse_effect.csv", encoding="utf-8")):
        t = r["meddra_name"].lower()
        d[t] = t
        if r["meddra_term_type"] != "PT":
            orphan.add(t)
    for f in sorted(glob.glob(f"{TAC}/train_xml/*.xml")):
        for n in etree.parse(f).iter("Normalization"):
            pt = (n.get("meddra_pt") or "").lower()
            if not pt:
                continue
            d.setdefault(pt, pt)
            llt = (n.get("meddra_llt") or "").lower()
            if llt:
                d[llt] = pt
                orphan.discard(llt)
    return d, orphan


def build_tree(terms):
    import ahocorasick
    a = ahocorasick.Automaton()
    for t in terms:
        a.add_word(t, t)
    a.make_automaton()
    return a


def find_candidates(text, tree, pt, tag="exact", nwords=125, before=0.125):
    """라벨 글에서 용어를 모두 찾고, 모델이 읽을 문장(용어 + 앞뒤 문맥, 용어 자리는 EVENT)을 만든다."""
    text = " ".join(text.split()).lower()
    out = []
    for end, t in tree.iter(text):
        s = end - len(t) + 1
        n = nwords - 2 * len(t.split())
        b, a = max(int(n * before), 1), max(int(n * (1 - before)), 1)
        w = [t] + ([tag] if tag else []) + text[:s].split()[-b:] + ["EVENT"] + text[end + 1:].split()[:a]
        out.append(Cand(t, pt[t], s, " ".join(w)))
    return out


class Scorer:
    def __init__(self):
        import torch
        from transformers import AutoTokenizer, BertForSequenceClassification
        self.torch = torch
        self.tok = AutoTokenizer.from_pretrained(MODEL)
        # 표준 클래스로 연다. 내려받은 파이썬 코드는 실행하지 않는다.
        self.m = BertForSequenceClassification.from_pretrained(MODEL).eval()

    def score(self, texts, batch=32, every=None):
        """문장마다 is_event 점수. 같은 문장은 한 번만, 길이순으로 묶어 계산한다."""
        torch, u, s = self.torch, sorted(set(texts), key=len), {}
        with torch.inference_mode():
            for i in range(0, len(u), batch):
                part = u[i:i + batch]
                b = self.tok(part, padding=True, truncation=True, max_length=256, return_tensors="pt")
                for t, v in zip(part, torch.relu(self.m(**b).logits)[:, 1].tolist()):
                    s[t] = v
                if every and (i // batch) % every == 0:
                    print(f"{i + len(part)}/{len(u)}", file=sys.stderr, flush=True)
        return [s[t] for t in texts]
