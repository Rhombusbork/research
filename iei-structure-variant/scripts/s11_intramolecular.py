#!/usr/bin/env python3
"""S11 (사후): 분자 내 도메인–도메인 결합면과 병원성 미스센스.

규칙: results/2026-12-14_s11-intramolecular/RULES.md (실행 전 고정).

    domains  UniProt Domain 특징(ft_domain) 받기 → uniprot_domains.tsv
    compute  S3과 같은 항목·조립체·사슬 복사본에서 같은 사슬 안 접촉 → intra_contacts.tsv
             (iface_dd: 다른 Domain 잔기와 ≤ 4.5 Å, iface_far: 번호 간격 ≥ 20 잔기와 ≤ 4.5 Å)
    test     S5 analysis_residues 에 붙여 T1~T5 (CMH, 층 = 유전자 × 노출도, 유전자 부트스트랩)

환경: micromamba `bioinfo-py` (compute 는 biotite, 원자료 data/pdb_cif·pdb_sifts 는 git 제외라 로컬에서 돈다).
"""
import argparse
import csv
import gzip
import io
import json
import os
import re
import sys
import time
import urllib.parse
import urllib.request

import numpy as np
import pandas as pd

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from s3_residue_interfaces import CIF_DIR, CUTOFF, MAPPING, MAX_ATOMS, MIN_LEN, SIFTS_DIR, UA  # noqa: E402

SEQ_GAP = 20
DOM_RE = re.compile(r"DOMAIN\s+(\d+)\.\.(\d+);\s*/note=\"([^\"]*)\"")


# ---------------- domains ----------------
def cmd_domains(a):
    accs = sorted(pd.read_csv(a.s5_residues, sep="\t", usecols=["uniprot"]).uniprot.unique())
    rows = []
    for k in range(0, len(accs), 100):
        q = " OR ".join(f"accession:{x}" for x in accs[k:k + 100])
        url = ("https://rest.uniprot.org/uniprotkb/search?" +
               urllib.parse.urlencode({"query": q, "fields": "accession,ft_domain",
                                       "format": "tsv", "size": 500}))
        req = urllib.request.Request(url, headers={"User-Agent": UA})
        with urllib.request.urlopen(req, timeout=120) as r:
            txt = r.read().decode()
        for line in txt.splitlines()[1:]:
            acc, _, ft = line.partition("\t")
            hits = DOM_RE.findall(ft)
            for s, e, note in hits:
                rows.append({"uniprot": acc, "start": int(s), "end": int(e), "name": note})
            if not hits:
                rows.append({"uniprot": acc, "start": "", "end": "", "name": ""})
    out = os.path.join(a.outdir, "uniprot_domains.tsv")
    pd.DataFrame(rows).to_csv(out, sep="\t", index=False)
    d = pd.DataFrame(rows)
    nd = d[d.start != ""].groupby("uniprot").size()
    got = d.uniprot.nunique()
    print(f"[S11] UniProt 조회 {got}/{len(accs)} · Domain 1개 이상 {len(nd)} · 2개 이상 {(nd >= 2).sum()} "
          f"· Domain 특징 {int((d.start != '').sum())} ({time.strftime('%Y-%m-%d %H:%M:%S %z')})")
    assert got == len(accs), f"조회 안 된 접근번호 {len(accs) - got}"


def domain_lut(dom, acc, n):
    """위치 → Domain 번호(-1 = 없음). 겹치면 가장 짧은 Domain."""
    lut = np.full(n + 1, -1, dtype=np.int64)
    best = np.full(n + 1, np.iinfo(np.int64).max)
    for k, (s, e) in enumerate(dom.get(acc, [])):
        s, e = max(1, s), min(n, e)
        if s > e:
            continue
        ln = e - s + 1
        sl = slice(s, e + 1)
        upd = ln < best[sl]
        lut[sl][upd] = k
        best[sl][upd] = ln
    return lut


