#!/usr/bin/env python3
"""후보 C1 관문 A (본 측정) — CPIC 기능 배정 표의 버전 간 diff로 **번복 이력**을 복원한다.

경로: `https://files.cpicpgx.org/data/report/<릴리스날짜>/allele_function_reference/<GENE>_allele_functionality_reference.xlsx`
릴리스 날짜 74개(2022-01-28 ~ 2026-12-11)는 CPIC API `file_artifact_history.changedate`에서 왔고,
스냅샷이 실제로 남아 있는 것은 `cpic_snapshot_probe_out.txt`에서 확인했다.

묻는 것: "CPIC가 Limited 근거로 단정한 기능 배정은 나중에 더 자주 번복되는가"
(= 자기 불확실성 라벨이 교정되어 있는가). 그 분석의 분모가 되는 **변경 사건 수**를 센다.

관문 A: 2개 이상 유전자에서 기능 배정 변경(추가·삭제 제외) 30건 이상. 미만이면 후보 폐기.

내려받은 xlsx는 **외부 파일**이다 — 날짜별 빈 폴더에 받고, 경로를 인자로 넘기며, -I 로 실행한다.

실행:
  .venv/bin/python -I studies/00_debates/work/scripts/cpic_version_diff.py \
      --cache <스크래치패드/빈폴더> --out <results폴더> [--genes CYP2C19 NUDT15 ...] [--inspect]
"""
import argparse, collections, csv, json, pathlib, re, sys, urllib.error, urllib.request

import openpyxl

CPIC = "https://api.cpicpgx.org/v1"
BASE = "https://files.cpicpgx.org/data/report/{date}/allele_function_reference/{gene}_allele_functionality_reference.xlsx"
UA = {"User-Agent": "research-answer-key-audit/1.0"}

ALL_GENES = ["ABCG2", "CACNA1S", "CFTR", "CYP2B6", "CYP2C19", "CYP2C9", "CYP2D6", "CYP3A5",
             "DPYD", "G6PD", "MT-RNR1", "NAT2", "NUDT15", "RYR1", "SLCO1B1", "TPMT", "UGT1A1"]


def api(path, step=5000):
    out, off = [], 0
    sep = "&" if "?" in path else "?"
    while True:
        url = f"{CPIC}/{path}{sep}limit={step}&offset={off}"
        with urllib.request.urlopen(urllib.request.Request(url, headers=UA), timeout=90) as r:
            chunk = json.loads(r.read())
        out += chunk
        if len(chunk) < step:
            return out
        off += step


def term_definitions():
    """CPIC `term` 표에서 기능 상태의 정의를 받는다.
    'unknown function'과 'uncertain function'을 같은 말로 묶으면 안 되는 근거를
    코드가 직접 확인하게 하려고 조회한다(검토 지적 3번)."""
    try:
        rows = api("term?select=*")
    except Exception as e:
        print(f"  term 표 조회 실패: {e}")
        return {}
    # 주의: 같은 용어가 카테고리마다 따로 정의돼 있다(대립유전자 상태 vs 수송체 표현형).
    # 여기서는 받은 순서대로 담으므로 카테고리가 섞일 수 있다.
    # **대립유전자 기능 상태**만 골라 쓰는 쪽은 cpic_drift_timeline.py 가 한다.
    out = {}
    for r in rows:
        t = str(r.get("term", "")).strip().lower()
        if "function" in t:
            out[t] = f"[{r.get('category','')}] " + str(r.get("functionaldef", ""))[:150]
    return out


def release_dates():
    arts = {r["id"] for r in api("file_artifact?select=*") if r["type"] == "ALLELE_FUNCTION_REFERENCE"}
    hist = [h for h in api("file_artifact_history?select=*") if h["fileid"] in arts]
    return sorted({h["changedate"][:10] for h in hist})


def fetch(gene, date, cache):
    d = cache / date
    d.mkdir(parents=True, exist_ok=True)
    p = d / f"{gene}.xlsx"
    if p.exists() and p.stat().st_size > 0:
        return p, "cached"
    url = BASE.format(date=date, gene=gene)
    try:
        with urllib.request.urlopen(urllib.request.Request(url, headers=UA), timeout=90) as r:
            p.write_bytes(r.read())
        return p, "ok"
    except urllib.error.HTTPError as e:
        return None, f"HTTP {e.code}"
    except Exception as e:
        return None, f"ERR {str(e)[:40]}"


def find_header(ws):
    """표의 머리글 행을 찾는다. 연도마다 위쪽 안내문 줄 수가 달라 고정할 수 없다."""
    for r in range(1, min(ws.max_row, 25) + 1):
        vals = [str(c.value).strip().lower() if c.value is not None else "" for c in ws[r]]
        if any(v == "allele" or v.startswith("allele/") or v.startswith("allele ") for v in vals):
            if any("function" in v or "activity" in v for v in vals):
                return r, vals
    return None, None


