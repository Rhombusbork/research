#!/usr/bin/env python3
"""후보 C4 결정 관문 — 답지 드리프트가 **투약 권고까지** 전파되는가.

이전 파일럿은 유전형→표현형 층에서 멈췄다(20,140개 중 1,640개 변경). 그 변화가
처방 지시를 바꾸지 않으면 C4는 "DB가 변했다"는 기술에 그친다. 그래서 두 가지를 센다.

A부. 권고 표 자체의 드리프트: 같은 표현형에 대한 'Therapeutic Recommendation'과
     'Classification of Recommendation'이 2022판과 최신판 사이에 바뀌었는가. (약 109개 파일)

B부. 합성(원인 분해): 같은 유전형을 2022 답지와 최신 답지로 각각 끝까지 통과시킨다.
       rec_2022( pheno_2022(diplotype) )  vs  rec_now( pheno_now(diplotype) )
     결과가 다른 유전형을 세고, 원인을 2x2로 나눈다:
       · 표현형만 바뀜 (권고 표는 그대로)
       · 권고 표만 바뀜 (표현형은 그대로)
       · 둘 다
     단일 유전자 약물만 1차 대상이다(amitriptyline처럼 CYP2C19 x CYP2D6 결합 키는 제외하고 센다).

입력: CPIC 공개 파일. 유전형→표현형 표는 cpic_phenotype_drift_pilot.py 가 받아 둔 캐시를 쓴다.
      내려받은 xlsx는 외부 파일이다 — 날짜별 빈 폴더, 경로는 인자, 실행은 -I.

실행:
  .venv/bin/python -I studies/00_debates/work/scripts/cpic_recommendation_drift.py \
     --cache <빈폴더> --dip-cache <파일럿이 쓴 폴더> --out <results폴더> [--from 2022-01-28]
"""
import argparse, collections, csv, json, pathlib, re, sys, urllib.error, urllib.request

import openpyxl

