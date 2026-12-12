#!/usr/bin/env python3
"""ClinVar 미스센스 변이를 AlphaFold 단량체 구조에 매핑하고 구조 특징을 붙인다.

환경: micromamba `bioinfo-py` (biopython, freesasa, scipy, mkdssp 4.x).

잔기 특징
- plddt        : AF 신뢰도 (CA의 B-factor)
- rsa          : 상대 용매 접근 면적 (freesasa, 잔기 relativeTotal)
- ss           : DSSP 8상태 → H(H,G,I) / E(E,B) / C(그 외)
- site_dist    : UniProt 결합·활성 부위 잔기까지 최소 중원자 거리 (Å)
- in_domain    : UniProt Zinc finger 또는 DNA binding 구간 안

"구조적 해석 가능" 규칙 — 결과를 보기 전에 고정 (2026-12-12)
  interpretable = plddt >= 70 AND (rsa < 0.25 OR site_dist <= 6 OR in_domain)
  즉, 잘 예측된 영역에서 (묻힌 잔기 | 금속/활성 부위 근처 | 아연핑거·DNA결합 도메인).
  Haque 2023(doi:10.1016/j.isci.2023.108040)의 98.3%/96.2%는 복합체 모델을 보고 내린
  수작업 판정이라 같은 지표가 아니다. 이 규칙은 그 근사다. 단량체라 RAG1–RAG2·DNA
  계면은 반영하지 못한다.

배경: 같은 규칙을 단백질의 모든 잔기에 적용한 비율 → 무작위 위치였을 때의 기대치.

복합체 접촉 확장 (--contacts, 2026-12-12 추가, 결과를 보기 전에 고정)
  map_complex_contacts.py의 residue_contacts.tsv(마우스 RAG 복합체 4상태 + ZDD 이량체)를 붙인다.
  c_iface   = 다른 RAG1/RAG2 사슬과 4.5 Å 이내 (어느 상태든)
  c_dna     = DNA와 4.5 Å 이내 (어느 상태든)
  c_contact = c_iface OR c_dna
  interpretable_complex = interpretable OR c_contact          ← 1차 기준
  struct_or_contact     = c_struct_any OR c_contact           (pLDDT 문턱 없음)
  [사후, RAG2 PHD 미충족을 본 뒤 추가] interpretable_exp
        = ((plddt >= 70 OR c_covered) AND c_struct_any) OR c_contact
        c_covered = 어느 실험 구조(복합체 4상태, 1RMD, 2V88 PHD)에든 관측된 잔기

사용:
    ~/micromamba/envs/bioinfo-py/bin/python scripts/map_variants_structure.py \
        --variants results/2026-12-12_rag-structure-map/clinvar_missense.tsv \
        --outdir   results/2026-12-12_rag-structure-map
"""
import argparse
import csv
import json
import math
import os
import subprocess
import tempfile
import time
import urllib.request

import freesasa
import numpy as np
from Bio.PDB import PDBParser
from Bio.SeqUtils import seq1
from scipy.stats import binomtest, fisher_exact
from scipy.stats.contingency import odds_ratio

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
STRUCT_DIR = os.path.join(ROOT, "data", "structures")
CACHE = os.path.join(ROOT, "data", "uniprot_cache.json")
MKDSSP = os.path.join(os.path.dirname(os.path.realpath(__import__("sys").executable)), "mkdssp")

PLDDT_MIN, RSA_BURIED, SITE_DIST = 70.0, 0.25, 6.0
SS3 = {"H": "H", "G": "H", "I": "H", "E": "E", "B": "E"}


# ---------- 구조 특징 ----------
def residues(pdb):
    s = PDBParser(QUIET=True).get_structure("m", pdb)
    return {r.id[1]: r for r in s[0]["A"] if r.id[0] == " "}


def sasa_rel(pdb):
    st = freesasa.Structure(pdb)
    res = freesasa.calc(st).residueAreas()["A"]
    return {int(k): v.relativeTotal for k, v in res.items()}


