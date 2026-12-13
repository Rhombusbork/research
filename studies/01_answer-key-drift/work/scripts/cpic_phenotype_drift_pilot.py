#!/usr/bin/env python3
"""후보 C4 파일럿 — 답지 버전이 바뀌면 **같은 유전형의 표현형 판정**이 몇 개 바뀌는가.

왜: 환자 수준 재해석률은 이미 두 편이 쟀다(PREDICT 2021 PMID 34834403: 15,619명 중
CYP2C19*1/*17 재해석 21%; Pharmacogenomics 2025 PMID 40109143: 143명 중 57%가 1개 이상 변경).
둘 다 **총량**이고, 원인을 나누지 않았다(검사소의 번역 차이와 CPIC 자신의 개정이 섞여 있다).
이 파일럿은 CPIC 답지만 놓고 2022년판 대 2026년판을 비교해 **답지 자체가 만든 변화**를 센다.

주의할 artifact:
  · 2026판은 표현형 문자열에 유전자 접두어를 붙인다("CYP2C19 Normal Metabolizer").
    정규화하지 않으면 전 행이 변경으로 잡힌다.
  · 공백·대소문자 차이도 같은 이유로 정규화한다.

내려받은 xlsx는 외부 파일이다 — 날짜별 빈 폴더에 받고 경로를 인자로 넘기며 -I 로 실행한다.
실행: .venv/bin/python -I studies/00_debates/work/scripts/cpic_phenotype_drift_pilot.py \
        --cache <빈폴더> --out <results폴더> [--from 2022-01-28] [--to 2026-12-11]
"""
import argparse, collections, csv, json, pathlib, re, sys, urllib.error, urllib.request

import openpyxl

CPIC = "https://api.cpicpgx.org/v1"
UA = {"User-Agent": "research-answer-key-audit/1.0"}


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


def fetch(url, dest):
    dest.parent.mkdir(parents=True, exist_ok=True)
    if dest.exists() and dest.stat().st_size:
        return True, "cached"
    try:
        with urllib.request.urlopen(urllib.request.Request(url, headers=UA), timeout=90) as r:
            dest.write_bytes(r.read())
        return True, "ok"
    except urllib.error.HTTPError as e:
        return False, f"HTTP {e.code}"
    except Exception as e:
        return False, f"ERR {str(e)[:40]}"


def as_num(s):
    """활성점수를 숫자로 본다. '2'와 '2.0'은 같은 값이다 — 문자열로 비교하면
    DPYD에서 3,024건이 '변경'으로 잡히는데 전부 서식 차이였다(audit 출력 참조)."""
    t = re.sub(r"[^0-9.\-]", "", str(s or ""))
    try:
        return round(float(t), 3)
    except ValueError:
        return re.sub(r"\s+", " ", str(s or "")).strip().lower()


def norm(s, gene):
    s = re.sub(r"\s+", " ", str(s or "")).strip()
    s = re.sub(rf"^{re.escape(gene)}\s+", "", s, flags=re.I)   # 2026판의 유전자 접두어 제거
    return s.lower()