CPIC = "https://api.cpicpgx.org/v1"
UA = {"User-Agent": "research-answer-key-audit/1.0"}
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
    """2026판은 표현형 문자열에 유전자 접두어를 붙인다('CYP2C19 Normal Metabolizer')."""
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
    """{(sheet, key tuple): (recommendation, classification)} 와 키를 만든 유전자 목록."""
    wb = openpyxl.load_workbook(path, read_only=True, data_only=True)
    out, genes_all = {}, set()
    for sn in wb.sheetnames:
        if squash(sn) in SKIP_SHEETS:
            continue
        ws = wb[sn]
        rows = list(ws.iter_rows(values_only=True))
        if not rows:
            continue
        hdr = [squash(v) for v in rows[0]]
        i_pheno = [i for i, h in enumerate(hdr) if h.endswith("phenotype")]
        i_al = [i for i, h in enumerate(hdr) if h.endswith("allele status")]
        i_as = [i for i, h in enumerate(hdr) if "activity score" in h]
        i_rec = next((i for i, h in enumerate(hdr) if "therapeutic recommendation" in h), None)
        i_cls = next((i for i, h in enumerate(hdr) if "classification of recommendation" in h), None)
        if not i_pheno or i_rec is None:
            continue
        genes = [hdr[i].replace(" phenotype", "").upper() for i in i_pheno]
        genes_all.update(genes)
        for r in rows[1:]:
            if all(v is None for v in r):
                continue
            key = tuple(strip_gene(r[i] if i < len(r) else "", genes) for i in i_pheno) + \
                  tuple(as_num(r[i] if i < len(r) else "") for i in i_as)
            if not any(key):
                continue
            rec = squash(r[i_rec] if i_rec < len(r) else "")
            cls = squash(r[i_cls] if i_cls is not None and i_cls < len(r) else "")
            out[(stratum(sn, r, i_al, squash), key)] = (rec, cls)
    wb.close()
    return out, sorted(genes_all)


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


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--cache", required=True)
    ap.add_argument("--dip-cache", required=True)
    ap.add_argument("--out", required=True)
    ap.add_argument("--from", dest="d0", default="2022-01-28")
    a = ap.parse_args()
    cache = pathlib.Path(a.cache); dipc = pathlib.Path(a.dip_cache); out = pathlib.Path(a.out)
    out.mkdir(parents=True, exist_ok=True)

    arts = [r for r in api("file_artifact?select=*") if r["type"] == "RECOMMENDATION"]
    hist = collections.defaultdict(set)
    for h in api("file_artifact_history?select=*"):
        hist[h["fileid"]].add(h["changedate"][:10])
    print(f"RECOMMENDATION 파일 {len(arts)}개\n")

    # ---------- A부: 권고 표 자체의 드리프트 ----------
    print("== A부. 같은 표현형에 대한 권고가 바뀌었는가")
    rows_a, pairs_now, pairs_old, miss = [], {}, {}, []
    gene_of = {}
    for art in sorted(arts, key=lambda r: r["filename"]):
        drug = art["filename"].replace(" recommendation.xlsx", "")
        cur = re.search(r"/report/(\d{4}-\d{2}-\d{2})/", art["url"]).group(1)
        d1 = cur
        tabs = {}
        for d in (a.d0, d1):
            dest = cache / d / art["filename"].replace(" ", "_")
            ok, msg = fetch(art["url"].replace(f"/report/{cur}/", f"/report/{d}/"), dest)
            if not ok:
                miss.append((drug, d, msg)); tabs[d] = None; continue
            try:
                tabs[d] = read_rec(dest)
            except Exception as e:
                miss.append((drug, d, f"파싱실패 {str(e)[:30]}")); tabs[d] = None
        o, n = tabs.get(a.d0), tabs.get(d1)
        if not o or not n:
            continue
        (om, og), (nm, ng) = o, n
        gene_of[drug] = ng
        pairs_old[drug], pairs_now[drug] = om, nm
        both = set(om) & set(nm)
        rec_ch = [k for k in both if om[k][0] != nm[k][0]]
        cls_ch = [k for k in both if om[k][1] != nm[k][1]]
        rows_a.append({"drug": drug, "genes": ";".join(ng), "n_genes": len(ng),
                       "latest_release": d1, "keys_old": len(om), "keys_new": len(nm),
                       "keys_both": len(both), "rec_changed": len(rec_ch),
                       "cls_changed": len(cls_ch),
                       "keys_added": len(set(nm) - set(om)), "keys_removed": len(set(om) - set(nm))})
    print(f"  비교한 약물 {len(rows_a)}개 (받지 못한 것 {len(miss)}건)")
    tot = collections.Counter()
    for r in rows_a:
        tot["both"] += r["keys_both"]; tot["rec"] += r["rec_changed"]
        tot["cls"] += r["cls_changed"]; tot["add"] += r["keys_added"]; tot["rm"] += r["keys_removed"]
    print(f"  공통 (표현형키) {tot['both']}개 중 권고문 변경 {tot['rec']}개, 권고등급 변경 {tot['cls']}개")
    print(f"  키 추가 {tot['add']}개, 키 삭제 {tot['rm']}개")
    changed = [r for r in rows_a if r["rec_changed"] or r["cls_changed"]]
    print(f"  권고가 하나라도 바뀐 약물 {len(changed)}/{len(rows_a)}개:")
    for r in sorted(changed, key=lambda x: -x["rec_changed"])[:20]:
        print(f"    {r['drug'][:30]:<30} 유전자 {r['genes'][:22]:<22} 권고문 {r['rec_changed']:>3} · 등급 {r['cls_changed']:>3} (공통 {r['keys_both']})")
    single = [r for r in rows_a if r["n_genes"] == 1]
    print(f"  단일 유전자 약물 {len(single)}/{len(rows_a)}개 (B부 대상)")

    # ---------- B부: 유전형 -> 표현형 -> 권고 합성 ----------
    print("\n== B부. 같은 유전형이 2022 답지와 최신 답지에서 다른 처방 지시를 받는가")
    dates = sorted({d for s in hist.values() for d in s})
    d_latest = dates[-1]
    rows_b, summary_b, skipped_b = [], [], []
    for r in single:
        drug, gene = r["drug"], r["genes"]
        p_old = dipc / a.d0 / f"{gene}.xlsx"
        p_new = dipc / d_latest / f"{gene}.xlsx"
        # 빠지는 약물은 이유와 함께 찍는다. 2026-12-13 재계산에서 이배체형 캐시가 덜 찬 채로 돌아
        # DPYD·SLCO1B1·UGT1A1·CYP3A5 약물 16조합이 소리 없이 빠졌다(40 -> 24).
        if not (p_old.exists() and p_new.exists()):
            skipped_b.append((drug, gene, "이배체형 파일 없음: " + ", ".join(str(p) for p in (p_old, p_new) if not p.exists())))
            continue
        try:
            dip_o, dip_n = read_dip(p_old, gene), read_dip(p_new, gene)
        except Exception as e:
            skipped_b.append((drug, gene, f"이배체형 파싱 실패 {str(e)[:40]}"))
            continue
        if not dip_o or not dip_n:
            skipped_b.append((drug, gene, "이배체형 표 비어 있음"))
            continue
        om, nm = pairs_old[drug], pairs_now[drug]
        sheets = sorted({s for s, _ in om} & {s for s, _ in nm})
        for sheet in sheets:
            n_eval = n_diff = 0
            cause = collections.Counter()
            for d in sorted(set(dip_o) & set(dip_n)):
                ph_o, as_o = dip_o[d]
                ph_n, as_n = dip_n[d]
                ko = (ph_o,) if (sheet, (ph_o,)) in om else (ph_o, as_o)
                kn = (ph_n,) if (sheet, (ph_n,)) in nm else (ph_n, as_n)
                ro, rn = om.get((sheet, ko)), nm.get((sheet, kn))
                if ro is None or rn is None:
                    continue
                n_eval += 1
                if ro == rn:
                    continue
                n_diff += 1
                ph_moved = ph_o != ph_n
                as_moved = as_o != as_n          # CYP2D6 활성점수 구간 재정의가 여기로 들어온다
                # 권고 표만의 변화인지: **옛 키를 최신 권고 표**에 넣어 결과가 달라지는지 본다
                rn_same_key = nm.get((sheet, ko))
                tbl_moved = rn_same_key is not None and rn_same_key != ro
                tags = [t for t, on in (("표현형", ph_moved), ("활성점수", as_moved and not ph_moved),
                                        ("권고표", tbl_moved)) if on]
                cause["+".join(tags) if tags else "판별불가"] += 1
                rows_b.append([drug, gene, sheet, d, ph_o, ph_n, ro[0], rn[0], ro[1], rn[1]])
            if n_eval:
                summary_b.append((drug, gene, sheet, n_eval, n_diff, dict(cause)))
    print(f"  (약물, 적응증) 조합 {len(summary_b)}개 평가")
    print(f"  B부에서 빠진 단일 유전자 약물 {len(skipped_b)}개" + "".join(f"\n    - {d} ({g}): {why}" for d, g, why in skipped_b))
    te = td = 0
    cause_tot = collections.Counter()
    for drug, gene, sheet, n_eval, n_diff, cause in sorted(summary_b, key=lambda x: -x[4]):
        te += n_eval; td += n_diff
        for k, v in cause.items():
            cause_tot[k] += v
        if n_diff:
            print(f"    {drug[:26]:<26} {gene:<9} {sheet[:20]:<20} 유전형 {n_eval:>6}개 중 지시 변경 {n_diff:>6}개 ({100*n_diff/n_eval:5.2f}%) {cause}")
    print(f"\n  합계: 평가 {te}개 중 처방 지시가 달라진 (유전형x약물x적응증) {td}개"
          + (f" ({100*td/te:.2f}%)" if te else ""))
    print(f"  원인 분해: {dict(cause_tot)}")
    strict = sum(1 for r in rows_b if r[8] != r[9])
    print(f"  그중 **CPIC 권고등급 자체가 바뀐 것**: {strict}개"
          + (f" ({100*strict/te:.2f}%)" if te else "")
          + "  ← 문구 손질을 제외한 엄격한 수치")

    # ---------- C부: 권고문 변경이 실질인가 문구 손질인가 ----------
    # 'Therapeutic Recommendation' 문자열이 달라졌다고 처방이 달라진 것이 아니다.
    # 서로 다른 (옛 문구 -> 새 문구) 전이를 중복 없이 모두 찍어 사람이 판정할 수 있게 한다.
    # CPIC 자신의 통제어휘('Classification of Recommendation': Strong/Moderate/Optional/
    # No Recommendation/n/a)가 바뀐 전이는 **실질 변경**이다. 등급이 같고 문구만 바뀐 전이는
    # 사람이 읽어 판정해야 한다 — 그래서 전수를 찍는다.
    print("\n== C부. 권고 전이 전수 (중복 제거)")
    trans = collections.Counter()
    for r in rows_b:
        trans[(r[0], r[6], r[7], r[8], r[9])] += 1
    cls_moved = {k: v for k, v in trans.items() if k[3] != k[4]}
    txt_only = {k: v for k, v in trans.items() if k[3] == k[4]}
    print(f"  서로 다른 전이 {len(trans)}개 (유전형 조합 {sum(trans.values())}건)")
    print(f"  · CPIC 권고등급이 바뀐 전이 {len(cls_moved)}개 → 유전형 {sum(cls_moved.values())}건 (실질 변경)")
    print(f"  · 등급은 같고 문구만 바뀐 전이 {len(txt_only)}개 → 유전형 {sum(txt_only.values())}건 (사람이 판정)")
    for title, grp in (("등급이 바뀐 전이", cls_moved), ("등급 동일, 문구만 바뀐 전이", txt_only)):
        print(f"\n  --- {title} ---")
        for (drug, ro, rn, co, cn), c in sorted(grp.items(), key=lambda kv: -kv[1]):
            print(f"\n  [{drug}] 유전형 {c}건  등급 {co!r} -> {cn!r}")
            print(f"    옛: {ro[:300]}")
            print(f"    새: {rn[:300]}")

    with (out / "cpic_recommendation_drift_A.tsv").open("w", newline="") as f:
        w = csv.DictWriter(f, delimiter="\t", fieldnames=list(rows_a[0].keys()))
        w.writeheader(); w.writerows(rows_a)
    # 권고문 전문을 유전형마다 적으면 7MB가 된다(서로 다른 전이는 79개뿐이다).
    # 전이 표(전문)와 유전형 표(전이 id 참조)로 나눠 쓴다.
    tid = {}
    for r in rows_b:
        k = (r[0], r[6], r[7], r[8], r[9])
        if k not in tid:
            tid[k] = len(tid) + 1
    with (out / "cpic_recommendation_transitions.tsv").open("w", newline="") as f:
        w = csv.writer(f, delimiter="\t")
        w.writerow(["transition_id", "drug", "n_diplotype_combos", "cls_old", "cls_new",
                    "class_changed", "rec_old", "rec_new"])
        for k, i in sorted(tid.items(), key=lambda kv: kv[1]):
            drug, ro, rn, co, cn = k
            w.writerow([i, drug, trans[k], co, cn, "Y" if co != cn else "N", ro, rn])
    with (out / "cpic_recommendation_drift_B.tsv").open("w", newline="") as f:
        w = csv.writer(f, delimiter="\t")
        w.writerow(["transition_id", "drug", "gene", "sheet", "diplotype",
                    "phenotype_old", "phenotype_new"])
        for r in rows_b:
            w.writerow([tid[(r[0], r[6], r[7], r[8], r[9])], r[0], r[1], r[2], r[3], r[4], r[5]])
    (out / "cpic_recommendation_drift_missing.json").write_text(
        json.dumps(miss, ensure_ascii=False, indent=1))
    print(f"\n표: {out/'cpic_recommendation_drift_A.tsv'} , "
          f"{out/'cpic_recommendation_transitions.tsv'} (전이 {len(tid)}개, 전문) , "
          f"{out/'cpic_recommendation_drift_B.tsv'} (유전형별, 전이 id 참조)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
