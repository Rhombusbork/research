#!/usr/bin/env python3
"""후보 C1 관문 A — CPIC는 자기 기능 배정을 번복한 이력을 기계로 읽히게 남겼는가.

묻는 이유: 종료한 감사가 남긴 재료 중 하나는 CPIC 기능 등급에 **근거 강도 라벨**
(Definitive/Strong/Moderate/Limited/Inadequate)이 붙어 있다는 사실이다. 새 후보는
"그 강도 라벨이 교정되어 있는가" = "Limited로 단정한 배정이 나중에 더 자주 번복되는가"다.
그 질문이 성립하려면 **대립유전자별 기능 배정 변경 이력**이 필요하다. 그것이 있는지 센다.

관문 A: 2개 이상 유전자에서 기능 배정 변경 사건을 30건 이상 복원한다. 미만이면 폐기.

하는 일:
  1) CPIC API(PostgREST)의 루트 스키마를 받아 **이력을 담은 테이블이 따로 있는지** 본다.
  2) change_log 전체를 페이지 단위로 받아 type 분포와 열 구성을 센다.
  3) 기능 변경을 말하는 note를 골라, 유전자·대립유전자·방향(무엇→무엇)을 뽑아 본다.
  4) 현재 allele 표(강도 포함)와 맞춰, 교정 분석의 분모가 얼마가 되는지 센다.

실행:
  .venv/bin/python studies/00_debates/work/scripts/cpic_revision_history.py --out <results폴더>
"""
import argparse, collections, csv, json, pathlib, re, sys, urllib.request

CPIC = "https://api.cpicpgx.org/v1"
UA = {"User-Agent": "research-answer-key-audit/1.0"}
URLS = []


def get(path):
    url = f"{CPIC}/{path}"
    with urllib.request.urlopen(urllib.request.Request(url, headers=UA), timeout=90) as r:
        body = r.read()
    URLS.append(url)
    return url, json.loads(body)