# ---------------- compute ----------------
def cmd_compute(a):
    import biotite.structure as struc
    import biotite.structure.io.pdbx as pdbx

    dd = pd.read_csv(os.path.join(a.outdir, "uniprot_domains.tsv"), sep="\t").dropna(subset=["start"])
    dom = {}
    for r in dd.itertuples():
        dom.setdefault(r.uniprot, []).append((int(r.start), int(r.end)))
    mp = [r for r in csv.DictReader(open(MAPPING), delimiter="\t") if r["uniprot_hgnc"]]
    g2acc = {r["hgnc_symbol"]: r["uniprot_hgnc"] for r in mp}
    acc2g = {v: k for k, v in g2acc.items()}
    meta = json.load(open(os.path.join(a.sel, "rcsb_meta.json")))["entries"]
    by_entry = {}
    for r in csv.DictReader(open(os.path.join(a.sel, "selected_entries.tsv")), delimiter="\t"):
        by_entry.setdefault(r["entry"], set()).add(r["gene"])

    flags = {}            # (gene, pos) → {"dd": set(entries), "far": set(entries)}
    log, t0 = [], time.time()
    for n, (eid, genes) in enumerate(sorted(by_entry.items()), 1):
        cifp = os.path.join(CIF_DIR, f"{eid}.cif.gz")
        sp = os.path.join(SIFTS_DIR, f"{eid}.json")
        if not os.path.exists(cifp) or os.path.getsize(cifp) == 0 or \
                not os.path.exists(sp) or os.path.getsize(sp) == 0:
            log.append((eid, "no_input", 0)); continue
        try:
            sifts = json.load(open(sp)).get(eid.lower(), {}).get("UniProt", {})
            with gzip.open(cifp, "rt") as f:
                cif = pdbx.CIFFile.read(io.StringIO(f.read()))
            sa = cif.block["struct_asym"]
            asym2ent = dict(zip(sa["id"].as_array(str), sa["entity_id"].as_array(str)))
            atoms = pdbx.get_assembly(cif, assembly_id=pdbx.list_assemblies(cif) and
                                      sorted(pdbx.list_assemblies(cif))[0],
                                      model=1, use_author_fields=False)
            atoms = atoms[(~atoms.hetero) & (atoms.element != "H") & (atoms.element != "D")]
            if atoms.array_length() > MAX_ATOMS:
                log.append((eid, "too_large", atoms.array_length())); continue
            ents = meta[eid]["entities"]
            unit = np.char.add(np.char.add(atoms.chain_id.astype("U8"), "_"), atoms.sym_id.astype("U4"))
            n_g = 0
            for u_ in np.unique(unit):
                asym = u_.split("_")[0]
                en = ents.get(asym2ent.get(asym, ""), {})
                ups = en.get("uniprots", [])
                if not ("polypeptide" in en.get("type", "") and en.get("len", 0) >= MIN_LEN and len(ups) == 1):
                    continue
                g = acc2g.get(ups[0])
                if g is None or g not in genes:
                    continue
                acc = g2acc[g]
                q = atoms[unit == u_]
                segs = [(m["start"]["residue_number"], m["end"]["residue_number"], m["unp_start"])
                        for m in sifts.get(acc, {}).get("mappings", []) if m["struct_asym_id"] == asym]
                if not segs:
                    continue
                rmax = int(q.res_id.max())
                rlut = np.full(rmax + 1, -1, dtype=np.int64)       # label_seq_id → UniProt 위치
                for s_, e_, u0 in segs:
                    s_, e_ = max(s_, 0), min(e_, rmax)
                    if s_ <= e_:
                        rlut[s_:e_ + 1] = u0 + np.arange(e_ - s_ + 1)
                ua = rlut[np.clip(q.res_id, 0, rmax)]
                ua[q.res_id < 0] = -1
                if (ua > 0).sum() == 0:
                    continue
                n_g += 1
                cl = struc.CellList(q, cell_size=a.cutoff)
                nb = cl.get_atoms(q.coord, radius=a.cutoff)
                ii, kk = np.nonzero(nb >= 0)
                jj = nb[ii, kk]
                ui, uj = ua[ii], ua[jj]
                ok = (ui > 0) & (uj > 0)
                ui, uj = ui[ok], uj[ok]
                far = np.unique(ui[np.abs(ui - uj) >= SEQ_GAP])
                lut = domain_lut(dom, acc, int(max(ui.max(initial=0), uj.max(initial=0))))
                di, dj = lut[ui], lut[uj]
                ddr = np.unique(ui[(di >= 0) & (dj >= 0) & (di != dj)])
                for p in far:
                    flags.setdefault((g, int(p)), {"dd": set(), "far": set()})["far"].add(eid)
                for p in ddr:
                    flags.setdefault((g, int(p)), {"dd": set(), "far": set()})["dd"].add(eid)
            log.append((eid, "ok" if n_g else "no_gene_chain_mapped", atoms.array_length()))
        except Exception as e:
            log.append((eid, f"error:{type(e).__name__}:{str(e)[:60]}", 0))
        if n % 200 == 0 or n == len(by_entry):
            st = {}
            for x in log:
                st[x[1].split(":")[0]] = st.get(x[1].split(":")[0], 0) + 1
            print(f"  {n}/{len(by_entry)} · {time.time() - t0:.0f}s · {st}", flush=True)

    out = os.path.join(a.outdir, "intra_contacts.tsv")
    with open(out, "w", newline="") as f:
        w = csv.writer(f, delimiter="\t")
        w.writerow(["gene", "uniprot", "pos", "iface_dd", "iface_far", "n_entries_dd"])
        for (g, p), v in sorted(flags.items()):
            w.writerow([g, g2acc[g], p, int(bool(v["dd"])), int(bool(v["far"])), len(v["dd"])])
    with open(os.path.join(a.outdir, "entry_log.tsv"), "w", newline="") as f:
        w = csv.writer(f, delimiter="\t")
        w.writerow(["entry", "status", "assembly_atoms"])
        w.writerows(log)
    print(f"[S11] 잔기 {len(flags)} · iface_dd {sum(1 for v in flags.values() if v['dd'])} · "
          f"iface_far {sum(1 for v in flags.values() if v['far'])} · {time.time() - t0:.0f}s → {out}")


