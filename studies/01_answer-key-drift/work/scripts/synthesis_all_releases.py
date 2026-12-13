#!/usr/bin/env python3
"""남은 것 10 — **합성(유전형→표현형→권고)을 전 릴리스로** 확장한다.

권고 층(90판×109약물)과 표현형 층(76판×16유전자)은 각각 전수가 됐지만, 둘을 **합성한** 측정은
아직 두 시점(2022-01-28 → 현재)이다. 두 층이 같은 날 함께 움직인 사례(2026-02-03 티오푸린,
2023-03-09 CYP2D6)가 확인됐으므로, 두 시점 비교는 그 공동 사건을 한 번으로 뭉갠다.

이 스크립트가 바꿀 수 있는 것은 **원인 분해 비율 하나**다 — writeup §4.3의
"단일 유전자 58.6%가 권고표 개정 / 다중 유전자 95.0%가 표현형 쪽". 머리 결론(편중, 2023-04-12)은
바뀌지 않는다: 합성에서만 생기는 변화의 환자 비율 상한이 이미 측정돼 있다(표현형 층 최대 5.46%).

방법
  · 날짜 축 = (그 유전자의 이배체형표 릴리스) ∪ (그 약물의 권고표 릴리스).
  · 각 날짜 d에서 "그 날의 답지" = (d 이하 최신 이배체형표, d 이하 최신 권고표).
  · 인접 날짜의 합성 결과를 비교한다. 분모는 **양쪽에 다 있는** 이배체형·권고 키.
  · 원인 분해: 표현형이 움직였나 · 활성점수가 움직였나 · 옛 키를 새 권고표에 넣어도 달라지나(권고표).
  · 환자 비율: HWE 유전형 빈도 합(`patient_level_impact.py`와 같은 규칙), 집단별 최대값을 함께 적는다.
  · 다중 유전자 약물은 **전이류 곱**으로 센다(`cpic_multigene_drift.py`와 같은 규칙) — 유전자마다
    이배체형을 (ph_prev, ph_cur, as_prev, as_cur)로 뭉치고, 류의 곱으로 유전형 수·빈도를 낸다.
  · 시트명은 정규화한다(`^population\\s+` 제거) — 2022-01-28에 `general` → `population general`로
    바뀌어, 정규화하지 않으면 그 릴리스에서 공통 키가 0이 된다.

네트워크는 두 번만 쓴다(파일 이력 · 인구 빈도). xlsx는 **캐시에 있는 것만** 읽고, 없는 날짜는 건너뛴다.

실행(백그라운드용):
  setsid nohup .venv/bin/python -I -W ignore -u scripts/synthesis_all_releases.py \\
      --rec-cache data/rec_xlsx_cache --dip-cache data/dip_xlsx_all \\
      --out results/2026-12-13_synthesis-all-releases < /dev/null \\
      > results/2026-12-13_synthesis-all-releases/synthesis_all_releases_out.txt 2>&1 &

진행 상황은 같은 폴더의 `STATUS.txt`에 한 줄씩 덮어쓴다(토큰 안 쓰고 `cat`으로 확인).
끝나면 `DONE.txt`가 생기고, 그 안에 결론 요약과 다음에 고칠 문서 위치가 적힌다.
"""
import argparse, collections, csv, datetime, itertools, json, os, pathlib, re, sys, time
import urllib.request

import openpyxl

CPIC = "https://api.cpicpgx.org/v1"
UA = {"User-Agent": "research-answer-key-drift/1.0"}
SKIP_SHEETS = {"change log", "notes", "generated", "column definitions"}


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


def squash(s):
    return re.sub(r"\s+", " ", str(s or "")).strip().lower()


def as_num(s):
    t = re.sub(r"[^0-9.\-]", "", str(s or ""))
    try:
        return f"{round(float(t), 3)}"
    except ValueError:
        return squash(s)


def strip_gene(s, genes):
    t = squash(s)
    for g in genes:
        t = re.sub(rf"^{re.escape(g.lower())}\s+", "", t)
    return t


