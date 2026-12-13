#!/usr/bin/env python3
"""다음 단계 3 — 표현형 층을 **전 릴리스**로 확장해 시간 분포를 낸다.

종전 측정은 두 시점(2022-01-28, 최신판)만 봤다. 그래서 "표현형 변경 8.14%"가 어느 릴리스에서
일어났는지 답하지 못했다. 여기서는 유전자마다 **자신의 릴리스 날짜 전부**를 받아 인접 버전을 비교한다.
(날짜 합집합을 쓰면 그 유전자에 없던 날짜가 전부 404로 잡힌다 — 이전 세션의 수신 실패 1,541건이 그것이다.)

창도 함께 넓어진다: 표현형 층의 최초판은 2021-12-07로, 종전 시작점 2022-01-28보다 이르다
(2022-01-28은 기능 배정 층의 한계였다).

MT-RNR1은 단일 하플로타입 표라 이배체형 규칙으로 못 센다. `--haplotype MT-RNR1`로 따로 센다
(슬래시 없는 행을 키로 쓴다). 그 결과는 이배체형 집계와 **합치지 않고** 따로 보고한다.

실행:
  .venv/bin/python -I -W ignore -u scripts/phenotype_all_releases.py \
      --cache <빈폴더> --out <결과폴더> [--haplotype MT-RNR1]
"""
import argparse, collections, csv, json, pathlib, re, sys, urllib.error, urllib.request

import openpyxl

CPIC = "https://api.cpicpgx.org/v1"
UA = {"User-Agent": "research-answer-key-drift/1.0"}
INDET = {"indeterminate", "n/a", "", "no result", "unknown", "none"}


def api(path, step=5000):
    out, off = [], 0
    sep = "&" if "?" in path else "?"
    while True:
        url = f"{CPIC}/{path}{sep}limit={step}&offset={off}"
        with urllib.request.urlopen(urllib.request.Request(url, headers=UA), timeout=120) as r:
            chunk = json.loads(r.read())
        out += chunk
        if len(chunk) < step:
            return out
        off += step


def fetch(url, dest):
    dest.parent.mkdir(parents=True, exist_ok=True)
    if dest.exists() and dest.stat().st_size > 1000:
        return True, "cached"
    try:
        with urllib.request.urlopen(urllib.request.Request(url, headers=UA), timeout=120) as r:
            dest.write_bytes(r.read())
        return True, "ok"
    except urllib.error.HTTPError as e:
        return False, f"HTTP {e.code}"
    except Exception as e:
        return False, f"ERR {str(e)[:40]}"


def as_num(s):
    t = re.sub(r"[^0-9.\-]", "", str(s or ""))
    try:
        return round(float(t), 3)
    except ValueError:
        return re.sub(r"\s+", " ", str(s or "")).strip().lower()


def norm(s, gene):
    s = re.sub(r"\s+", " ", str(s or "")).strip()
    s = re.sub(rf"^{re.escape(gene)}\s+", "", s, flags=re.I)
    return s.lower()


def read_dip(path, gene, haplotype=False):
    """{키: (표현형, 활성점수, EHR등급)}. haplotype=True면 슬래시 **없는** 행을 키로 쓴다."""
    wb = openpyxl.load_workbook(path, read_only=True, data_only=True)
    ws = wb[wb.sheetnames[0]]
    rows = list(ws.iter_rows(values_only=True))
    wb.close()
    hdr = start = None
    for i, r in enumerate(rows[:6]):
        vals = [str(v).lower() if v is not None else "" for v in r]
        if any("diplotype" in v or "haplotype" in v for v in vals):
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
    i_d = col("diplotype", "haplotype")
    i_a = col("activity score")
    i_p = col("coded diplotype/phenotype", "phenotype summ", "phenotype")
    i_e = col("ehr priority")
    out = {}
    for r in rows[start:]:
        if i_d is None or i_d >= len(r) or r[i_d] is None:
            continue
        d = re.sub(r"\s+", "", str(r[i_d]))
        if not d:
            continue
        if haplotype:
            if "/" in d:
                continue
            # 2023-12-21에 MT-RNR1 하플로타입 이름에 HGVS 접두어가 붙었다('663A>G' -> 'm.663A>G').
            # 정규화하지 않으면 24개 전부가 '삭제+추가'로 잡힌다 — 내용은 그대로다.
            d = re.sub(r"^m\.", "", d)
        elif "/" not in d:
            continue
        out[d] = (norm(r[i_p] if i_p is not None and i_p < len(r) else "", gene),
                  as_num(r[i_a] if i_a is not None and i_a < len(r) else ""),
                  norm(r[i_e] if i_e is not None and i_e < len(r) else "", gene))
    return out


