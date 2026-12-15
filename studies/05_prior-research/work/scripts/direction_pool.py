"""방향별 후보 풀: 동반 코드(K1·K2)가 있는 논문을 6개 방향 신호로 태그하고, Claude가 초록을 읽을 판독 파일을 만든다.
결정적 신호만 쓴다(LLM 없음). 고르는 일은 Claude가 reading.md를 읽고 한다.
Usage: python -I direction_pool.py <results/2026-12-13_top> <results/2026-12-14_utility> <out_dir> [--per-dir 70]

방향(2026-12-15, 사용자와 합의):
  D1 질문형     코드는 평범, 질문·자료 결합이 기여. 기여=발견 + 공개 자료 재사용 신호 + 새 실험 신호 적음
  D2 방법형     특수한 아이디어로 만든 방법·알고리즘. 기여=방법·도구 + "we develop/present ... method/algorithm"
  D3 자원형     전수 계산·통합 자원(아틀라스, 전수 예측, 데이터베이스)
  D4 벤치마크형 고정 정답지로 여러 도구·방법을 잼
  D5 연장형     공개 요약통계·코호트 재분석(GWAS, MR, 미세매핑, PRS) — 다른 형질·약물로 다시 돌릴 수 있음
  D6 모델형     사전학습·기초 모델을 만들거나 적용
  제외 신호     E1(새 실험·임상시험이 핵심) 점수는 감점으로만 쓴다. K3·K4(남의 도구)는 풀에 넣지 않는다.
"""
import csv, json, re, sys
from collections import defaultdict
from pathlib import Path

TOP, UTIL, OUT = (Path(a).resolve() for a in sys.argv[1:4])
PER = int(sys.argv[sys.argv.index("--per-dir") + 1]) if "--per-dir" in sys.argv else 70
OUT.mkdir(parents=True, exist_ok=True)
csv.field_size_limit(10**9)

def tsv(p): return list(csv.DictReader(open(p, encoding="utf-8"), delimiter="\t"))
rows = {}
for l in open(UTIL / "rows.jsonl", encoding="utf-8"):
    r = json.loads(l); rows[r["key"]] = r
abstracts = json.load(open(UTIL / "abstracts.json", encoding="utf-8"))
papers = {p["openalex"]: p for p in tsv(TOP / "papers.tsv")}
access = {a["openalex"]: a for a in tsv(TOP / "access.tsv")}
repos_of = defaultdict(list)
for l in tsv(TOP / "links.tsv"):
    if l["kind"] != "repo": continue
    m = re.match(r"github\.com/([^/]+/[^/#?]+)", l["target"].lower())
    if not m: continue
    k = m.group(1).removesuffix(".git")
    r = rows.get(k)
    if r and r["role"] in ("K1", "K2") and r not in repos_of[l["openalex"]]:
        repos_of[l["openalex"]].append(r)

def n(pat, t): return len(re.findall(pat, t, re.I))
E1 = r"\bNCT\d|randomi[sz]ed|phase (?:1|2|3|I{1,3})\b|clinical trial|\bmice\b|\bmouse\b|zebrafish|organoid|knock-?out|\bwe (?:generated|sequenced|profiled|recruited|enrolled|engineered)|xenograft|in vivo|patients were|cryo-?EM|crystal structure"
PUB = r"publicly available|public data|UK Biobank|\bTCGA\b|GTEx|gnomAD|All of Us|FinnGen|biobank|electronic health record|\bEHR\b|summary statistics|ClinVar|PharmGKB|FAERS|claims data|registry|\bGEO\b|existing data|meta-analys|across \d[\d,]* (?:studies|cohorts|datasets|countries)|\bdatabase|nationwide|population-based"
SIG = {
    "D1": PUB + r"|associat|risk of|prevalence|incidence|disparit|trend|we (?:analy[sz]ed|examined|quantified|estimated|leveraged|integrated|linked)",
    "D2": r"we (?:develop|developed|present|introduce|propose)d?\b.{0,80}(?:method|algorithm|framework|approach|tool|statistical|computational)|novel (?:method|algorithm|framework|approach)|outperform",
    "D3": r"\batlas\b|\bresource\b|catalog(?:ue)?\b|compendium|\bdatabase\b|all possible|proteome-wide|genome-wide (?:map|prediction|catalog)|reference (?:map|panel)|we (?:provide|release|make available)",
    "D4": r"benchmark|systematic(?:ally)? (?:evaluat|assess|compar)|gold[- ]standard|ground truth|head-to-head|compared? (?:\d+|several|multiple|existing) (?:methods|tools|algorithms|models)",
    "D5": r"\bGWAS\b|genome-wide association|summary statistics|Mendelian randomi[sz]ation|fine-?mapping|polygenic|\bPRS\b|colocali[sz]ation|\bTWAS\b|heritability|genetic correlation|biobank",
    "D6": r"foundation model|pre-?trained|language model|\btransformer|large-scale model|self-supervised|deep learning model|generative model|\bLLM",
}
CONTRIB = {"D1": "발견", "D2": "방법·도구", "D3": "자원", "D4": "벤치마크", "D5": "발견", "D6": "방법·도구"}

