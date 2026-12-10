"""모집단에서 중복(프리프린트-게재본)을 지우고 무작위 표본을 뽑는다.

중복 판정: 제목을 소문자 영숫자로 정규화해 같으면 같은 논문. 게재본(MED)을 남긴다.
사용:
  python3 -I sample.py <corpus.tsv> <표본 수> <seed> <표본 TSV>      # 표본 저장
  python3 -I sample.py --show <표본 TSV> <시작> <끝> [초록 글자 수]  # 판독용 출력
"""
import csv, random, re, sys

csv.field_size_limit(10**8)


def norm(t):
    return re.sub(r"[^a-z0-9]", "", t.lower())


def load(p):
    return list(csv.DictReader(open(p), delimiter="\t"))


def dedupe(rows):
    best = {}
    for r in rows:
        k = norm(r["title"])
        if not k:
            continue
        if k not in best or (best[k]["source"] == "PPR" and r["source"] != "PPR"):
            best[k] = r
    return list(best.values())


if __name__ == "__main__":
    if sys.argv[1] == "--show":
        rows = load(sys.argv[2])
        a, b = int(sys.argv[3]), int(sys.argv[4])
        n = int(sys.argv[5]) if len(sys.argv) > 5 else 700
        h = n * 2 // 5                     # 앞 40%: 목적, 뒤 60%: 결과·검증 (검증 축 판독용)
        for i, r in enumerate(rows[a:b], start=a):
            ab = r["abstract"]
            print(f"[{i}] {r['year']} {r['source']} {r['journal'][:40]} | {r['title']}")
            body = ab if len(ab) <= n else ab[:h] + " … " + ab[-(n - h):]
            print("    " + body)
        sys.exit()
    rows = load(sys.argv[1])
    uniq = dedupe(rows)
    sys.stderr.write(f"원본 {len(rows)} → 중복 제거 {len(uniq)}\n")
    uniq.sort(key=lambda r: (r["source"], r["id"]))   # 정렬 후 seed 고정 → 재현 가능
    random.seed(int(sys.argv[3]))
    s = random.sample(uniq, int(sys.argv[2]))
    with open(sys.argv[4], "w", newline="") as f:
        w = csv.DictWriter(f, fieldnames=list(s[0].keys()), delimiter="\t")
        w.writeheader()
        w.writerows(s)
    sys.stderr.write(f"표본 {len(s)}편 저장\n")
