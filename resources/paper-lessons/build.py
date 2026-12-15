"""Build paper-lessons.md (reading view) and paper-lessons.tsv (flat) from lessons.yaml. Validates fields.
Usage: python3 build.py"""
import csv, sys, collections as C
from pathlib import Path
import yaml

D = Path(__file__).parent
E = yaml.safe_load((D / "lessons.yaml").read_text(encoding="utf-8"))
REQ = ["id", "kind", "cite", "ids", "stage", "did", "data", "result", "why", "lessons", "checklist", "advice", "evidence", "checked"]
KINDS = ["성공", "실패", "메타연구", "조언", "선점"]
STAGES = ["주제 선택", "자료", "분석", "코드", "검증", "출판"]
CHECK = {1: "선행 조회 먼저", 2: "빈칸의 이유", 3: "전제 측정", 4: "공식형·MR 단독 아님", 5: "사전 고정", 6: "독립 정답지·기준 모델",
         7: "누수 없음", 8: "코드 시험·재실행", 9: "스프레드시트 안 거침", 10: "효과크기 할인", 11: "부정 결과 계획", 12: "결정자 특정"}
err, ids = [], set()
for e in E:
    miss = [k for k in REQ if k not in e]
    if miss: err.append(f"{e.get('id')}: 빠진 필드 {miss}")
    if e.get("id") in ids: err.append(f"{e['id']}: id 중복")
    ids.add(e.get("id"))
    if e.get("kind") not in KINDS: err.append(f"{e.get('id')}: kind {e.get('kind')}")
    if any(s not in STAGES for s in e.get("stage", [])): err.append(f"{e.get('id')}: stage {e.get('stage')}")
    if any(c not in CHECK for c in e.get("checklist", [])): err.append(f"{e.get('id')}: checklist {e.get('checklist')}")
if err: sys.exit("\n".join(err))

kc = C.Counter(e["kind"] for e in E)
md = ["# 논문별 교훈 데이터베이스", "",
      "원본은 `resources/paper-lessons/lessons.yaml`이다. 이 파일은 `build.py`가 만든다. 추가·수정 방법은 같은 폴더의 `README.md`에 있다.", "",
      f"- 항목 {len(E)}개 · " + " · ".join(f"{k} {kc[k]}" for k in KINDS if kc[k]),
      "- 점검표 번호는 `research-pitfalls.md` §8, 조언 번호는 `research-advice.md` §3이다.", "",
      "## 목록", "", "| id | 종류 | 단계 | 논문 | 첫 교훈 | 근거 |", "|---|---|---|---|---|---|"]
for e in E:
    md.append(f"| [{e['id']}](#{e['id']}) | {e['kind']} | {'·'.join(e['stage'])} | {e['cite']} | {e['lessons'][0]} | {e['evidence']} |")
md += ["", "## 점검표 항목별 논문", "", "| # | 점검 | 논문 |", "|---|---|---|"]
for n, t in CHECK.items():
    md.append(f"| {n} | {t} | " + ", ".join(f"[{e['id']}](#{e['id']})" for e in E if n in e["checklist"]) + " |")
md += ["", "## 단계별 논문", "", "| 단계 | 논문 |", "|---|---|"]
for s in STAGES:
    md.append(f"| {s} | " + ", ".join(f"[{e['id']}](#{e['id']})" for e in E if s in e["stage"]) + " |")
md += ["", "## 항목", ""]
for e in E:
    md += [f'<a id="{e["id"]}"></a>', f"### {e['id']} — {e['kind']}", "", f"**{e['cite']}** · {e['ids']}", "",
           f"- 한 일: {e['did']}", f"- 자료: {e['data']}", f"- 결과: {e['result']}", f"- 왜: {e['why']}",
           "- 교훈:", *[f"  {i}. {l}" for i, l in enumerate(e["lessons"], 1)],
           f"- 점검표: {', '.join(f'{c} {CHECK[c]}' for c in e['checklist']) or '-'} · 조언: {', '.join(e['advice']) or '-'}",
           f"- 근거: {e['evidence']} ({e['checked']})", ""]
(D / "paper-lessons.md").write_text("\n".join(md), encoding="utf-8")
with open(D / "paper-lessons.tsv", "w", encoding="utf-8", newline="") as f:
    w = csv.writer(f, delimiter="\t")
    w.writerow(["id", "kind", "stage", "cite", "ids", "lessons", "checklist", "advice", "evidence", "checked"])
    for e in E:
        w.writerow([e["id"], e["kind"], ";".join(e["stage"]), e["cite"], e["ids"], " | ".join(e["lessons"]),
                    ";".join(map(str, e["checklist"])), ";".join(e["advice"]), e["evidence"], e["checked"]])
print(f"{len(E)} entries:", dict(kc))