def trim(a):
    a = re.sub(r"(?<=[a-z\)])\d+(?:[-–,]\d+)*(?=[\s.,;])", "", a or "")      # 인용 번호
    s = re.split(r"(?<=[.!?])\s+", a.strip())
    i = next((j for j, x in enumerate(s) if re.match(r"(Here|We |In this|Using|To |This study|Our )", x)), 0)
    keep = ([s[0]] if i > 1 else s[:i]) + s[i:]
    t = " ".join(keep)
    return t[:1100] + ("…" if len(t) > 1100 else "")

pool = []
for oa, rs in repos_of.items():
    p, ab = papers.get(oa), abstracts.get(oa, "")
    if not p or not ab: continue
    acc = access.get(oa, {})
    contrib = sorted({r["contribution"] for r in rs})
    gen = max(r["generality"] for r in rs); ncode = max(r["n_code"] for r in rs)
    model = any(r["model_def"] for r in rs); gpu = max(r["gpu_mentions"] for r in rs)
    feas = "Y" if any(r["feasible"] == "Y" for r in rs) else ("조건부" if any(r["feasible"] == "조건부" for r in rs) else "N")
    dc = acc.get("data_class", "") or rs[0]["data_class"]
    e1 = n(E1, ab)
    sc = {}
    for d, pat in SIG.items():
        s = n(pat, ab) + (2 if CONTRIB[d] in contrib else 0)
        if d == "D1": s += (1 if dc == "public" else -1) - 1.5 * e1 - (1 if "방법·도구" in contrib and "발견" not in contrib else 0)
        if d == "D2": s += (1 if gen >= 5 else 0) - 0.5 * e1
        if d == "D3": s += 2 if "자원" in contrib else 0
        if d == "D5": s += (1 if dc == "public" else 0) - 0.5 * e1
        if d == "D6": s += (2 if model else 0) - (1 if feas == "N" else 0)
        if d != "D6" and feas == "N": s -= 0.5
        sc[d] = s
    pool.append(dict(oa=oa, title=p["title"], journal=p["journal"], date=p["date"][:7], doi=p["doi"], pct=p["pct"],
                     contrib="/".join(contrib), data=dc, e1=e1, gen=gen, ncode=ncode, model="Y" if model else "",
                     gpu=gpu, feas=feas, repos=" ".join(r["repo"] for r in rs),
                     lic="/".join(sorted({r["license"] or "없음" for r in rs})),
                     data_avail=re.sub(r"\s+", " ", acc.get("data_avail", ""))[:220], ab=trim(ab), **sc))

cols = ["oa", "journal", "date", "doi", "title", "contrib", "data", "e1", "gen", "ncode", "model", "gpu", "feas", "lic", "repos"] + list(SIG)
with open(OUT / "pool.tsv", "w", encoding="utf-8", newline="") as f:
    w = csv.DictWriter(f, cols, delimiter="\t", extrasaction="ignore"); w.writeheader(); w.writerows(pool)

chosen = defaultdict(list)
for d in SIG:
    for x in sorted((x for x in pool if x[d] > 0), key=lambda x: (-x[d], -float(x["pct"] or 0)))[:PER]:
        chosen[x["oa"]].append(d)
order = sorted(chosen, key=lambda oa: (min(chosen[oa]), oa))
by = {x["oa"]: x for x in pool}
with open(OUT / "reading.md", "w", encoding="utf-8") as f:
    f.write(f"# 방향별 판독 풀 — 논문 {len(order)}편 (방향당 신호 상위 {PER}, 중복 합침)\n\n")
    for i, oa in enumerate(order, 1):
        x = by[oa]
        f.write(f"[{i}] {','.join(chosen[oa])} | {x['journal']} {x['date']} | {x['title']}\n"
                f"기여 {x['contrib']} · 자료 {x['data']} · E1 {x['e1']} · 범용 {x['gen']} · 코드 {x['ncode']} · 모델 {x['model'] or '-'} · GPU {x['gpu']} · 실행 {x['feas']} · {x['repos']}\n"
                f"{x['ab']}\n자료: {x['data_avail']}\n\n")
print(f"pool {len(pool)} papers · reading {len(order)} · per direction", {d: sum(d in v for v in chosen.values()) for d in SIG})