def dssp(pdb):
    with tempfile.TemporaryDirectory() as d:
        out = os.path.join(d, "o.dssp")
        subprocess.run([MKDSSP, "--output-format", "dssp", pdb, out],
                       capture_output=True, text=True, check=True)
        lines = open(out).read().splitlines()
    i = next(k for k, l in enumerate(lines) if l.startswith("  #  RESIDUE"))
    ss = {}
    for l in lines[i + 1:]:
        if l[13] == "!":
            continue
        ss[int(l[5:10])] = SS3.get(l[16], "C")
    return ss


def uniprot_features(acc, outdir):
    """UniProt 특징. 결과 폴더에 응답을 저장하고, 있으면 그것을 쓴다 (재현성)."""
    path = os.path.join(outdir, f"uniprot_features_{acc}.json")
    if os.path.exists(path):
        d = json.load(open(path, encoding="utf-8"))
    else:
        url = (f"https://rest.uniprot.org/uniprotkb/{acc}.json"
               "?fields=ft_zn_fing,ft_binding,ft_act_site,ft_dna_bind")
        req = urllib.request.Request(url, headers={"User-Agent": "iei-structure-study/0.1"})
        with urllib.request.urlopen(req, timeout=60) as r:
            d = json.loads(r.read())
            d["_retrieved"] = time.strftime("%Y-%m-%d")
            d["_uniprot_release"] = r.headers.get("X-UniProt-Release", "")
        json.dump(d, open(path, "w", encoding="utf-8"), indent=1)
    sites, domains = set(), []
    for f in d.get("features", []):
        a, b = f["location"]["start"]["value"], f["location"]["end"]["value"]
        if f["type"] in ("Binding site", "Active site"):
            sites.update(range(a, b + 1))
        elif f["type"] in ("Zinc finger", "DNA binding"):
            domains.append((a, b, f.get("description", f["type"])))
    return sites, domains


def site_distance(res, sites):
    site_xyz = np.array([a.coord for p in sites if p in res for a in res[p]
                         if a.element != "H"])
    out = {}
    for p, r in res.items():
        if len(site_xyz) == 0:
            out[p] = math.inf
            continue
        xyz = np.array([a.coord for a in r if a.element != "H"])
        out[p] = float(np.sqrt(((xyz[:, None] - site_xyz[None]) ** 2).sum(-1)).min())
    return out


def residue_table(gene, acc, outdir):
    pdb = os.path.join(STRUCT_DIR, f"{gene}_{acc}.pdb")
    res = residues(pdb)
    rsa, ss = sasa_rel(pdb), dssp(pdb)
    sites, domains = uniprot_features(acc, outdir)
    sd = site_distance(res, sites)
    tab = {}
    for p, r in res.items():
        dom = next((d[2] for d in domains if d[0] <= p <= d[1]), "")
        row = {
            "aa": seq1(r.get_resname()),
            "plddt": float(r["CA"].get_bfactor()),
            "rsa": float(rsa.get(p, float("nan"))),
            "ss": ss.get(p, "C"),
            "site_dist": sd[p],
            "domain": dom,
        }
        row["c_confident"] = row["plddt"] >= PLDDT_MIN
        row["c_buried"] = row["rsa"] < RSA_BURIED
        row["c_near_site"] = row["site_dist"] <= SITE_DIST
        row["c_domain"] = bool(dom)
        row["c_struct_any"] = row["c_buried"] or row["c_near_site"] or row["c_domain"]
        row["interpretable"] = row["c_confident"] and row["c_struct_any"]
        tab[p] = row
    return tab, len(sites), domains


# ---------- 통계 ----------
def wilson(k, n, z=1.959964):
    if n == 0:
        return float("nan"), float("nan")
    p = k / n
    d = 1 + z * z / n
    c = (p + z * z / (2 * n)) / d
    h = z * math.sqrt(p * (1 - p) / n + z * z / (4 * n * n)) / d
    return max(0.0, c - h), min(1.0, c + h)