def read_dip(path, gene):
    wb = openpyxl.load_workbook(path, read_only=True, data_only=True)
    ws = wb[wb.sheetnames[0]]
    rows = list(ws.iter_rows(values_only=True))
    wb.close()
    hdr = None
    for i, r in enumerate(rows[:6]):
        vals = [str(v).lower() if v is not None else "" for v in r]
        if any("diplotype" in v for v in vals):
            hdr, start = vals, i + 1
            break
    if hdr is None:
        return None
    def col(*keys):
        for k in keys:
            for j, h in enumerate(hdr):
                if k in h:
                    return j
        return None
    i_d, i_a, i_p, i_e = (col("diplotype"), col("activity score"),
                          col("coded diplotype/phenotype", "phenotype summ", "phenotype"),
                          col("ehr priority"))
    out = {}
    for r in rows[start:]:
        if i_d is None or i_d >= len(r) or r[i_d] is None:
            continue
        d = re.sub(r"\s+", "", str(r[i_d]))
        if not d or "/" not in d:
            continue
        out[d] = (norm(r[i_p] if i_p is not None and i_p < len(r) else "", gene),
                  as_num(r[i_a] if i_a is not None and i_a < len(r) else ""),
                  norm(r[i_e] if i_e is not None and i_e < len(r) else "", gene))
    return out


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--cache", required=True)
    ap.add_argument("--out", required=True)
    ap.add_argument("--from", dest="d0", default="2022-01-28")
    ap.add_argument("--to", dest="d1", default="2026-12-11")
    ap.add_argument("--audit", nargs="*", default=None,
                    help="이 유전자들의 라벨 집합과 활성점수 차이를 직접 찍어 artifact를 가린다")
    a = ap.parse_args()
    cache = pathlib.Path(a.cache); out = pathlib.Path(a.out); out.mkdir(parents=True, exist_ok=True)

    arts = [r for r in api("file_artifact?select=*") if r["type"] == "DIPLOTYPE_PHENOTYPE"]
    print(f"DIPLOTYPE_PHENOTYPE 파일 {len(arts)}개, 비교 {a.d0} -> {a.d1}\n")

    rows_out, summary = [], []
    for art in sorted(arts, key=lambda r: r["filename"]):
        gene = (art.get("entityids") or ["?"])[0]
        cur = re.search(r"/report/(\d{4}-\d{2}-\d{2})/", art["url"]).group(1)
        tabs = {}
        for d in (a.d0, a.d1):
            url = art["url"].replace(f"/report/{cur}/", f"/report/{d}/")
            dest = cache / d / f"{gene}.xlsx"
            ok, msg = fetch(url, dest)
            if not ok:
                tabs[d] = None
                print(f"  {gene:<10} {d}: {msg}")
                continue
            try:
                tabs[d] = read_dip(dest, gene)
            except Exception as e:
                tabs[d] = None
                print(f"  {gene:<10} {d}: 파싱실패 {str(e)[:40]}")
        o, n = tabs.get(a.d0), tabs.get(a.d1)
        if not o or not n:
            summary.append((gene, None, None, None, None, None))
            continue
        both = set(o) & set(n)
        ph = [d for d in both if o[d][0] != n[d][0]]
        asc = [d for d in both if o[d][1] != n[d][1]]
        ehr = [d for d in both if o[d][2] != n[d][2]]
        added, removed = set(n) - set(o), set(o) - set(n)
        summary.append((gene, len(o), len(n), len(both), len(ph), len(added)))
        print(f"  {gene:<10} 유전형 {len(o):>5} -> {len(n):>5} · 공통 {len(both):>5} · "
              f"표현형 변경 {len(ph):>4} · 활성점수 변경 {len(asc):>4} · EHR등급 변경 {len(ehr):>4} · "
              f"추가 {len(added):>5} · 삭제 {len(removed):>4}")
        for d in sorted(ph):
            rows_out.append([gene, d, o[d][0], n[d][0], o[d][1], n[d][1], o[d][2], n[d][2]])

    # --- 머리 숫자가 서식 artifact가 아닌지 확인한다 ---
    if a.audit:
        for gene in a.audit:
            art = next((r for r in arts if gene in (r.get("entityids") or [])), None)
            if art is None:
                print(f"\n[audit] {gene}: 파일 없음"); continue
            o = read_dip(cache / a.d0 / f"{gene}.xlsx", gene)
            n = read_dip(cache / a.d1 / f"{gene}.xlsx", gene)
            both = sorted(set(o) & set(n))
            print(f"\n[audit] {gene}: 공통 {len(both)}개")
            print(f"  {a.d0} 표현형 라벨 집합: {sorted({o[d][0] for d in both})}")
            print(f"  {a.d1} 표현형 라벨 집합: {sorted({n[d][0] for d in both})}")
            diff_as = [d for d in both if o[d][1] != n[d][1]]
            print(f"  활성점수 다른 유전형 {len(diff_as)}개, 앞 8건:")
            for d in diff_as[:8]:
                print(f"    {d:<22} '{o[d][1]}' -> '{n[d][1]}'")
            print(f"  {a.d0} 활성점수 값 집합(앞 12): {sorted({o[d][1] for d in both})[:12]}")
            print(f"  {a.d1} 활성점수 값 집합(앞 12): {sorted({n[d][1] for d in both})[:12]}")
        return 0

    print("\n== 표현형 판정이 바뀐 유전형 (앞 25건)")
    for r in rows_out[:25]:
        print(f"  {r[0]:<9} {r[1]:<22} '{r[2]}' -> '{r[3]}'")

    # --- 표현형 변경을 원인별로 가른다 (검토 지적 6번: C4의 논지가 바로 이 분해다) ---
    # indeterminate = CPIC가 판정을 내리지 않은 상태. 거기서 나오면 **새 판정**(커버리지),
    # 확정끼리 바뀌면 **번복**, 확정에서 indeterminate로 가면 **단정 철회**다.
    INDET = {"indeterminate", "n/a", "", "no result", "unknown"}

    def bucket(a_, b_):
        ai, bi = a_ in INDET, b_ in INDET
        if ai and not bi:
            return "새 판정(indet→확정)"
        if not ai and bi:
            return "단정 철회(확정→indet)"
        if not ai and not bi:
            return "번복(확정→확정)"
        return "indet→indet"

    buckets = collections.Counter()
    per_gene_b = collections.defaultdict(collections.Counter)
    for r in rows_out:
        b = bucket(r[2], r[3])
        buckets[b] += 1
        per_gene_b[r[0]][b] += 1
    print("\n== 표현형 변경의 원인 분해")
    n_all = sum(buckets.values())
    for b, c in buckets.most_common():
        print(f"  {b:<22}{c:>6}건 ({100*c/n_all:5.1f}%)")
    print("  유전자별:")
    for g in sorted(per_gene_b):
        print(f"    {g:<10} {dict(per_gene_b[g])}")

    tot_both = sum(s[3] or 0 for s in summary)
    tot_ph = sum(s[4] or 0 for s in summary)
    tot_add = sum(s[5] or 0 for s in summary)
    ok_genes = [s_[0] for s_ in summary if s_[1] is not None]
    bad_genes = [s_[0] for s_ in summary if s_[1] is None]
    print(f"\n분모에 들어간 유전자 {len(ok_genes)}/{len(summary)}개. "
          f"빠진 유전자: {bad_genes} — 사유는 위 줄별 메시지. 파일 없음과 '이배체형 행이 없음'(MT-RNR1처럼 단일 하플로타입)을 구분해 읽어야 한다")
    print(f"== 합계: 공통 유전형 {tot_both}개 중 표현형 변경 {tot_ph}개"
          + (f" ({100*tot_ph/tot_both:.2f}%)" if tot_both else "")
          + f" · 새로 추가된 유전형 {tot_add}개")

    p = out / "cpic_phenotype_drift_pilot.tsv"
    with p.open("w", newline="") as f:
        w = csv.writer(f, delimiter="\t")
        w.writerow(["gene", "diplotype", "phenotype_from", "phenotype_to",
                    "activityscore_from", "activityscore_to", "ehr_from", "ehr_to"])
        w.writerows(rows_out)
    print(f"\n변경 목록: {p}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