def pick(headers, *keys):
    """keys를 **우선순위 순서로** 본다. 머리글을 먼저 훑으면 2022판의 빈 열
    ('allele functional status')이 'allele clinical functional status'보다 앞에 있어 잡힌다."""
    for k in keys:
        for i, h in enumerate(headers):
            if k in h:
                return i
    return None


def read_table(path):
    """{allele: (function, strength)} 와 머리글을 돌려준다."""
    wb = openpyxl.load_workbook(path, read_only=True, data_only=True)
    ws = wb[wb.sheetnames[0]]
    hr, hdr = find_header(ws)
    if hr is None:
        wb.close()
        return None, None, wb.sheetnames
    i_allele = pick(hdr, "allele")
    i_func = pick(hdr, "clinical functional status", "allele functional status", "allele function")
    i_str = pick(hdr, "strength of evidence", "strength")
    rows = {}
    for r in ws.iter_rows(min_row=hr + 1, values_only=True):
        if i_allele is None or i_allele >= len(r):
            continue
        name = r[i_allele]
        if name is None or not str(name).strip():
            continue
        name = str(name).strip()
        if name.lower().startswith(("note", "pmid", "legend", "*see", "see ")):
            continue
        fn = str(r[i_func]).strip() if i_func is not None and i_func < len(r) and r[i_func] is not None else ""
        st = str(r[i_str]).strip() if i_str is not None and i_str < len(r) and r[i_str] is not None else ""
        rows[name] = (fn.lower(), st.lower())
    wb.close()
    return rows, (hr, hdr), None


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--cache", required=True)
    ap.add_argument("--out", required=True)
    ap.add_argument("--genes", nargs="*", default=None)
    ap.add_argument("--inspect", action="store_true")
    a = ap.parse_args()
    cache = pathlib.Path(a.cache); out = pathlib.Path(a.out); out.mkdir(parents=True, exist_ok=True)
    genes = a.genes or ALL_GENES

    terms = term_definitions()
    if terms:
        print("== CPIC term 표의 기능 상태 정의 (분류 기준의 근거)")
        for t in sorted(terms):
            print(f"  {t:<22} {terms[t]}")
        print()
    dates = release_dates()
    print(f"릴리스 날짜 {len(dates)}개: {dates[0]} ~ {dates[-1]}")
    print(f"유전자 {len(genes)}개: {', '.join(genes)}\n")

    if a.inspect:
        for g in genes[:3]:
            for d in (dates[0], dates[-1]):
                p, s = fetch(g, d, cache)
                if not p:
                    print(f"  {g} {d}: {s}"); continue
                rows, hdr, sheets = read_table(p)
                if rows is None:
                    print(f"  {g} {d}: 머리글 못 찾음, 시트={sheets}"); continue
                hr, h = hdr
                print(f"  {g} {d}: 머리글 {hr}행 = {[x for x in h if x][:8]}")
                print(f"     대립유전자 {len(rows)}개, 예: {list(rows.items())[:3]}")
        return 0

    events, miss, parsed = [], [], collections.Counter()
    for g in genes:
        prev, prev_date = None, None
        for d in dates:
            p, s = fetch(g, d, cache)
            if not p:
                miss.append((g, d, s)); continue
            try:
                rows, hdr, sheets = read_table(p)
            except Exception as e:
                miss.append((g, d, f"파싱실패 {str(e)[:40]}")); continue
            if rows is None:
                miss.append((g, d, f"머리글없음 {sheets}")); continue
            parsed[g] += 1
            if prev is not None:
                for al in sorted(set(prev) | set(rows)):
                    o, n = prev.get(al), rows.get(al)
                    if o is None:
                        kind, of, nf, ost, nst = "추가", "", n[0], "", n[1]
                    elif n is None:
                        kind, of, nf, ost, nst = "삭제", o[0], "", o[1], ""
                    else:
                        of, nf, ost, nst = o[0], n[0], o[1], n[1]
                        if of == nf and ost == nst:
                            continue
                        kind = "기능변경" if of != nf else "강도변경"
                    events.append({"gene": g, "allele": al, "kind": kind,
                                   "from_date": prev_date, "to_date": d,
                                   "from_function": of, "to_function": nf,
                                   "from_strength": ost, "to_strength": nst})
            prev, prev_date = rows, d
        print(f"  {g}: 버전 {parsed[g]}개 파싱, 누적 사건 {len(events)}건")

    print(f"\n== 받지 못하거나 못 읽은 (유전자,날짜) {len(miss)}건")
    rs = collections.Counter(m[2].split()[0] for m in miss)
    print("  ", dict(rs))

    # --- 사건을 다섯으로 가른다 (검토 지적 3·4·19번 반영) ---
    # ① 'unknown function'과 'uncertain function'은 **같은 말이 아니다**.
    #    CPIC term 표: unknown = "문헌이 없거나 신규", uncertain = "문헌이 상충하거나 약함".
    #    따라서 둘 사이의 이동은 용어 통일이 아니라 **불확실 상태 간 재분류**다. 따로 센다.
    # ② G6PD는 일반 기능 라벨에서 1985 WHO 로마숫자 등급으로 표를 갈아탔다.
    #    단, 이주로 빼는 것은 **확정 라벨**(normal/decreased/no/increased)에서 등급으로 간 경우만이다.
    #    새 어휘에도 'uncertain function'이 남아 있으므로 uncertain -> 등급은 실질 판정이다.
    # ③ '??' 표기 정정은 재배정이 아니다.
    DETERMINATE = {"normal function", "decreased function", "no function", "increased function"}
    INDET = {"uncertain function", "unknown function"}
    WHO = re.compile(r"^(i{1,3}v?|iv|v)\b|deficient|^iv/normal")

    def classify(e):
        o, n = e["from_function"], e["to_function"]
        if o.replace("?", "").strip() == n.replace("?", "").strip():
            return "표기정정"
        o_who, n_who = bool(WHO.match(o)), bool(WHO.match(n))
        if (o in DETERMINATE and n_who) or (o_who and n in DETERMINATE):
            return "분류체계이주"
        if o_who and n_who:
            return "분류체계내변경"
        if o in INDET and n in INDET:
            return "불확실상태간변경"
        return "기능변경"

    for e in events:
        if e["kind"] == "기능변경":
            e["kind"] = classify(e)
        elif e["kind"] == "강도변경":
            # 빈 칸에 값이 처음 들어온 것은 '변경'이 아니다(검토 지적 4번).
            e["kind"] = "강도최초기입" if not e["from_strength"] else "강도변경"

    kinds = collections.Counter(e["kind"] for e in events)
    print(f"\n== 사건 {len(events)}건: {dict(kinds)}")
    for k in ("불확실상태간변경", "표기정정", "분류체계이주", "분류체계내변경",
              "강도최초기입", "강도변경"):
        sub = [e for e in events if e["kind"] == k]
        if sub:
            g = collections.Counter(e["gene"] for e in sub)
            print(f"  {k}: {len(sub)}건 {dict(g)}")
    fc = [e for e in events if e["kind"] == "기능변경"]
    gcount = collections.Counter(e["gene"] for e in fc)
    ind = [e for e in events if e["kind"] == "불확실상태간변경"]
    print(f"\n== 실질 재배정 {len(fc)}건(확정 라벨이 걸린 변경), 유전자 {len(gcount)}개")
    print(f"   + 불확실 상태 간 재분류 {len(ind)}건 (unknown <-> uncertain; CPIC 정의상 다른 상태)")
    print(f"   = 넓은 정의의 재배정 {len(fc) + len(ind)}건")
    for g, n in gcount.most_common():
        print(f"  {g:<10}{n:>5}")
    print("\n  방향 분포 (from -> to):")
    for (o, n), c in collections.Counter((e["from_function"], e["to_function"]) for e in fc).most_common():
        print(f"    {c:>4}  '{o}' -> '{n}'")

    # --- 교정 분석이 성립하려면 변경 직전의 근거 강도가 있어야 한다 ---
    def nz(x):
        return x if x else "(빈값)"
    print("\n  재배정 직전 근거 강도:")
    for s_, c in collections.Counter(nz(e["from_strength"]) for e in fc).most_common():
        print(f"    {c:>4}  {s_}")
    print("  재배정과 함께 강도도 바뀐 경우:")
    both = [e for e in fc if e["from_strength"] != e["to_strength"]]
    print(f"    {len(both)}/{len(fc)}건 (강도가 사후에 덮어써지면 '배정 당시 강도'를 쓸 수 없다)")

    # 최신판에서 강도 라벨이 채워진 비율 = 교정 분석의 모집단
    print("\n== 최신판 강도 라벨 충족률 (교정 분석의 모집단)")
    tot_a = tot_s = 0
    for g in genes:
        p_ = cache / dates[-1] / f"{g}.xlsx"
        if not p_.exists():
            continue
        try:
            rows, _, _ = read_table(p_)
        except Exception:
            continue
        if not rows:
            continue
        n_s = sum(1 for v in rows.values() if v[1])
        tot_a += len(rows); tot_s += n_s
        print(f"  {g:<10} 대립유전자 {len(rows):>4}개 중 강도 있음 {n_s:>4}개 ({100*n_s/len(rows):>5.1f}%)")
    print(f"  합계: {tot_s}/{tot_a} ({100*tot_s/tot_a:.1f}%)" if tot_a else "")

    p = out / "cpic_version_events.tsv"
    with p.open("w", newline="") as f:
        w = csv.DictWriter(f, delimiter="\t", fieldnames=list(events[0].keys()))
        w.writeheader(); w.writerows(events)
    print(f"\n사건 표: {p}")
    (out / "cpic_version_missing.json").write_text(json.dumps(miss, ensure_ascii=False, indent=1))
    print(f"관문 A 기준(2유전자 이상에서 기능변경 30건 이상): "
          f"{'통과' if len(fc) >= 30 and len(gcount) >= 2 else '미달'}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