def norm_sheet(sn):
    return re.sub(r"^population\s+", "", squash(sn))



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
    """{(시트, 키튜플): (권고문, 등급)} · 유전자 목록 · **시트별 유전자 열 순서**.

    키 튜플은 시트의 표현형 열이 놓인 순서로 만들어진다. 알파벳 순으로 조회하면 다중 유전자
    약물에서 전부 빗나가 n_eval이 0이 된다 (이전 세션이 같은 결함을 겪었다 — '활성점수 열 정렬').
    """
    wb = openpyxl.load_workbook(path, read_only=True, data_only=True)
    out, genes_all, sheet_genes, sheet_as = {}, set(), {}, {}
    for sn in wb.sheetnames:
        if squash(sn) in SKIP_SHEETS:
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
        genes_all.update(genes)
        sheet_genes[norm_sheet(sn)] = genes
        # 활성점수 열은 **일부 유전자에만** 있다 (TCA 시트는 CYP2D6만). 열 이름에서 유전자를 뽑아
        # 열 순서대로 둔다. 개수를 유전자 수로 가정하면 키 길이가 달라져 전부 빗나간다.
        as_genes = []
        for i in i_as:
            nm_ = hdr[i].replace("activity score", "").strip()
            hit = next((g for g in genes if g.lower() == nm_), None)
            as_genes.append(hit or (genes[0] if len(genes) == 1 else nm_.upper()))
        sheet_as[norm_sheet(sn)] = as_genes
        for r in rows[1:]:
            if all(v is None for v in r):
                continue
            key = tuple(strip_gene(r[i] if i < len(r) else "", genes) for i in i_ph) + \
                  tuple(as_num(r[i] if i < len(r) else "") for i in i_as)
            if not any(key):
                continue
            st_ = stratum(sn, r, i_al, lambda s: norm_sheet(s) if s is sn else squash(s))
            sheet_genes[st_] = genes
            sheet_as[st_] = as_genes
            out[(st_, key)] = (
                squash(r[i_rec] if i_rec < len(r) else ""),
                squash(r[i_cls] if i_cls is not None and i_cls < len(r) else ""))
    wb.close()
    return out, sorted(genes_all), sheet_genes, sheet_as


def read_dip(path, gene):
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
    i_d = col("diplotype")
    i_p = col("coded diplotype/phenotype", "phenotype summ", "phenotype")
    i_a = col("activity score")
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


def rec_of(tab, sheet, phs, ases):
    k1 = (sheet, tuple(phs))
    if k1 in tab:
        return tab[k1]
    return tab.get((sheet, tuple(phs) + tuple(ases)))


