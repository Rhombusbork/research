#!/usr/bin/env python3
"""자료목록.tsv에서 내려받기로 표시된 행을 data/ 로 받고 sha256을 적는다.
사용: python3 -I 받기.py [항목일부]     내려받기
      python3 -I 받기.py --확인        이미 받은 파일의 sha256을 받기결과.tsv와 맞춰 본다"""
import csv, hashlib, os, subprocess, sys, time

D = os.path.dirname(os.path.abspath(__file__))
DATA = os.path.join(D, "data")


def sha256(path):
    h = hashlib.sha256()
    with open(path, "rb") as f:
        for b in iter(lambda: f.read(1 << 20), b""):
            h.update(b)
    return h.hexdigest()


def verify():
    """받기결과.tsv의 해시와 실제 파일을 맞춰 본다. 하나라도 다르면 종료코드 1."""
    rows = [l.split("\t") for l in open(os.path.join(D, "받기결과.tsv")).read().splitlines()[1:] if l.strip()]
    same, bad = 0, []
    for c in rows:
        path = os.path.join(DATA, c[2])
        if c[3] != "받음":
            bad.append((c[2], "받기 실패로 남아 있음"))
        elif not os.path.exists(path):
            bad.append((c[2], "파일 없음"))
        elif sha256(path) != c[5]:
            bad.append((c[2], "해시 다름"))
        else:
            same += 1
    for p, why in bad:
        print("다름\t%s\t%s" % (p, why))
    print("해시 확인: %d/%d 같음" % (same, len(rows)))
    return 1 if bad else 0


if sys.argv[1:] == ["--확인"]:
    sys.exit(verify())
rows = list(csv.DictReader(open(os.path.join(D, "자료목록.tsv")), delimiter="\t"))
sel = sys.argv[1] if len(sys.argv) > 1 else ""
res = []
for r in rows:
    if r["받기"] != "예" or (sel and sel not in r["항목"]):
        continue
    dest = os.path.join(DATA, r["로컬경로"])
    os.makedirs(os.path.dirname(dest), exist_ok=True)
    ok, msg, t0 = False, "", time.time()
    for attempt in range(3):
        p = subprocess.run(["curl", "-sSL", "--retry", "2", "--retry-delay", "5", "-m", "1800",
                            "-A", "research-script", "-o", dest, "-w", "%{http_code}", r["url"]],
                           capture_output=True, text=True)
        code = p.stdout.strip()[-3:]
        if code == "200" and os.path.getsize(dest) > 0:
            ok, msg = True, "200"
            break
        msg = "HTTP %s %s" % (code, p.stderr.strip()[:80])
        time.sleep(20 * (attempt + 1))
    size = os.path.getsize(dest) if os.path.exists(dest) else 0
    sha = sha256(dest) if ok else ""
    res.append([r["논문"], r["항목"], r["로컬경로"], "받음" if ok else "실패", str(size), sha,
                msg, "%.0fs" % (time.time() - t0)])
    print("\t".join(res[-1][:5]), flush=True)

out = os.path.join(D, "받기결과.tsv")
old = {}
if os.path.exists(out):
    for line in open(out).read().splitlines()[1:]:
        c = line.split("\t")
        if len(c) > 2:
            old[c[2]] = c
for r in res:
    old[r[2]] = r
with open(out, "w") as f:
    f.write("논문\t항목\t로컬경로\t상태\t바이트\tsha256\t메모\t걸린시간\n")
    for c in old.values():
        f.write("\t".join(c) + "\n")
print("실패:", sum(1 for c in old.values() if c[3] != "받음"), "/", len(old))