def residue_groups(rows):
    """잔기 단위로 접는다. P/LP 레코드가 하나라도 있으면 병원성 잔기.
    양성 잔기 = B/LB 레코드가 있고 P/LP 레코드는 없는 잔기."""
    by = {}
    for r in rows:
        by.setdefault(int(r["pos"]), []).append(r)
    path = [v[0] for v in by.values() if any(x["class_group"] == "pathogenic" for x in v)]
    ben = [v[0] for v in by.values() if any(x["class_group"] == "benign" for x in v)
           and not any(x["class_group"] == "pathogenic" for x in v)]
    return {"pathogenic": path, "benign": ben}


CRIT = ["c_confident", "c_buried", "c_near_site", "c_domain", "c_struct_any", "interpretable"]


CRIT_CX = ["c_covered", "c_iface", "c_dna", "c_contact", "interpretable_complex",
           "struct_or_contact", "interpretable_exp"]


def add_contacts(tab, gene, cx):
    for p, row in tab.items():
        c = cx.get((gene, p), {})
        row["c_covered"] = c.get("covered_any") == "1"
        row["c_iface"] = c.get("iface_any") == "1"
        row["c_dna"] = c.get("dna_any") == "1"
        row["c_contact"] = row["c_iface"] or row["c_dna"]
        row["interpretable_complex"] = row["interpretable"] or row["c_contact"]
        row["struct_or_contact"] = row["c_struct_any"] or row["c_contact"]
        row["interpretable_exp"] = ((row["c_confident"] or row["c_covered"])
                                    and row["c_struct_any"]) or row["c_contact"]