def hwe(a, b, f):
    pa, pb = f.get(a), f.get(b)
    if pa is None or pb is None:
        return None
    return pa * pa if a == b else 2 * pa * pb


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--rec-cache", required=True)
    ap.add_argument("--dip-cache", required=True)
    ap.add_argument("--out", required=True)
    ap.add_argument("--drugs", nargs="*", default=None, help="시험용: 약물 이름 몇 개만")
    ap.add_argument("--resume", action="store_true",
                    help="GENESETS_DONE.txt에 적힌 유전자 집합을 건너뛰고 기존 TSV에 이어 쓴다")
    a = ap.parse_args()
    recc = pathlib.Path(a.rec_cache); dipc = pathlib.Path(a.dip_cache)
    out = pathlib.Path(a.out); out.mkdir(parents=True, exist_ok=True)
    status = out / "STATUS.txt"
    t0 = time.time()

    def say(msg):
        status.write_text(f"{datetime.datetime.now():%Y-%m-%d %H:%M:%S} "
                          f"(+{(time.time()-t0)/60:.0f}분) {msg}\n")
        print(f"[{(time.time()-t0)/60:6.1f}분] {msg}", flush=True)

    say("시작 — API에서 파일 이력과 인구 빈도를 받는다")
    arts = api("file_artifact?select=*")
    hist = collections.defaultdict(set)
    for h in api("file_artifact_history?select=*"):
        hist[h["fileid"]].add(h["changedate"][:10])
    rec_art = {r["filename"].replace(" recommendation.xlsx", ""): r
               for r in arts if r["type"] == "RECOMMENDATION"}
    dip_art = {(r.get("entityids") or ["?"])[0]: r
               for r in arts if r["type"] == "DIPLOTYPE_PHENOTYPE"}
    F = collections.defaultdict(dict)
    for r in api("population_frequency_view?select=genesymbol,name,population_group,"
                 "freq_weighted_avg"):
        if r.get("freq_weighted_avg") is not None:
            F[(r["genesymbol"], r["population_group"])][str(r["name"]).strip()] = \
                float(r["freq_weighted_avg"])
    groups = sorted({g for _, g in F})

    # 캐시에 실제로 있는 날짜만 쓴다
    def dip_dates(gene):
        art = dip_art.get(gene)
        if not art:
            return []
        return sorted(d for d in hist.get(art["id"], ())
                      if (dipc / d / f"{gene}.xlsx").exists()
                      and (dipc / d / f"{gene}.xlsx").stat().st_size > 1000)

    def rec_dates(drug):
        art = rec_art.get(drug)
        if not art:
            return []
        fn = art["filename"].replace(" ", "_")
        return sorted(d for d in hist.get(art["id"], ())
                      if (recc / d / fn).exists() and (recc / d / fn).stat().st_size > 1000)

    # 약물의 유전자 집합은 현재판 권고표에서 읽는다
    say("약물마다 유전자 집합을 읽는다")
    drug_genes, drug_file = {}, {}
    for drug, art in sorted(rec_art.items()):
        if a.drugs and drug not in a.drugs:
            continue
        ds = rec_dates(drug)
        if not ds:
            continue
        fn = art["filename"].replace(" ", "_")
        try:
            _, genes, _sg, _sa = read_rec(recc / ds[-1] / fn)
        except Exception:
            continue
        if not genes or any(g not in dip_art for g in genes):
            continue
        if not all(dip_dates(g) for g in genes):
            continue
        drug_genes[drug] = genes
        drug_file[drug] = fn
    by_geneset = collections.defaultdict(list)
    for drug, genes in drug_genes.items():
        by_geneset[tuple(genes)].append(drug)
    say(f"대상 약물 {len(drug_genes)}개 · 유전자 집합 {len(by_geneset)}개 "
        f"(단일 {sum(1 for g in by_geneset if len(g)==1)} · 다중 {sum(1 for g in by_geneset if len(g)>1)})")

    rows, cause_tot = [], collections.Counter()
    done_f = out / "GENESETS_DONE.txt"
    done_sets = set()
    if a.resume and done_f.exists():
        done_sets = {x.strip() for x in done_f.read_text().splitlines() if x.strip()}
        tsv = out / "synthesis_release_changes.tsv"
        if tsv.exists():
            with tsv.open() as f:
                for r in csv.DictReader(f, delimiter="\t"):
                    r["cause"] = json.loads(r["cause"]) if r.get("cause") else {}
                    for k in ("n_eval", "n_instr_changed", "n_grade_changed"):
                        r[k] = int(r[k] or 0)
                    r["max_pct"] = float(r["max_pct"] or 0)
                    rows.append(r)
                    for k, v in r["cause"].items():
                        cause_tot[k] += v
        say(f"이어서 돌린다 — 끝난 유전자 집합 {len(done_sets)}개 · 기존 행 {len(rows)}개")
    gs_done = 0
    for genes, drugs in sorted(by_geneset.items(), key=lambda kv: (len(kv[0]), kv[0])):
        gs_done += 1
        if ";".join(genes) in done_sets:
            say(f"[{gs_done}/{len(by_geneset)}] {';'.join(genes)} — 건너뜀 (이미 끝남)")
            continue
        multi = len(genes) > 1
        all_dates = sorted({d for g in genes for d in dip_dates(g)} |
                           {d for dr in drugs for d in rec_dates(dr)})
        say(f"[{gs_done}/{len(by_geneset)}] {';'.join(genes)} · 약물 {len(drugs)}개 · "
            f"날짜 {len(all_dates)}개 ({all_dates[0]} ~ {all_dates[-1]})")
        dcache = {}          # gene -> (date, table)  마지막 두 개만 들고 간다
        prev = None          # (date, {gene: dip}, {drug: rec})
        for di, d in enumerate(all_dates):
            dips = {}
            ok = True
            for g in genes:
                ds = [x for x in dip_dates(g) if x <= d]
                if not ds:
                    ok = False; break
                use = ds[-1]
                if dcache.get(g, (None,))[0] != use:
                    try:
                        dcache[g] = (use, read_dip(dipc / use / f"{g}.xlsx", g))
                    except Exception:
                        ok = False; break
                dips[g] = dcache[g][1]
                if dips[g] is None:
                    ok = False; break
            if not ok:
                continue
            recs = {}
            for dr in drugs:
                ds = [x for x in rec_dates(dr) if x <= d]
                if not ds:
                    continue
                try:
                    t_, _g, sg_, sa_ = read_rec(recc / ds[-1] / drug_file[dr])
                    recs[dr] = (t_, sg_, sa_)
                except Exception:
                    continue
            if not recs:
                continue
            cur = (d, dips, recs)
            if prev is not None:
                pd_, pdip, prec = cur_cmp(prev, cur, genes, drugs, groups, F, multi,
                                          rows, cause_tot)
            prev = cur
            if di % 10 == 0:
                say(f"[{gs_done}/{len(by_geneset)}] {';'.join(genes)} "
                    f"{d} ({di+1}/{len(all_dates)}) · 누적 행 {len(rows)}")
        # 유전자 집합을 끝낼 때마다 중간 저장 — 중단돼도 결과가 남는다
        dump(out, rows, cause_tot, groups, partial=True)
        with done_f.open("a") as f:
            f.write(";".join(genes) + "\n")

    dump(out, rows, cause_tot, groups, partial=False)
    say(f"끝 — 행 {len(rows)}개")
    (out / "DONE.txt").write_text(done_text(rows, cause_tot))
    return 0


