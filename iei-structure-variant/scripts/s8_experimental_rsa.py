#!/usr/bin/env python3
"""2단계 사후 검증: 실험 구조에서 **상대 사슬을 떼어낸 단독 사슬**의 RSA를 계산한다.

왜: 1차 검정의 노출 층화는 AlphaFold **단량체** RSA를 썼다(설계 3절). 설계 7절 3번이 미리 적어 둔 한계는
"복합체 안에서 묻히는 잔기를 노출로 센다"는 것이다. 그래서 R6("결합면 효과는 노출 잔기에만 있다")이
정의상 산물일 수 있다. 이 스크립트는 그 한계를 직접 검정한다.

**복합체 RSA로 층화하지 않는다.** 그러면 순환이 생긴다 — 결합면 잔기는 정의상 복합체에서 덜 노출되므로
묻힘 층으로 밀려난다. 필요한 값은 **같은 실험 구조에서 상대 사슬만 제거한 단독 사슬의 RSA**다.
AF 단량체 RSA가 근사하려던 값이고, 결합면 여부와 순환하지 않는다.
복합체 RSA는 기술 통계로만 함께 계산한다(묻힘 정도의 변화를 보기 위해).

환경: micromamba `bioinfo-py` (biotite 2.0.0).
규칙: 조립체 1, 물·리간드·수소 제외, SIFTS로 UniProt 번호 — S3와 같다.
재개 안전: 항목별 결과를 `residue_rsa_by_entry.tsv`에 바로 덧붙이고 `entry_log.tsv`로 진행을 남긴다.
같은 명령을 다시 돌리면 이미 처리한 항목을 건너뛴다.
RSA = 잔기 SASA / 최대 ASA. 최대 ASA는 Tien et al. 2013 이론값(doi:10.1371/journal.pone.0080635).

사용:
    ~/micromamba/envs/bioinfo-py/bin/python scripts/s8_experimental_rsa.py \
        --sel results/2026-12-13_s2-complex-selection --outdir results/2026-12-13_s8-experimental-rsa
"""
import argparse
import csv
import gzip
import io
import json
import os
import time

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
CIF_DIR = os.path.join(ROOT, "data", "pdb_cif")
SIFTS_DIR = os.path.join(ROOT, "data", "pdb_sifts")
MAPPING = os.path.join(ROOT, "results", "2026-12-13_gene-mapping-audit", "gene_mapping.tsv")
MIN_LEN, MAX_ATOMS = 30, 400_000

# Tien et al. 2013, theoretical maximum ASA (Å²)
MAX_ASA = {
    "ALA": 129.0, "ARG": 274.0, "ASN": 195.0, "ASP": 193.0, "CYS": 167.0,
    "GLU": 223.0, "GLN": 225.0, "GLY": 104.0, "HIS": 224.0, "ILE": 197.0,
    "LEU": 201.0, "LYS": 236.0, "MET": 224.0, "PHE": 240.0, "PRO": 159.0,
    "SER": 155.0, "THR": 172.0, "TRP": 285.0, "TYR": 263.0, "VAL": 174.0,
}