def page(path, step=5000):
    """PostgREST는 limit 없으면 서버 기본값으로 자른다. 끝까지 받는다."""
    out, off = [], 0
    sep = "&" if "?" in path else "?"
    while True:
        _, chunk = get(f"{path}{sep}limit={step}&offset={off}")
        out += chunk
        if len(chunk) < step:
            return out
        off += step


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--out", required=True)
    a = ap.parse_args()
    out = pathlib.Path(a.out); out.mkdir(parents=True, exist_ok=True)

    # --- 1) 스키마: 이력 테이블이 따로 있는가 ---
    _, root = get("")
    paths = sorted(k.lstrip("/") for k in (root.get("paths") or {}) if k != "/")
    print(f"== CPIC API 테이블 {len(paths)}개")
    print("  " + ", ".join(paths))
    hist = [p for p in paths if re.search(r"hist|version|log|archive|audit", p)]
    print(f"  이력성 이름을 가진 테이블: {hist or '없음'}\n")

    # --- 2) change_log 전체 ---
    rows = page("change_log?select=*&order=date.asc")
    cols = sorted(rows[0].keys()) if rows else []
    print(f"== change_log {len(rows)}행, 열: {cols}")
    types = collections.Counter(r.get("type") for r in rows)
    for t, n in types.most_common():
        print(f"  {t:<28}{n:>5}")
    dates = sorted(r["date"] for r in rows if r.get("date"))
    print(f"  기간 {dates[0]} ~ {dates[-1]}\n")

    # --- 3) 기능 배정 변경을 말하는 note 고르기 ---
    # 어휘를 넓게 잡고, 어느 어휘가 실제로 걸리는지 함께 센다(좁게 잡아 놓치는 것을 막는다).
    VOCAB = {
        "assigned": r"\bassign(ed|ment|s)?\b",
        "reassigned": r"\bre-?assign",
        "changed": r"\bchang(e|ed|es)\b",
        "updated": r"\bupdat(e|ed)\b",
        "removed": r"\bremov(e|ed)\b",
        "added": r"\badd(ed)?\b",
        "function": r"function",
        "corrected": r"\bcorrect(ed|ion)\b",
        "no longer": r"no longer",
        "from_to": r"from\s+[\w\s]{0,30}function\s+to\s+",
    }
    FUNC = r"(normal|decreased|increased|no|uncertain|unknown)\s+function"
    STAR = r"\*\d+[A-Za-z]?(?:\.\d+)?"

    vocab_hits = collections.Counter()
    events, cand = [], []
    for r in rows:
        note = (r.get("note") or "").replace("\n", " ")
        for k, pat in VOCAB.items():
            if re.search(pat, note, re.I):
                vocab_hits[k] += 1
        if not re.search(FUNC, note, re.I):
            continue
        cand.append(r)
        gene = (r.get("entityid") or "").strip()
        stars = sorted(set(re.findall(STAR, note)))
        funcs = [m.group(0).lower() for m in re.finditer(FUNC, note, re.I)]
        # 방향이 적힌 것("... from X function to Y function")만 변경 사건으로 센다
        arrow = re.search(rf"from\s+(?:a\s+)?{FUNC}\s+to\s+(?:a\s+)?{FUNC}", note, re.I)
        events.append({
            "date": r.get("date"), "type": r.get("type"), "entity": gene,
            "n_star": len(stars), "stars": ";".join(stars),
            "n_func": len(set(funcs)), "funcs": ";".join(sorted(set(funcs))),
            "directional": bool(arrow), "note": note[:400],
        })

    print("== note 어휘 빈도 (어느 말로 적혀 있나)")
    for k, n in vocab_hits.most_common():
        print(f"  {k:<12}{n:>5}")
    print(f"\n== 'X function'을 언급하는 note: {len(cand)}건")
    by_type = collections.Counter(e["type"] for e in events)
    for t, n in by_type.most_common():
        print(f"  {t:<28}{n:>5}")
    with_star = [e for e in events if e["n_star"] > 0]
    directional = [e for e in events if e["directional"]]
    print(f"  그중 별 대립유전자 이름이 적힌 것: {len(with_star)}건")
    print(f"  그중 방향('from X function to Y function')이 적힌 것: {len(directional)}건")

    # 대립유전자 단위로 펼치면 몇 건이 되나 (사건 하나가 여러 대립유전자를 담는다)
    pairs = set()
    for e in with_star:
        for s in e["stars"].split(";"):
            if s:
                pairs.add((e["entity"], s, e["date"]))
    genes = collections.Counter(g for g, _, _ in pairs)
    print(f"\n== (유전자, 대립유전자, 날짜) 단위로 펼친 변경 사건: {len(pairs)}건, 유전자 {len(genes)}개")
    for g, n in genes.most_common(15):
        print(f"  {g:<12}{n:>4}")

    # --- 4) 현재 강도 분포 (교정 분석의 분모) ---
    cur = page("allele?select=genesymbol,name,clinicalfunctionalstatus,strength")
    st = collections.Counter((c.get("strength") or "(빈값)") for c in cur)
    print(f"\n== 현재 allele 표: {len(cur)}행")
    for s, n in st.most_common():
        print(f"  {s:<28}{n:>6}")
    touched = {(g, s) for g, s, _ in pairs}
    joined = [c for c in cur if (c["genesymbol"], c["name"]) in touched]
    print(f"  변경 이력이 있는 (유전자,대립유전자)와 이름으로 맞은 현재 레코드: {len(joined)}건")
    st2 = collections.Counter((c.get("strength") or "(빈값)") for c in joined)
    for s, n in st2.most_common():
        print(f"    {s:<26}{n:>5}")

    p = out / "cpic_function_change_events.tsv"
    with p.open("w", newline="") as f:
        w = csv.DictWriter(f, delimiter="\t", fieldnames=list(events[0].keys()))
        w.writeheader(); w.writerows(events)
    print(f"\n사건 표: {p}")
    print("조회 URL:")
    for u in URLS:
        print("  ", u[:150])
    return 0


if __name__ == "__main__":
    sys.exit(main())