def cur_cmp(prev, cur, genes, drugs, groups, F, multi, rows, cause_tot):
    """인접 두 날짜의 합성 결과를 비교해 rows에 붙인다."""
    d0, dip0, rec0 = prev
    d1, dip1, rec1 = cur
    for drug in drugs:
        if drug not in rec0 or drug not in rec1:
            continue
        (om, sg_o, sa_o), (nm, sg_n, sa_n) = rec0[drug], rec1[drug]
        sheets = sorted({s for s, _ in om} & {s for s, _ in nm})
        for sheet in sheets:
            if multi:
                order = sg_n.get(sheet) or sg_o.get(sheet) or list(genes)
                if sorted(order) != sorted(genes):
                    order = list(genes)
                as_order = sa_n.get(sheet) or sa_o.get(sheet) or []
                as_order = [g for g in as_order if g in order]
                rec = multigene_row(order, as_order, dip0, dip1, om, nm, sheet, groups, F)
            else:
                rec = singlegene_row(genes[0], dip0, dip1, om, nm, sheet, groups, F)
            if rec is None or rec["n_eval"] == 0:
                continue
            rec.update({"drug": drug, "genes": ";".join(genes), "sheet": sheet,
                        "from_date": d0, "to_date": d1,
                        "kind": "multigene" if multi else "singlegene"})
            if rec["n_instr_changed"] or rec["n_grade_changed"]:
                rows.append(rec)
                for k, v in rec["cause"].items():
                    cause_tot[k] += v
    return cur


