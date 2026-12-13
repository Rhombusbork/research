#!/usr/bin/env python3
"""다중 유전자 약물을 분모에 넣는다 — 드리프트 합성의 마지막 빈칸.

`cpic_recommendation_drift.py`의 B부는 **단일 유전자 약물 43개**만 합성했다. 다중 유전자
약물(amitriptyline의 CYP2C19 x CYP2D6 등)은 유전형이 유전자별 이배체형의 조합이라
그대로 열거하면 폭발한다(CYP2D6 약 1,700 x CYP2C19 약 400 = 68만/약물).

**전이류(transition class) 곱.** 유전자마다 이배체형을 네 값으로 뭉친다:
    (표현형_2022, 표현형_최신, 활성점수_2022, 활성점수_최신)
같은 류에 든 이배체형은 두 답지에서 **같은 권고 키**를 받으므로 결과가 동일하다. 따라서
  · 유전형 수   = Π (각 유전자 류의 이배체형 수)
  · 환자 비율   = Π (각 유전자 류의 빈도 합)        ← HWE, 집단별, 유전자 간 독립 가정
이 되고, 전수 열거와 **같은 값**을 준다(근사가 아니다). 유전자 간 독립은 이 연구의
기존 한계 3과 같은 가정이다.

규칙(결과를 보기 전에 고정, 2026-12-13):
  · 분모는 두 답지에 **모두 있는** 이배체형·권고 키만. 한쪽에만 있으면 '추가/삭제'로 따로 센다.
  · 권고 키는 (표현형들) 먼저 찾고, 없으면 (표현형들 + 활성점수들)로 찾는다. 둘 다 없으면 평가 불가.
  · 엄격 수치는 'Classification of Recommendation'이 바뀐 것만 센다. 문구 변경은 넓은 기준.
  · 원인 분해는 단일 유전자판과 같은 규칙: 옛 키를 **최신 표**에 넣어 결과가 달라지면 '권고표'.

실행:
  .venv/bin/python -I -W ignore scripts/cpic_multigene_drift.py \
      --rec-cache data/rec_xlsx_cache --dip-cache data/dip_xlsx_cache \
      --out results/<날짜>_multigene [--from 2022-01-28]
"""
import argparse, collections, csv, itertools, json, pathlib, re, sys, urllib.error, urllib.request

import openpyxl

CPIC = "https://api.cpicpgx.org/v1"
UA = {"User-Agent": "research-answer-key-drift/1.0"}
SKIP = {"change log", "notes", "generated", "column definitions"}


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
    if dest.exists() and dest.stat().st_size:
        return True, "cached"
    try:
        with urllib.request.urlopen(urllib.request.Request(url, headers=UA), timeout=120) as r:
            dest.write_bytes(r.read())
        return True, "ok"
    except urllib.error.HTTPError as e:
        return False, f"HTTP {e.code}"
    except Exception as e:
        return False, f"ERR {str(e)[:40]}"


def squash(s):
    return re.sub(r"\s+", " ", str(s or "")).strip().lower()


def strip_gene(s, genes):
    t = squash(s)
    for g in genes:
        t = re.sub(rf"^{re.escape(g.lower())}\s+", "", t)
    return t


def as_num(s):
    t = re.sub(r"[^0-9.\-]", "", str(s or ""))
    try:
        return f"{round(float(t), 3)}"
    except ValueError:
        return squash(s)



def stratum(sn, r, i_al, sq):
    """시트명 + **표현형이 아닌 키 열**(HLA 대립유전자 상태)의 값.

    그 열을 키에서 빼면 같은 (표현형, 활성점수) 키를 여러 행이 가리켜 마지막 행만 남는다.
    phenytoin·fosphenytoin의 'HLA-B Allele Status'가 그 경우로, 2021-06-14에 CPIC가
    'No HLA*B15:02 result' 층을 더하자 마지막 행이 바뀌어 **가짜 변경 2,184건**이 나왔다
    (다섯 번째 키 정규화 결함, 2026-12-13). 층마다 따로 비교한다.
    """
    vals = [sq(r[i] if i < len(r) else "") for i in i_al]
    return sq(sn) + ("" if not any(vals) else " | " + "; ".join(vals))