# ---------------- test ----------------
def cmd_test(a):
    from s5_primary_test import cmh, fmt, strata_tables
    from s7_close import SEED, gene_boot, pct
    lines, out = [], {}

    def note(label, value, extra=""):
        s = f"{label}: {value}" + (f"  ({extra})" if extra else "")
        print(s, flush=True); lines.append(s)

    d = pd.read_csv(a.s5_residues, sep="\t")
    ic = pd.read_csv(os.path.join(a.outdir, "intra_contacts.tsv"), sep="\t")
    d = d.merge(ic[["gene", "uniprot", "pos", "iface_dd", "iface_far"]],
                on=["gene", "uniprot", "pos"], how="left")
    d[["iface_dd", "iface_far"]] = d[["iface_dd", "iface_far"]].fillna(0).astype(int)
    dom = pd.read_csv(os.path.join(a.outdir, "uniprot_domains.tsv"), sep="\t").dropna(subset=["start"])
    nd = dom.groupby("uniprot").size()
    g2 = set(nd[nd >= 2].index)
    note("모집단 (S5 R ∩ RSA)", len(d), f"{d.gene.nunique()} 유전자")
    note("  Domain ≥ 2 유전자", d[d.uniprot.isin(g2)].gene.nunique(),
         f"잔기 {int(d.uniprot.isin(g2).sum())}")
    note("  iface_dd", int(d.iface_dd.sum()),
         f"{d.loc[d.iface_dd == 1, 'gene'].nunique()} 유전자 · 1차 결합면과 겹침 "
         f"{int(((d.iface_dd == 1) & (d.iface == 1)).sum())} · 병원성 {int(d.loc[d.iface_dd == 1, 'is_path'].sum())}")
    note("  iface_far", int(d.iface_far.sum()),
         f"묻힘 잔기 중 {d.loc[d.exposed == 0, 'iface_far'].mean():.3f}, 노출 잔기 중 "
         f"{d.loc[d.exposed == 1, 'iface_far'].mean():.3f}")

    def run(dd, key, label, y="is_path", i="iface"):
        t = strata_tables(dd, y, i=i)
        t.to_csv(os.path.join(a.outdir, f"strata_{key}.tsv"), sep="\t", index=False)
        try:
            r = cmh(t)
        except ValueError as ex:
            out[key] = {"error": str(ex)}
            note(label, f"계산 불가 ({ex})"); return
        or_all, _, ng = gene_boot(t, np.random.default_rng(SEED))
        lo, hi, nb = pct(or_all)
        fin = or_all[np.isfinite(or_all)]
        r["gene_bootstrap"] = {"n_boot": nb, "n_genes": ng, "ci_low": lo, "ci_high": hi,
                               "p_le_1": float((fin <= 1).mean())}
        out[key] = r
        b = r["gene_bootstrap"]
        note(label, fmt("", r).lstrip(": ") +
             f" · 부트스트랩 [{b['ci_low']:.3f}-{b['ci_high']:.3f}] OR≤1 {b['p_le_1']:.4f}")

    bg = d[d.iface == 0]
    run(bg, "t1_dd", "[T1 주] 도메인 결합면 vs 그 밖 (1차 결합면 제외)", i="iface_dd")
    d2 = d.assign(iface2=((d.iface == 1) | (d.iface_dd == 1)).astype(int))
    run(d2, "t2_h1_union", "[T2] H1, I′ = iface ∪ iface_dd", i="iface2")
    run(d[~((d.iface == 0) & (d.iface_dd == 1))], "t3_h1_clean_bg", "[T3] H1, 배경에서 iface_dd 제외")
    for mech in ("GOF", "LOF"):
        sub = bg[(bg.is_path == 0) | (bg.mech == mech)]
        note(f"  T4 {mech} 병원성 (1차 결합면 밖)", int((sub.mech == mech).sum()),
             f"그중 iface_dd {int(((sub.mech == mech) & (sub.iface_dd == 1)).sum())}")
        run(sub, f"t4_{mech}", f"[T4 탐색] {mech} 도메인 결합면", i="iface_dd")
    run(bg, "t5_far", "[T5 민감도] 번호 간격 ≥ 20 접촉 vs 그 밖 (1차 결합면 제외)", i="iface_far")
    run(d, "h1_check", "[검사] H1 재현 (1.391이어야 한다)")

    json.dump(out, open(os.path.join(a.outdir, "s11_results.json"), "w"), ensure_ascii=False, indent=1)
    open(os.path.join(a.outdir, "s11_run_log.txt"), "w").write("\n".join(lines) + "\n")


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("cmd", choices=["domains", "compute", "test"])
    ap.add_argument("--outdir", required=True)
    ap.add_argument("--s5-residues", default="results/2026-12-13_s5-primary/analysis_residues.tsv")
    ap.add_argument("--sel", default="results/2026-12-13_s2-complex-selection")
    ap.add_argument("--cutoff", type=float, default=CUTOFF)
    a = ap.parse_args()
    os.makedirs(a.outdir, exist_ok=True)
    {"domains": cmd_domains, "compute": cmd_compute, "test": cmd_test}[a.cmd](a)


if __name__ == "__main__":
    main()