def singlegene_row(gene, dip0, dip1, om, nm, sheet, groups, F):
    o, n = dip0[gene], dip1[gene]
    n_eval = n_instr = n_grade = 0
    cause = collections.Counter()
    mass = {g: 0.0 for g in groups}
    for dp in set(o) & set(n):
        ph_o, as_o = o[dp]
        ph_n, as_n = n[dp]
        ro = rec_of(om, sheet, (ph_o,), (as_o,))
        rn = rec_of(nm, sheet, (ph_n,), (as_n,))
        if ro is None or rn is None:
            continue
        n_eval += 1
        if ro == rn:
            continue
        n_instr += 1
        graded = ro[1] != rn[1]
        if graded:
            n_grade += 1
            parts = dp.split("/")
            if len(parts) == 2:
                for grp in groups:
                    v = hwe(parts[0].strip(), parts[1].strip(), F.get((gene, grp), {}))
                    if v:
                        mass[grp] += v
        ph_moved = ph_o != ph_n
        as_moved = as_o != as_n
        same_key_new = rec_of(nm, sheet, (ph_o,), (as_o,))
        tbl_moved = same_key_new is not None and same_key_new != ro
        tags = [t for t, on in (("표현형", ph_moved),
                                ("활성점수", as_moved and not ph_moved),
                                ("권고표", tbl_moved)) if on]
        cause["+".join(tags) if tags else "판별불가"] += 1
    r = {"n_eval": n_eval, "n_instr_changed": n_instr, "n_grade_changed": n_grade,
         "cause": dict(cause)}
    for grp in groups:
        r[f"pct_{grp}"] = round(100 * mass[grp], 4)
    r["max_pct"] = round(100 * max(mass.values()), 4) if mass else 0.0
    return r


def multigene_row(genes, as_genes, dip0, dip1, om, nm, sheet, groups, F):
    """전이류 곱. `genes`는 **그 시트의 열 순서**여야 한다(알파벳 순이면 키가 전부 빗나간다)."""
    classes = {}
    for g in genes:
        o, n = dip0[g], dip1[g]
        cl = collections.defaultdict(lambda: {"n": 0, "f": {x: 0.0 for x in groups}})
        for dp in set(o) & set(n):
            k = (o[dp][0], n[dp][0], o[dp][1], n[dp][1])
            c = cl[k]
            c["n"] += 1
            parts = dp.split("/")
            if len(parts) == 2:
                for grp in groups:
                    v = hwe(parts[0].strip(), parts[1].strip(), F.get((g, grp), {}))
                    if v:
                        c["f"][grp] += v
        if not cl:
            return None
        classes[g] = dict(cl)
    n_eval = n_instr = n_grade = 0
    cause = collections.Counter()
    mass = {g: 0.0 for g in groups}
    for combo in itertools.product(*(classes[g].items() for g in genes)):
        keys = [c[0] for c in combo]
        meta = [c[1] for c in combo]
        n_geno = 1
        for m in meta:
            n_geno *= m["n"]
        if n_geno == 0:
            continue
        kv = dict(zip(genes, keys))
        ph_o = tuple(kv[g][0] for g in genes); ph_n = tuple(kv[g][1] for g in genes)
        as_o = tuple(kv[g][2] for g in as_genes); as_n = tuple(kv[g][3] for g in as_genes)
        ro = rec_of(om, sheet, ph_o, as_o)
        rn = rec_of(nm, sheet, ph_n, as_n)
        if ro is None or rn is None:
            continue
        n_eval += n_geno
        if ro == rn:
            continue
        n_instr += n_geno
        graded = ro[1] != rn[1]
        if graded:
            n_grade += n_geno
            for grp in groups:
                pm = 1.0
                for m in meta:
                    pm *= m["f"][grp]
                mass[grp] += pm
        ph_moved = ph_o != ph_n
        as_moved = as_o != as_n
        same_key_new = rec_of(nm, sheet, ph_o, as_o)
        tbl_moved = same_key_new is not None and same_key_new != ro
        tags = [t for t, on in (("표현형", ph_moved),
                                ("활성점수", as_moved and not ph_moved),
                                ("권고표", tbl_moved)) if on]
        cause["+".join(tags) if tags else "판별불가"] += n_geno
    r = {"n_eval": n_eval, "n_instr_changed": n_instr, "n_grade_changed": n_grade,
         "cause": dict(cause)}
    for grp in groups:
        r[f"pct_{grp}"] = round(100 * mass[grp], 6)
    r["max_pct"] = round(100 * max(mass.values()), 6) if mass else 0.0
    return r