def summarize(g, unit, groups, bg, crit):
    out = []
    for c in crit:
        bk, bn = sum(r[c] for r in bg), len(bg)
        bf = bk / bn
        row = {"gene": g, "unit": unit, "criterion": c,
               "background_k": bk, "background_n": bn, "background_frac": round(bf, 4)}
        for k, rows in groups.items():
            kk, nn = sum(bool(r[c]) for r in rows), len(rows)
            lo, hi = wilson(kk, nn)
            row.update({f"{k}_k": kk, f"{k}_n": nn,
                        f"{k}_frac": round(kk / nn, 4) if nn else float("nan"),
                        f"{k}_ci95": f"{lo:.3f}-{hi:.3f}"})
        pk, pn = row["pathogenic_k"], row["pathogenic_n"]
        row["diff_vs_background"] = round(pk / pn - bf, 4)
        row["p_vs_background"] = binomtest(pk, pn, bf).pvalue
        t = [[pk, pn - pk], [row["benign_k"], row["benign_n"] - row["benign_k"]]]
        orr, pf = fisher_exact(t) if row["benign_n"] else (float("nan"), float("nan"))
        row["OR_path_vs_benign"], row["p_path_vs_benign"] = orr, pf
        try:   # 조건부 최대우도 OR의 95% CI (Fisher 정확검정과 짝)
            ci = odds_ratio(t, kind="conditional").confidence_interval(0.95)
            row["OR_ci95"] = f"{ci.low:.3g}-{ci.high:.3g}"
        except Exception:
            row["OR_ci95"] = ""
        out.append(row)
    return out


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--variants", required=True)
    ap.add_argument("--outdir", required=True)
    ap.add_argument("--contacts", help="residue_contacts.tsv (map_complex_contacts.py)")
    a = ap.parse_args()
    os.makedirs(a.outdir, exist_ok=True)
    cx, crit = {}, list(CRIT)
    if a.contacts:
        for r in csv.DictReader(open(a.contacts, encoding="utf-8"), delimiter="\t"):
            cx[(r["gene"], int(r["pos"]))] = r
        crit += CRIT_CX
    cache = json.load(open(CACHE, encoding="utf-8"))
    vars_ = list(csv.DictReader(open(a.variants, encoding="utf-8"), delimiter="\t"))
    genes = sorted({v["gene"] for v in vars_})

    feat_rows, summary = [], []
    for g in genes:
        acc = cache[g]
        tab, n_sites, domains = residue_table(g, acc, a.outdir)
        if a.contacts:
            add_contacts(tab, g, cx)
        print(f"{g} {acc}: 잔기 {len(tab)}, UniProt 부위 잔기 {n_sites}, 도메인 {[d[2] for d in domains]}")
        gv = [v for v in vars_ if v["gene"] == g]
        mism, grows = 0, []
        for v in gv:
            r = tab.get(int(v["pos"]))
            if r is None or r["aa"] != v["wt"]:
                mism += 1
                continue
            grows.append({**v, **{k: (round(x, 3) if isinstance(x, float) else x)
                                  for k, x in r.items()}})
        feat_rows += grows
        print(f"  WT 불일치·범위밖 제외: {mism}/{len(gv)}")
        bg = list(tab.values())
        rec = {k: [f for f in grows if f["class_group"] == k] for k in ("pathogenic", "benign")}
        summary += summarize(g, "record", rec, bg, crit)
        summary += summarize(g, "residue", residue_groups(grows), bg, crit)
        if a.contacts:
            # [사후, 검토 지적 반영] 실험 구조에 포함된 잔기로만 제한: 접촉 기준은 구조 밖에서
            # 정의상 0이므로, "접촉"과 "구조 영역에 있음"을 가르기 위한 분석
            cov = [f for f in grows if f["c_covered"]]
            summary += summarize(g, "residue_covered", residue_groups(cov),
                                 [r for r in bg if r["c_covered"]], crit)

    # Bonferroni: m = 잔기 단위(1차 분석) 검정 수 = 유전자 수 × 기준 수 × 비교 2.
    # residue_covered(사후)에도 같은 m을 곱해 참고값으로 둔다. 검정은 모두 양측.
    prim = [r for r in summary if r["unit"] == "residue"]
    m = len(prim) * 2
    for r in summary:
        for k in ("p_vs_background", "p_path_vs_benign"):
            v = r[k]
            r[k + "_bonf"] = (min(1.0, v * m) if r["unit"].startswith("residue") else "")  \
                if not math.isnan(v) else float("nan")
            r[k] = float(f"{v:.3g}") if not math.isnan(v) else v
            if isinstance(r[k + "_bonf"], float) and not math.isnan(r[k + "_bonf"]):
                r[k + "_bonf"] = float(f"{r[k + '_bonf']:.3g}")
        o = r["OR_path_vs_benign"]
        if isinstance(o, float) and not math.isnan(o) and not math.isinf(o):
            r["OR_path_vs_benign"] = round(o, 3)

    fp = os.path.join(a.outdir, "variant_structure_features.tsv")
    with open(fp, "w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=list(feat_rows[0].keys()), delimiter="\t")
        w.writeheader(); w.writerows(feat_rows)
    sp = os.path.join(a.outdir, "summary_by_criterion.tsv")
    with open(sp, "w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=list(summary[0].keys()), delimiter="\t")
        w.writeheader(); w.writerows(summary)
    print(f"저장: {fp} ({len(feat_rows)}행), {sp}")
    print(f"Bonferroni m = {m} (잔기 단위만)")
    for r in summary:
        print(f"{r['gene']:5} {r['unit']:7} {r['criterion']:13} 배경 {r['background_frac']:.3f} | "
              f"P {r['pathogenic_k']}/{r['pathogenic_n']}={r['pathogenic_frac']} [{r['pathogenic_ci95']}] | "
              f"B {r['benign_k']}/{r['benign_n']}={r['benign_frac']} [{r['benign_ci95']}] | "
              f"Δ배경 {r['diff_vs_background']} p {r['p_vs_background']} bonf {r['p_vs_background_bonf']} | "
              f"OR {r['OR_path_vs_benign']} [{r['OR_ci95']}] p {r['p_path_vs_benign']} bonf {r['p_path_vs_benign_bonf']}")


if __name__ == "__main__":
    main()