def bucket(a_, b_):
    ai, bi = a_ in INDET, b_ in INDET
    if ai and not bi:
        return "새 판정"
    if not ai and bi:
        return "단정 철회"
    if not ai and not bi:
        return "번복"
    return "indet→indet"


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--cache", required=True)
    ap.add_argument("--out", required=True)
    ap.add_argument("--haplotype", nargs="*", default=["MT-RNR1"],
                    help="이배체형이 아니라 단일 하플로타입 표인 유전자")
    ap.add_argument("--genes", nargs="*", default=None)
    a = ap.parse_args()
    cache = pathlib.Path(a.cache); out = pathlib.Path(a.out); out.mkdir(parents=True, exist_ok=True)
    haplo = {g.upper() for g in (a.haplotype or [])}

    arts = [r for r in api("file_artifact?select=*") if r["type"] == "DIPLOTYPE_PHENOTYPE"]
    hist = collections.defaultdict(set)
    for h in api("file_artifact_history?select=*"):
        hist[h["fileid"]].add(h["changedate"][:10])

    rows, per_release, miss = [], collections.defaultdict(collections.Counter), []
    recon = []
    gene_span = {}
    for art in sorted(arts, key=lambda r: (r.get("entityids") or ["?"])[0]):
        gene = (art.get("entityids") or ["?"])[0]
        if a.genes and gene not in a.genes:
            continue
        is_h = gene.upper() in haplo
        cur = re.search(r"/report/(\d{4}-\d{2}-\d{2})/", art["url"]).group(1)
        dates = sorted(hist.get(art["id"], []))
        print(f"===== {gene}  릴리스 {len(dates)}개  {dates[0]} ~ {dates[-1]}"
              + ("  [하플로타입 규칙]" if is_h else ""))
        prev, prev_d, got = None, None, 0
        first, first_d = None, None
        seen_cnt = collections.Counter()   # 키가 몇 개 버전에 있었는지 (누락 추적용)
        changed_adj = set()                # 인접 비교에서 변경으로 잡힌 키
        for d in dates:
            dest = cache / d / f"{gene}.xlsx"
            ok, msg = fetch(art["url"].replace(f"/report/{cur}/", f"/report/{d}/"), dest)
            if not ok:
                miss.append([gene, d, msg]); continue
            try:
                tab = read_dip(dest, gene, haplotype=is_h)
            except Exception as e:
                miss.append([gene, d, f"파싱실패 {str(e)[:30]}"]); continue
            if tab is None:
                miss.append([gene, d, "헤더 없음"]); continue
            got += 1
            if first is None:
                first, first_d = tab, d
            for k in tab:
                seen_cnt[k] += 1
            if prev is not None:
                both = set(prev) & set(tab)
                ph = [k for k in both if prev[k][0] != tab[k][0]]
                asc = [k for k in both if prev[k][1] != tab[k][1]]
                added, removed = set(tab) - set(prev), set(prev) - set(tab)
                if ph or asc or added or removed:
                    bk = collections.Counter(bucket(prev[k][0], tab[k][0]) for k in ph)
                    rows.append({"gene": gene, "kind": "haplotype" if is_h else "diplotype",
                                 "from_date": prev_d, "to_date": d, "n_both": len(both),
                                 "pheno_changed": len(ph), "as_changed": len(asc),
                                 "added": len(added), "removed": len(removed),
                                 "new_call": bk["새 판정"], "reversal": bk["번복"],
                                 "withdrawn": bk["단정 철회"]})
                    print(f"  {prev_d} -> {d}: 공통 {len(both):>6} · 표현형 {len(ph):>5} "
                          f"(번복 {bk['번복']} · 새판정 {bk['새 판정']} · 철회 {bk['단정 철회']}) · "
                          f"활성점수 {len(asc):>5} · 추가 {len(added):>5} 삭제 {len(removed):>4}")
                    if not is_h:
                        per_release[d]["pheno"] += len(ph)
                        per_release[d]["reversal"] += bk["번복"]
                        per_release[d]["genes"] += 1 if ph else 0
                    changed_adj.update(ph)
            prev, prev_d = tab, d
        gene_span[gene] = (len(dates), got, dates[0], dates[-1])
        # --- 양끝 비교와의 대조: 인접 비교는 **중간 버전에 없는 키의 변경을 놓친다** ---
        if first is not None and prev is not None and first_d != prev_d:
            both_ends = set(first) & set(prev)
            ends_ch = {k for k in both_ends if first[k][0] != prev[k][0]}
            missed = ends_ch - changed_adj
            gap_absent = sum(1 for k in missed if seen_cnt[k] < got)
            recon.append({"gene": gene, "first": first_d, "last": prev_d, "versions": got,
                          "kind": "haplotype" if is_h else "diplotype",
                          "first_keys": len(first), "last_keys": len(prev),
                          "ends_both": len(both_ends), "ends_changed": len(ends_ch),
                          "adjacent_changed_keys": len(changed_adj & both_ends),
                          "missed_by_adjacent": len(missed),
                          "missed_absent_in_some_version": gap_absent})
            print(f"  양끝({first_d} vs {prev_d}): 공통 {len(both_ends)} · 변경 {len(ends_ch)} | "
                  f"인접에서 잡은 키 {len(changed_adj & both_ends)} · 놓친 키 {len(missed)} "
                  f"(그중 중간 버전에 없던 것 {gap_absent})")
        print(f"  버전 {got}/{len(dates)}개 파싱\n")

    p = out / "phenotype_release_changes.tsv"
    with p.open("w", newline="") as f:
        w = csv.DictWriter(f, delimiter="\t", fieldnames=list(rows[0].keys()))
        w.writeheader(); w.writerows(rows)
    (out / "phenotype_release_missing.json").write_text(
        json.dumps(miss, ensure_ascii=False, indent=1))

    dip_rows = [r for r in rows if r["kind"] == "diplotype"]
    print("== 시간 분포 (이배체형 유전자만, 표현형 변경이 있던 릴리스)")
    print(f"{'릴리스':<12}{'표현형변경':>10}{'그중 번복':>10}{'유전자수':>9}")
    for d in sorted(per_release):
        c = per_release[d]
        if c["pheno"]:
            print(f"{d:<12}{c['pheno']:>10}{c['reversal']:>10}{c['genes']:>9}")
    tot_ph = sum(r["pheno_changed"] for r in dip_rows)
    tot_rev = sum(r["reversal"] for r in dip_rows)
    n_rel = len({r["to_date"] for r in dip_rows if r["pheno_changed"]})
    n_all_rel = len({d for g, (nd, got, d0, d1) in gene_span.items() for d in [d1]}) and \
        len({r["to_date"] for r in rows})
    print(f"\n표현형 변경 합계 {tot_ph}건 (번복 {tot_rev}건), "
          f"변경이 일어난 릴리스 {n_rel}개 / 변화가 하나라도 있던 릴리스 {n_all_rel}개")
    top = sorted(((d, per_release[d]["pheno"]) for d in per_release), key=lambda x: -x[1])[:5]
    if tot_ph:
        print("상위 5개 릴리스가 차지하는 몫: "
              + ", ".join(f"{d} {c} ({100*c/tot_ph:.1f}%)" for d, c in top))
        print(f"  상위 5개 합 {sum(c for _, c in top)}건 = {100*sum(c for _, c in top)/tot_ph:.1f}%")
    hap_rows = [r for r in rows if r["kind"] == "haplotype"]
    if hap_rows:
        print(f"\n== 하플로타입 유전자 (따로 보고, 위 합계에 넣지 않는다)")
        for r in hap_rows:
            print(f"  {r['gene']:<9} {r['from_date']} -> {r['to_date']}: 공통 {r['n_both']} · "
                  f"표현형 {r['pheno_changed']} · 추가 {r['added']} 삭제 {r['removed']}")
        print(f"  하플로타입 표현형 변경 합계 {sum(r['pheno_changed'] for r in hap_rows)}건")
    if recon:
        pr = out / "phenotype_endpoint_reconcile.tsv"
        with pr.open("w", newline="") as f:
            w = csv.DictWriter(f, delimiter="\t", fieldnames=list(recon[0].keys()))
            w.writeheader(); w.writerows(recon)
        dp = [r for r in recon if r["kind"] == "diplotype"]
        den = sum(r["ends_both"] for r in dp)
        num = sum(r["ends_changed"] for r in dp)
        print(f"\n== 양끝 분모 (이배체형 유전자 {len(dp)}개): 공통 유전형 {den}개 중 "
              f"표현형 변경 {num}개" + (f" ({100*num/den:.2f}%)" if den else ""))
        print("   유전자별 유전형 수 (첫판 -> 끝판):")
        for r in sorted(recon, key=lambda x: -(x["last_keys"] - x["first_keys"])):
            print(f"     {r['gene']:<10} {r['first_keys']:>6} -> {r['last_keys']:>6}"
                  f"  (x{r['last_keys']/max(r['first_keys'],1):.1f})")
        te = sum(r["ends_changed"] for r in recon)
        ta = sum(r["adjacent_changed_keys"] for r in recon)
        tm = sum(r["missed_by_adjacent"] for r in recon)
        tg = sum(r["missed_absent_in_some_version"] for r in recon)
        print(f"\n== 양끝 대조 합계: 양끝 변경 {te}건 · 인접 비교가 잡은 것 {ta}건 · "
              f"놓친 것 {tm}건 (그중 중간 버전에 키가 없던 것 {tg}건, "
              f"{100*tg/tm:.1f}%)" if tm else
              f"\n== 양끝 대조 합계: 양끝 변경 {te}건 · 인접 비교가 전부 잡음")
        print(f"   표: {pr}")
    print(f"\n수신/파싱 실패 {len(miss)}건. 표: {p}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