def main():
    import numpy as np
    import biotite.structure as struc
    import biotite.structure.io.pdbx as pdbx

    ap = argparse.ArgumentParser()
    ap.add_argument("--sel", required=True)
    ap.add_argument("--outdir", required=True)
    a = ap.parse_args()
    os.makedirs(a.outdir, exist_ok=True)

    mp = [r for r in csv.DictReader(open(MAPPING), delimiter="\t") if r["uniprot_hgnc"]]
    g2acc = {r["hgnc_symbol"]: r["uniprot_hgnc"] for r in mp}
    acc2g = {v: k for k, v in g2acc.items()}
    meta = json.load(open(os.path.join(a.sel, "rcsb_meta.json")))["entries"]
    by_entry = {}
    for r in csv.DictReader(open(os.path.join(a.sel, "selected_entries.tsv")), delimiter="\t"):
        by_entry.setdefault(r["entry"], set()).add(r["gene"])

    # 재개 안전 (docs/analysis.md "Detached runs" 4): 항목별 결과를 바로 덧붙이고,
    # 다시 시작하면 이미 처리한 항목을 건너뛴다. 죽어도 남은 항목만 손해다.
    part = os.path.join(a.outdir, "residue_rsa_by_entry.tsv")
    logp = os.path.join(a.outdir, "entry_log.tsv")
    done = set()
    if os.path.exists(logp):
        for r in csv.DictReader(open(logp), delimiter="\t"):
            done.add(r["entry"])
        print(f"[S8] 이미 처리한 항목 {len(done)}개를 건너뛴다", flush=True)
    pf = open(part, "a", newline="")
    pw = csv.writer(pf, delimiter="\t")
    if not done:
        pw.writerow(["entry", "gene", "pos", "rsa_isolated", "rsa_complex"])
    lf = open(logp, "a", newline="")
    lw = csv.writer(lf, delimiter="\t")
    if not done:
        lw.writerow(["entry", "status", "assembly_atoms"])

    res, log = {}, []
    t0 = time.time()
    for n, (eid, genes) in enumerate(sorted(by_entry.items()), 1):
        if eid in done:
            continue
        cifp = os.path.join(CIF_DIR, f"{eid}.cif.gz")
        sp = os.path.join(SIFTS_DIR, f"{eid}.json")
        if not (os.path.exists(cifp) and os.path.getsize(cifp) and
                os.path.exists(sp) and os.path.getsize(sp)):
            log.append((eid, "no_input", 0)); continue
        try:
            sifts = json.load(open(sp)).get(eid.lower(), {}).get("UniProt", {})
            with gzip.open(cifp, "rt") as f:
                cif = pdbx.CIFFile.read(io.StringIO(f.read()))
            blk = cif.block
            sa = blk["struct_asym"]
            asym2ent = dict(zip(sa["id"].as_array(str), sa["entity_id"].as_array(str)))
            atoms = pdbx.get_assembly(cif, assembly_id=sorted(pdbx.list_assemblies(cif))[0],
                                      model=1, use_author_fields=False)
            atoms = atoms[(~atoms.hetero) & (atoms.element != "H") & (atoms.element != "D")]
            if atoms.array_length() > MAX_ATOMS:
                log.append((eid, "too_large", atoms.array_length())); continue
            ents = meta[eid]["entities"]
            unit = np.char.add(np.char.add(atoms.chain_id.astype("U8"), "_"),
                               atoms.sym_id.astype("U4"))
            units = np.unique(unit)
            uidx = np.searchsorted(units, unit)
            ugene = {}
            for u_ in units:
                en = ents.get(asym2ent.get(u_.split("_")[0], ""), {})
                ups = en.get("uniprots", [])
                if ("polypeptide" in en.get("type", "") and en.get("len", 0) >= MIN_LEN
                        and len(ups) == 1 and ups[0] in acc2g):
                    ugene[u_] = acc2g[ups[0]]
            seg = {}
            for acc, v in sifts.items():
                for m in v.get("mappings", []):
                    seg.setdefault((m["struct_asym_id"], acc), []).append(
                        (m["start"]["residue_number"], m["end"]["residue_number"], m["unp_start"]))

            def to_unp(asym, acc, rid):
                for s_, e_, u0 in seg.get((asym, acc), []):
                    if s_ <= rid <= e_:
                        return u0 + (rid - s_)
                return None

            ok = 0
            for u_, g in ugene.items():
                if g not in genes:
                    continue
                acc, asym = g2acc[g], u_.split("_")[0]
                qm = unit == u_
                q = atoms[qm]
                if q.array_length() < 50:
                    continue
                # 단독 사슬 SASA (상대 사슬 제거) 와 복합체 SASA
                try:
                    sasa_iso = struc.sasa(q, vdw_radii="Single")
                    sasa_cpx_all = struc.sasa(atoms, vdw_radii="Single")
                except Exception as ex:
                    log.append((eid, f"sasa_error:{type(ex).__name__}", 0)); continue
                sasa_cpx = sasa_cpx_all[qm]
                rid = q.res_id
                rn = q.res_name
                for r_ in np.unique(rid):
                    sel = rid == r_
                    name = rn[sel][0]
                    mx = MAX_ASA.get(name)
                    if mx is None:
                        continue
                    up = to_unp(asym, acc, int(r_))
                    if up is None:
                        continue
                    ai = float(np.nansum(sasa_iso[sel])) / mx
                    ac = float(np.nansum(sasa_cpx[sel])) / mx
                    d = res.setdefault((g, up), {"iso": [], "cpx": []})
                    d["iso"].append(ai); d["cpx"].append(ac)
                    pw.writerow([eid, g, up, round(ai, 4), round(ac, 4)])
                ok += 1
            log.append((eid, "ok" if ok else "no_gene_chain", atoms.array_length()))
        except Exception as ex:
            log.append((eid, f"error:{type(ex).__name__}:{str(ex)[:50]}", 0))
        lw.writerow(log[-1]); lf.flush(); pf.flush()
        if n % 200 == 0 or n == len(by_entry):
            st = {}
            for x in log:
                st[x[1].split(":")[0]] = st.get(x[1].split(":")[0], 0) + 1
            print(f"  {n}/{len(by_entry)} · {time.time() - t0:.0f}s · 잔기 {len(res)} · {st}", flush=True)

    pf.close(); lf.close()
    import statistics as stx
    # 집계는 항목별 중간 파일에서 다시 만든다. 재개했으면 메모리에 없는 항목도 들어간다.
    agg = {}
    for r in csv.DictReader(open(part), delimiter="\t"):
        agg.setdefault((r["gene"], int(r["pos"])), {"iso": [], "cpx": []})
        agg[(r["gene"], int(r["pos"]))]["iso"].append(float(r["rsa_isolated"]))
        agg[(r["gene"], int(r["pos"]))]["cpx"].append(float(r["rsa_complex"]))
    out = os.path.join(a.outdir, "experimental_rsa.tsv")
    with open(out, "w", newline="") as f:
        w = csv.writer(f, delimiter="\t")
        w.writerow(["gene", "uniprot", "pos", "n_obs",
                    "rsa_isolated_median", "rsa_complex_median", "rsa_drop_median"])
        for (g, up), d in sorted(agg.items()):
            mi, mc = stx.median(d["iso"]), stx.median(d["cpx"])
            w.writerow([g, g2acc.get(g, ""), up, len(d["iso"]), round(mi, 4), round(mc, 4),
                        round(mi - mc, 4)])
    st = {}
    for r in csv.DictReader(open(logp), delimiter="\t"):
        st[r["status"].split(":")[0]] = st.get(r["status"].split(":")[0], 0) + 1
    res = agg
    print(f"[S8] 항목 상태 {st}")
    print(f"[S8] 잔기 {len(res)}")
    print(f"저장: {out}")


if __name__ == "__main__":
    main()