def read_rec(path):
    """{sheet: {"genes": [...], "as_genes": [...], "tab": {key: (rec, cls)}}}"""
    wb = openpyxl.load_workbook(path, read_only=True, data_only=True)
    out = {}
    for sn in wb.sheetnames:
        if squash(sn) in SKIP:
            continue
        rows = list(wb[sn].iter_rows(values_only=True))
        if not rows:
            continue
        hdr = [squash(v) for v in rows[0]]
        i_ph = [i for i, h in enumerate(hdr) if h.endswith("phenotype")]
        i_al = [i for i, h in enumerate(hdr) if h.endswith("allele status")]
        i_as = [i for i, h in enumerate(hdr) if "activity score" in h]
        i_rec = next((i for i, h in enumerate(hdr) if "therapeutic recommendation" in h), None)
        i_cls = next((i for i, h in enumerate(hdr) if "classification of recommendation" in h), None)
        if not i_ph or i_rec is None:
            continue
        genes = [hdr[i].replace(" phenotype", "").upper() for i in i_ph]
        as_genes = [re.sub(r"\s*activity score.*", "", hdr[i]).upper() for i in i_as]
        tabs = {}
        for r in rows[1:]:
            if all(v is None for v in r):
                continue
            def cell(i, num=False):
                v = r[i] if i < len(r) else ""
                return as_num(v) if num else strip_gene(v, genes)
            key = tuple(cell(i) for i in i_ph) + tuple(cell(i, True) for i in i_as)
            if not any(key):
                continue
            tabs.setdefault(stratum(sn, r, i_al, squash), {})[key] = (
                squash(r[i_rec] if i_rec < len(r) else ""),
                squash(r[i_cls] if i_cls is not None and i_cls < len(r) else ""))
        for st, tab in tabs.items():
            out[st] = {"genes": genes, "as_genes": as_genes, "tab": tab}
    wb.close()
    return out


def read_dip(path, gene):
    """{diplotype: (phenotype, activity score)}"""
    wb = openpyxl.load_workbook(path, read_only=True, data_only=True)
    ws = wb[wb.sheetnames[0]]
    rows = list(ws.iter_rows(values_only=True))
    wb.close()
    hdr = start = None
    for i, r in enumerate(rows[:6]):
        vals = [squash(v) for v in r]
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
    i_d, i_p, i_a = col("diplotype"), col("coded diplotype/phenotype", "phenotype summ",
                                          "phenotype"), col("activity score")
    out = {}
    for r in rows[start:]:
        if i_d is None or i_d >= len(r) or r[i_d] is None:
            continue
        d = re.sub(r"\s+", "", str(r[i_d]))
        if "/" not in d:
            continue
        out[d] = (strip_gene(r[i_p] if i_p is not None and i_p < len(r) else "", [gene]),
                  as_num(r[i_a] if i_a is not None and i_a < len(r) else ""))
    return out


def split_dip(d):
    parts = str(d).split("/")
    return (parts[0].strip(), parts[1].strip()) if len(parts) == 2 else None


