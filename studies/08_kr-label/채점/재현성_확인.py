#!/usr/bin/env python3
"""실행 재현성 항목을 기계로 잰다. 사용: python3 -I 채점/재현성_확인.py
판정은 통과·불합격만 찍고 근거를 한 줄로 붙인다. 16번(새 셸 실행)은 셸에서 따로 잰다."""
import ast
import csv
import glob
import os
import re
import subprocess
import sys

D = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
R = []


def j(n, name, ok, why):
    R.append((n, name, "통과" if ok else "불합격", why))


def read(p):
    f = os.path.join(D, p)
    return open(f, encoding="utf-8").read() if os.path.exists(f) else ""


req = read("requirements.txt")
lines = [x.strip() for x in req.splitlines() if x.strip() and not x.startswith(("#", "-"))]
j(1, "의존 목록 파일", bool(lines), "requirements.txt %d줄" % len(lines))
j(2, "판 고정", bool(lines) and all("==" in x for x in lines),
  "== 없는 줄 %s" % ([x for x in lines if "==" not in x] or "없음"))

STD = set(sys.stdlib_module_names)
ALIAS = {"ahocorasick": "pyahocorasick", "PIL": "pillow", "yaml": "PyYAML", "sklearn": "scikit-learn"}
mods = set()
pyfiles = glob.glob(f"{D}/onsides/*.py") + glob.glob(f"{D}/중간보고/*.py") + glob.glob(f"{D}/채점/*.py")
for f in pyfiles:
    for node in ast.walk(ast.parse(open(f, encoding="utf-8").read())):
        if isinstance(node, ast.Import):
            mods |= {a.name.split(".")[0] for a in node.names}
        elif isinstance(node, ast.ImportFrom) and node.level == 0 and node.module:
            mods.add(node.module.split(".")[0])
local = {os.path.basename(f)[:-3] for f in pyfiles}
ext = {ALIAS.get(m, m).lower() for m in mods - STD - local}
have = {re.split("[=<>]", x)[0].strip().lower() for x in lines}
j(3, "import 전부 목록에 있음", ext <= have, "빠진 것 %s" % (sorted(ext - have) or "없음"))
j(4, "설치가 목록을 씀", "-r requirements.txt" in read("설치.sh"), "설치.sh")

rows = list(csv.DictReader(open(f"{D}/자료목록.tsv"), delimiter="\t"))
got = [r for r in rows if r["받기"] == "예"]
empty = [r["항목"] for r in got if r["버전"].strip() in ("", "-")]
j(5, "외부 자료 판 고정", not empty, "받아 온 %d행 중 버전 빈 칸 %s" % (len(got), empty or "없음"))

res = list(csv.DictReader(open(f"{D}/받기결과.tsv"), delimiter="\t"))
p = subprocess.run([sys.executable, "-I", f"{D}/받기.py", "--확인"], capture_output=True, text=True, cwd=D)
tail = ((p.stdout or p.stderr).strip().splitlines() or [""])[-1]
j(6, "해시 기록·재확인",
  all(len(r["sha256"]) == 64 for r in res) and p.returncode == 0
  and tail == "해시 확인: %d/%d 같음" % (len(res), len(res)),
  "sha256 %d/%d행 · 확인 종료코드 %d: %s" % (sum(1 for r in res if len(r["sha256"]) == 64), len(res), p.returncode, tail))

# -z: 한글 파일 이름을 git이 따옴표로 감싸 바꾸지 않게 한다
tracked = set(subprocess.run(["git", "ls-files", "-z"], capture_output=True, text=True, cwd=D).stdout.split("\0"))
need = {"설치.sh", "해보기.sh", "받기.py", "requirements.txt"} | {os.path.relpath(f, D) for f in pyfiles}
j(7, "스크립트 버전 관리", need <= tracked, "추적 안 된 것 %s" % (sorted(need - tracked) or "없음"))

tac = read("onsides/tac_score.py")
j(8, "시드 기록", "random.seed(222)" in tac and "split_train_val_test" in tac, "tac_score.py split()")

outs = glob.glob(f"{D}/onsides/out/*.json") + glob.glob(f"{D}/onsides/out/*.tsv")
j(9, "중간 결과 저장", len(outs) >= 2, str(sorted(os.path.basename(x) for x in outs)))

gen = read("중간보고/만들기.py")
nums = re.findall(r"(?<![\w.=(])\d{2,3}\.\d(?!\d*\))", gen)
j(10, "그림 뒤 원자료", not nums, "하드코딩 수치 %s" % (nums or "없음"))

guide = read("try-guide.md")
j(11, "결과표+명령 동거", "해보기.sh 채점" in guide and "micro-F1" in guide, "try-guide.md 3번 절")
j(12, "손 작업 없음", not re.search(r"손으로 (고쳐|바꿔|적어)|직접 고쳐", guide), "try-guide.md")
j(13, "평가 코드", os.path.exists(f"{D}/onsides/tac_score.py") and "tac_score" in read("해보기.sh"),
  "해보기.sh 채점 → onsides/tac_score.py")
j(14, "모델 경로", any("가중치" in r["항목"] and r["버전"].strip() for r in rows), "자료목록.tsv")
j(15, "시간·환경 기록", bool(re.search(r"\d+초", guide)) and "CPU" in guide and "GPU" in guide, "try-guide.md")
j(17, "이어 돌리기", "os.replace(P" in tac and "남음" in tac, "tac_score.predict 체크포인트")

for n, name, v, why in sorted(R):
    print("%3d %-4s %s — %s" % (n, v, name, why))
bad = [r[0] for r in R if r[2] != "통과"]
print("통과 %d / %d · 불합격 %s (16번은 셸에서 따로 잰다)" % (len(R) - len(bad), len(R), bad or "없음"))
