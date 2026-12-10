"""모집단에서 전공 교차 슬라이스를 뽑는다 (약물유전체·약동학·인과추론).

사용: python3 -I slice.py <corpus.tsv> <슬라이스 이름> [최대 출력]
"""
import csv, re, sys
csv.field_size_limit(10**8)
SLICES = {
 "pgx":   r"\bpharmacogenom|\bpharmacogenet|\bCPIC\b|\bstar allele|\bdiplotype\b|\bCYP2[DC]\d|\bPharmGKB|\bdrug response",
 "pk":    r"\bpharmacokinetic|\bdosing\b|\bdose (?:optimi|selection)|\btherapeutic drug monitoring|\bPBPK\b|\bpharmacometric",
 "causal":r"\bmendelian randomi|\bcausal (?:inference|effect)|\binstrumental variable|\bcolocali|\btarget trial",
 "eval":  r"\bbenchmark|\bsystematic(?:ally)? (?:evaluat|compar)|\bhead-to-head|\bindependent(?:ly)? evaluat",
}
def norm(t): return re.sub(r"[^a-z0-9]", "", t.lower())
rows = list(csv.DictReader(open(sys.argv[1]), delimiter="\t"))
best = {}
for r in rows:
    k = norm(r["title"])
    if k and (k not in best or (best[k]["source"] == "PPR" and r["source"] != "PPR")):
        best[k] = r
rx = re.compile(SLICES[sys.argv[2]], re.I)
hit = [r for r in best.values() if rx.search(r["title"] + " " + r["abstract"])]
hit.sort(key=lambda r: (-int(r["cited"] or 0), r["year"]))
ev = re.compile(SLICES["eval"], re.I)
n_ev = sum(bool(ev.search(r["title"] + " " + r["abstract"])) for r in hit)
print(f"# {sys.argv[2]}: {len(hit)}편, 그중 평가·벤치마크 신호 {n_ev}편 ({100*n_ev/max(len(hit),1):.0f}%)")
for r in hit[:int(sys.argv[3]) if len(sys.argv) > 3 else 40]:
    print(f"{r['year']} {r['source']:3s} c={r['cited']:>4s} | {r['title'][:118]}")