def lookup(tab, phenos, scores):
    """권고 키 탐색: 표현형만 → 표현형+활성점수."""
    for key in (tuple(phenos), tuple(phenos) + tuple(scores)):
        if key in tab:
            return tab[key], key
    return None, None


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--rec-cache", required=True)
    ap.add_argument("--dip-cache", required=True)
    ap.add_argument("--out", required=True)
    ap.add_argument("--from", dest="d0", default="2022-01-28")
    a = ap.parse_args()
    recc, dipc = pathlib.Path(a.rec_cache), pathlib.Path(a.dip_cache)
    out = pathlib.Path(a.out); out.mkdir(parents=True, exist_ok=True)

    arts = api("file_artifact?select=*")
    rec_arts = [r for r in arts if r["type"] == "RECOMMENDATION"]
    # 파일명은 '<유전자>_DIPLOTYPE_PHENOTYPE_TABLE.xlsx'다. 유전자 기호로 색인한다
    # (MT-RNR1처럼 기호 안에 하이픈이 있어도 첫 밑줄 앞이 기호다).
    dip_arts = {r["filename"].split("_")[0].upper(): r
                for r in arts if r["type"] == "DIPLOTYPE_PHENOTYPE"}
    hist = collections.defaultdict(set)
    for h in api("file_artifact_history?select=*"):
        hist[h["fileid"]].add(h["changedate"][:10])
    # 최신판은 전역 최신 날짜가 아니다. 파일마다 현재 URL의 날짜(/report/<날짜>/)가 다르고,
    # 전역 최신 날짜를 모든 파일에 넣으면 대부분 404가 된다(2026-12-13 첫 실행 155건).
    d_all = sorted({d for s in hist.values() for d in s})
    def cur_date(art):
        return re.search(r"/report/(\d{4}-\d{2}-\d{2})/", art["url"]).group(1)
    print(f"RECOMMENDATION {len(rec_arts)}개 · DIPLOTYPE_PHENOTYPE {len(dip_arts)}개 "
          f"· 비교 {a.d0} -> 각 파일의 현재판 (전역 릴리스 {len(d_all)}개, 최신 {d_all[-1]})\n")

    # ---- 대립유전자 빈도 (환자 비율용) ----
    F = collections.defaultdict(dict)
    for r in api("population_frequency_view?select=genesymbol,name,population_group,"
                 "freq_weighted_avg"):
        if r["freq_weighted_avg"] is not None:
            F[(r["genesymbol"].upper(), r["population_group"])][r["name"]] = r["freq_weighted_avg"]
    groups = sorted({g for _, g in F})
    print(f"빈도 집단 {len(groups)}개: {', '.join(groups)}\n")

    miss, rows, summary = [], [], []
    dip_cache = {}

    def dip_for(gene, date):
        """date='LATEST'면 그 파일 자신의 현재판을 받는다."""
        if (gene, date) in dip_cache:
            return dip_cache[(gene, date)]
        art = dip_arts.get(gene)
        res = None
        if art:
            cur = cur_date(art)
            d = cur if date == "LATEST" else date
            dest = dipc / d / f"{gene}.xlsx"
            ok, msg = fetch(art["url"].replace(f"/report/{cur}/", f"/report/{d}/"), dest)
            if ok:
                try:
                    res = read_dip(dest, gene)
                except Exception as e:
                    miss.append((gene, date, f"파싱실패 {str(e)[:30]}"))
            else:
                miss.append((gene, date, msg))
        else:
            miss.append((gene, date, "DIPLOTYPE_PHENOTYPE 파일 없음"))
        dip_cache[(gene, date)] = res
        return res

    for art in sorted(rec_arts, key=lambda r: r["filename"]):
        drug = art["filename"].replace(" recommendation.xlsx", "")
        cur = cur_date(art)
        tabs = {}
        for d in (a.d0, cur):
            dest = recc / d / art["filename"].replace(" ", "_")
            ok, msg = fetch(art["url"].replace(f"/report/{cur}/", f"/report/{d}/"), dest)
            if not ok:
                miss.append((drug, d, msg)); tabs[d] = None; continue
            try:
                tabs[d] = read_rec(dest)
            except Exception as e:
                miss.append((drug, d, f"파싱실패 {str(e)[:30]}")); tabs[d] = None
        old, new = tabs.get(a.d0), tabs.get(cur)
        if not old or not new:
            continue
        for sheet in sorted(set(old) & set(new)):
            genes = new[sheet]["genes"]
            if len(genes) < 2:                       # 단일 유전자는 기존 B부가 이미 셌다
                continue
            dips = {}
            for g in genes:
                o, n = dip_for(g, a.d0), dip_for(g, "LATEST")
                if not o or not n:
                    dips = None; break
                dips[g] = (o, n)
            if not dips:
                summary.append((drug, sheet, ";".join(genes), 0, 0, 0.0, {}, "이배체형 표 없음"))
                continue

            # 유전자별 전이류: (ph_o, ph_n, as_o, as_n) -> 이배체형 수, 집단별 빈도 합
            classes = {}
            for g in genes:
                o, n = dips[g]
                cls = collections.defaultdict(lambda: [0, collections.Counter()])
                for d in set(o) & set(n):
                    k = (o[d][0], n[d][0], o[d][1], n[d][1])
                    cls[k][0] += 1
                    ab = split_dip(d)
                    if ab:
                        for grp in groups:
                            f = F.get((g, grp), {})
                            pa, pb = f.get(ab[0]), f.get(ab[1])
                            if pa is not None and pb is not None:
                                cls[k][1][grp] += pa * pa if ab[0] == ab[1] else 2 * pa * pb
                classes[g] = dict(cls)

            n_eval = n_diff = n_strict = n_skip = 0
            pat = collections.Counter(); pat_strict = collections.Counter()
            cause = collections.Counter()
            for combo in itertools.product(*(sorted(classes[g]) for g in genes)):
                n_comb = 1
                for g, k in zip(genes, combo):
                    n_comb *= classes[g][k][0]
                if not n_comb:
                    continue
                ph_o = [k[0] for k in combo]; ph_n = [k[1] for k in combo]
                # 활성점수 열은 **그 열이 있는 유전자만** 있고 순서도 헤더 순이다.
                # 유전자 전부의 점수를 늘어놓으면 키 길이가 달라져 전부 불일치한다
                # (2026-12-13: amitriptyline 등 TCA 5종 + sertraline이 평가 0건이 된 원인).
                so = {g: k[2] for g, k in zip(genes, combo)}
                sn = {g: k[3] for g, k in zip(genes, combo)}
                as_genes = new[sheet]["as_genes"]
                as_o = [so[g] for g in as_genes if g in so]
                as_n = [sn[g] for g in as_genes if g in sn]
                ro, ko = lookup(old[sheet]["tab"], ph_o, as_o)
                rn, _ = lookup(new[sheet]["tab"], ph_n, as_n)
                if ro is None or rn is None:
                    n_skip += n_comb
                    continue
                n_eval += n_comb
                if ro == rn:
                    continue
                n_diff += n_comb
                strict = ro[1] != rn[1]
                n_strict += n_comb if strict else 0
                for grp in groups:
                    f = 1.0
                    for g, k in zip(genes, combo):
                        f *= classes[g][k][1].get(grp, 0.0)
                    pat[grp] += f
                    if strict:
                        pat_strict[grp] += f
                rn_same, _ = lookup(new[sheet]["tab"], ph_o, as_o)
                tags = [t for t, on in (("표현형", ph_o != ph_n),
                                        ("활성점수", as_o != as_n and ph_o == ph_n),
                                        ("권고표", rn_same is not None and rn_same != ro)) if on]
                cause["+".join(tags) if tags else "판별불가"] += n_comb
                rows.append([drug, sheet, ";".join(genes), ";".join(ph_o), ";".join(ph_n),
                             n_comb, ro[1], rn[1], "Y" if strict else "N", ro[0], rn[0]])
            summary.append((drug, sheet, ";".join(genes), n_eval, n_diff, n_strict,
                            dict(cause), f"평가불가 유전형 {n_skip}", pat, pat_strict))

    # ---------------- 보고 ----------------
    done = [s for s in summary if len(s) > 8]
    print(f"== 다중 유전자 (약물 x 적응증) 조합 {len(summary)}개 중 평가한 것 {len(done)}개")
    for s in summary:
        if len(s) <= 8:
            print(f"  [제외] {s[0][:28]:<28} {s[2][:28]:<28} {s[7]}")
    te = td = ts = 0
    cause_tot = collections.Counter()
    print()
    for drug, sheet, genes, n_eval, n_diff, n_strict, cause, note, pat, pats in \
            sorted(done, key=lambda x: -x[4]):
        te += n_eval; td += n_diff; ts += n_strict
        for k, v in cause.items():
            cause_tot[k] += v
        if n_diff:
            print(f"  {drug[:24]:<24} {genes[:24]:<24} {sheet[:14]:<14} "
                  f"유전형 {n_eval:>9,}개 중 변경 {n_diff:>9,}개 ({100*n_diff/n_eval:5.2f}%) "
                  f"· 등급변경 {n_strict:>9,}개 ({100*n_strict/n_eval:5.2f}%)  {cause}")
    print(f"\n  합계: 평가 {te:,}개 중 지시 변경 {td:,}개"
          + (f" ({100*td/te:.2f}%)" if te else "")
          + f", 그중 등급 변경 {ts:,}개" + (f" ({100*ts/te:.2f}%)" if te else ""))
    print(f"  원인 분해: {dict(cause_tot)}")

    print("\n== 환자 비율 (집단별, 엄격 기준 = 권고등급 변경). HWE·유전자 간 독립 가정, Σp<1이면 하한")
    for drug, sheet, genes, n_eval, n_diff, n_strict, cause, note, pat, pats in \
            sorted(done, key=lambda x: -max(x[9].values() or [0])):
        if not pats:
            continue
        top = sorted(pats.items(), key=lambda kv: -kv[1])[:4]
        if top and top[0][1] > 0:
            print(f"  {drug[:24]:<24} {sheet[:14]:<14} "
                  + " · ".join(f"{g}: {100*v:.2f}%" for g, v in top))

    with (out / "multigene_drift.tsv").open("w", newline="") as f:
        w = csv.writer(f, delimiter="\t")
        w.writerow(["drug", "sheet", "genes", "phenotypes_2022", "phenotypes_latest",
                    "n_genotypes", "cls_2022", "cls_latest", "class_changed",
                    "rec_2022", "rec_latest"])
        w.writerows(rows)
    with (out / "multigene_summary.tsv").open("w", newline="") as f:
        w = csv.writer(f, delimiter="\t")
        w.writerow(["drug", "sheet", "genes", "n_eval", "n_diff", "n_strict", "cause", "note"]
                   + [f"patient_strict_{g}" for g in groups])
        for s in summary:
            base = list(s[:6]) + [json.dumps(s[6], ensure_ascii=False), s[7]]
            w.writerow(base + ([f"{s[9].get(g, 0):.6f}" for g in groups] if len(s) > 8
                               else ["" for _ in groups]))
    (out / "multigene_missing.json").write_text(json.dumps(miss, ensure_ascii=False, indent=1))
    print(f"\n표: {out/'multigene_drift.tsv'} , {out/'multigene_summary.tsv'} "
          f"(받지 못한 것 {len(miss)}건 → multigene_missing.json)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