def dump(out, rows, cause_tot, groups, partial):
    if not rows:
        return
    cols = ["kind", "drug", "genes", "sheet", "from_date", "to_date", "n_eval",
            "n_instr_changed", "n_grade_changed", "max_pct"] + \
           [f"pct_{g}" for g in groups] + ["cause"]
    p = out / "synthesis_release_changes.tsv"
    with p.open("w", newline="") as f:
        w = csv.writer(f, delimiter="\t")
        w.writerow(cols)
        for r in rows:
            w.writerow([json.dumps(r.get(c), ensure_ascii=False) if c == "cause"
                        else r.get(c, "") for c in cols])
    (out / "cause_totals.json").write_text(json.dumps(
        {"partial": partial, "cause": dict(cause_tot)}, ensure_ascii=False, indent=1))


def done_text(rows, cause_tot):
    single = [r for r in rows if r["kind"] == "singlegene"]
    multi = [r for r in rows if r["kind"] == "multigene"]

    def share(rws):
        c = collections.Counter()
        for r in rws:
            for k, v in r["cause"].items():
                c[k] += v
        t = sum(c.values())
        return t, [(k, v, 100 * v / t) for k, v in c.most_common()] if t else []

    ts, ss = share(single)
    tm, sm = share(multi)
    lines = ["# 합성 전 릴리스 측정 — 끝났다", ""]
    lines.append(f"행 {len(rows)}개 (단일 유전자 {len(single)} · 다중 유전자 {len(multi)})")
    lines.append("")
    lines.append("## 원인 분해 — writeup §4.3의 두 숫자를 이 값으로 바꾼다")
    lines.append(f"단일 유전자 (지시 변경 {ts}건):")
    for k, v, pc in ss:
        lines.append(f"  {k or '(없음)':<16}{v:>12}  {pc:6.2f}%   (종전 두 시점: 권고표 58.6%)")
    lines.append(f"다중 유전자 (지시 변경 {tm}건):")
    for k, v, pc in sm:
        lines.append(f"  {k or '(없음)':<16}{v:>12}  {pc:6.2f}%   (종전 두 시점: 표현형 95.0%)")
    big = sorted((r for r in rows if r["n_grade_changed"]),
                 key=lambda r: -r["max_pct"])[:15]
    lines += ["", "## 환자 비율이 큰 (릴리스 × 약물) 상위 15 — 10%를 넘는 것이 있는지가 핵심",
              f"{'릴리스':<12}{'약물':<24}{'등급변경':>10}{'환자최대':>10}"]
    for r in big:
        lines.append(f"{r['to_date']:<12}{r['drug'][:23]:<24}"
                     f"{r['n_grade_changed']:>10}{r['max_pct']:>9.3f}%")
    over = [r for r in rows if r["max_pct"] >= 10]
    lines += ["", f"환자 10% 이상인 (릴리스 × 약물): **{len(over)}개**"]
    for r in sorted(over, key=lambda r: -r["max_pct"]):
        lines.append(f"  {r['to_date']} {r['drug']} {r['max_pct']:.3f}%")
    lines += ["", "## 다음 세션이 할 일", "",
              "1. 위 '원인 분해'로 `cpic-drift_writeup.md` §4.3의 58.6% / 95.0%를 교체한다.",
              "   종전 값은 두 시점 비교에서 나온 것이고, 이 값이 전 릴리스 값이다.",
              "2. `cpic-drift_claims.md` C2의 같은 두 숫자도 함께 바꾼다.",
              "3. 환자 10% 이상이 **2023-04-12 말고 더 있으면** 머리 결론(편중)이 흔들린다 —",
              "   폐기 조건 1이 발동하므로 `cpic-drift_report.md`의 판정을 다시 쓴다.",
              "   없으면 결론은 그대로이고, §4.3 표만 갱신하면 끝이다.",
              "4. `work/scripts/verify_closure.py`의 TRACE에 이 폴더의 값을 추가한다.",
              "5. 커밋 후 `study/cpic-answer-key-drift`에 푸시한다."]
    return "\n".join(lines) + "\n"


if __name__ == "__main__":
    sys.exit(main())
