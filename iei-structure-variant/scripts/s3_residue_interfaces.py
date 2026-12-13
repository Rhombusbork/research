#!/usr/bin/env python3
"""2단계 S3: S2에서 고른 실험 구조에서 IEI 잔기별 결합면을 계산하고 UniProt 번호로 옮긴다.

환경: micromamba `bioinfo-py` (biotite, numpy).
규칙: iei_stage2-design.md "S2·S3 규칙" (커밋 23335d2).
  - 구조: RCSB mmCIF.gz, 번호: PDBe SIFTS mappings/uniprot_segments (label_seq_id → UniProt, 구간 안 선형)
  - 조립체 1, hetero·수소 제외, 중원자 ≤ 4.5 Å
  - iface_protein: 다른 UniProt 단백질(≥ 30 aa, UniProt 1개) / iface_na: 핵산 / iface_homo: 같은 UniProt 다른 사슬
  - 구조 영역 R: 받은 항목들 어디에든 좌표가 있는 잔기
메모리 보호(규칙 밖, 결과와 무관): 조립체 원자 수 > 400,000이면 그 항목을 건너뛰고 기록한다.

사용:
    python3 scripts/s3_residue_interfaces.py fetch  --sel results/<S2 폴더>          # 표준 라이브러리로 받기
    ~/micromamba/envs/bioinfo-py/bin/python scripts/s3_residue_interfaces.py compute \
        --sel results/<S2 폴더> --outdir results/<날짜>_s3-residue-interfaces
"""
import argparse
import csv
import gzip
import io
import json
import os
import sys
import time
import urllib.request
from concurrent.futures import ThreadPoolExecutor

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
CIF_DIR = os.path.join(ROOT, "data", "pdb_cif")
SIFTS_DIR = os.path.join(ROOT, "data", "pdb_sifts")
MAPPING = os.path.join(ROOT, "results", "2026-12-13_gene-mapping-audit", "gene_mapping.tsv")
UA = "iei-structure-study/0.1 (academic research)"
CUTOFF, MIN_LEN, MAX_ATOMS = 4.5, 30, 400_000


# ---------------- fetch (표준 라이브러리) ----------------
def get(url, path, retries=5):
    if os.path.exists(path) and os.path.getsize(path) > 0:
        return "skip"
    for a in range(retries):
        try:
            req = urllib.request.Request(url, headers={"User-Agent": UA})
            with urllib.request.urlopen(req, timeout=180) as r:
                data = r.read()
            open(path + ".part", "wb").write(data)
            os.replace(path + ".part", path)
            return "ok"
        except urllib.error.HTTPError as e:
            if e.code == 404:
                open(path, "w").write("")       # 빈 파일 = 없음 표시
                return "404"
            err = e
        except Exception as e:
            err = e
        time.sleep(2 * 2 ** a)
    return f"fail:{type(err).__name__}"


def fetch(sel):
    ids = [l.strip() for l in open(os.path.join(sel, "download_list.txt")) if l.strip()]
    os.makedirs(CIF_DIR, exist_ok=True)
    os.makedirs(SIFTS_DIR, exist_ok=True)
    t0, counts = time.time(), {}

    def one(i):
        a = get(f"https://files.rcsb.org/download/{i}.cif.gz", os.path.join(CIF_DIR, f"{i}.cif.gz"))
        b = get(f"https://www.ebi.ac.uk/pdbe/api/mappings/uniprot_segments/{i.lower()}",
                os.path.join(SIFTS_DIR, f"{i}.json"))
        return a, b
    with ThreadPoolExecutor(max_workers=6) as ex:
        for n, (a, b) in enumerate(ex.map(one, ids), 1):
            counts[("cif", a.split(":")[0])] = counts.get(("cif", a.split(":")[0]), 0) + 1
            counts[("sifts", b.split(":")[0])] = counts.get(("sifts", b.split(":")[0]), 0) + 1
            if n % 200 == 0 or n == len(ids):
                mb = sum(os.path.getsize(os.path.join(CIF_DIR, f)) for f in os.listdir(CIF_DIR)) / 1e6
                print(f"  {n}/{len(ids)} · {time.time() - t0:.0f}s · mmCIF {mb:.0f} MB · {counts}", flush=True)


# ---------------- compute (biotite) ----------------
def compute(sel, outdir, cutoff=CUTOFF):
    import numpy as np
    import biotite.structure as struc
    import biotite.structure.io.pdbx as pdbx

    os.makedirs(outdir, exist_ok=True)
    mp = [r for r in csv.DictReader(open(MAPPING), delimiter="\t") if r["uniprot_hgnc"]]
    g2acc = {r["hgnc_symbol"]: r["uniprot_hgnc"] for r in mp}
    acc2g = {v: k for k, v in g2acc.items()}
    meta = json.load(open(os.path.join(sel, "rcsb_meta.json")))["entries"]
    by_entry = {}
    for r in csv.DictReader(open(os.path.join(sel, "selected_entries.tsv")), delimiter="\t"):
        by_entry.setdefault(r["entry"], set()).add(r["gene"])

    res = {}          # (gene, unp) → dict
    log = []

    def bump(g, u, key, eid):
        d = res.setdefault((g, u), {"covered": set(), "iface_protein": set(), "iface_na": set(),
                                    "iface_homo": set(), "partners": set()})
        d[key].add(eid)
        return d
    t0 = time.time()
    for n, (eid, genes) in enumerate(sorted(by_entry.items()), 1):
        cifp = os.path.join(CIF_DIR, f"{eid}.cif.gz")
        sp = os.path.join(SIFTS_DIR, f"{eid}.json")
        if not os.path.exists(cifp) or os.path.getsize(cifp) == 0:
            log.append((eid, "no_cif", 0)); continue
        if not os.path.exists(sp) or os.path.getsize(sp) == 0:
            log.append((eid, "no_sifts", 0)); continue
        try:
            sifts = json.load(open(sp)).get(eid.lower(), {}).get("UniProt", {})
            with gzip.open(cifp, "rt") as f:
                cif = pdbx.CIFFile.read(io.StringIO(f.read()))
            blk = cif.block
            sa = blk["struct_asym"]
            asym2ent = dict(zip(sa["id"].as_array(str), sa["entity_id"].as_array(str)))
            atoms = pdbx.get_assembly(cif, assembly_id=pdbx.list_assemblies(cif) and
                                      sorted(pdbx.list_assemblies(cif))[0],
                                      model=1, use_author_fields=False)
            atoms = atoms[(~atoms.hetero) & (atoms.element != "H") & (atoms.element != "D")]
            if atoms.array_length() > MAX_ATOMS:
                log.append((eid, "too_large", atoms.array_length())); continue
            ents = meta[eid]["entities"]
            unit = np.char.add(np.char.add(atoms.chain_id.astype("U8"), "_"), atoms.sym_id.astype("U4"))
            units = np.unique(unit)
            uidx = np.searchsorted(units, unit)      # 원자 → units 인덱스 (벡터화용)
            role, ugene = {}, {}
            for u_ in units:
                asym = u_.split("_")[0]
                en = ents.get(asym2ent.get(asym, ""), {})
                ups = en.get("uniprots", [])
                if "nucleotide" in en.get("type", ""):
                    role[u_] = "NA"
                elif "polypeptide" in en.get("type", "") and en.get("len", 0) >= MIN_LEN and len(ups) == 1:
                    role[u_] = ups[0]
                    if ups[0] in acc2g:
                        ugene[u_] = acc2g[ups[0]]
            rl = [role.get(u_) for u_ in units]
            # SIFTS 구간: (struct_asym, acc) → [(s, e, unp_start)]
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
            n_g = 0
            for u_, g in ugene.items():
                if g not in genes:
                    continue
                acc = g2acc[g]
                asym = u_.split("_")[0]
                qm = unit == u_
                q = atoms[qm]
                rids = np.unique(q.res_id)
                umap = {int(r): to_unp(asym, acc, int(r)) for r in rids}
                if not any(v is not None for v in umap.values()):
                    continue
                n_g += 1
                for r, up in umap.items():
                    if up is not None:
                        bump(g, up, "covered", eid)
                for key, pm in (
                        ("iface_protein", np.array([r_ not in (None, "NA", acc) for r_ in rl])[uidx]),
                        ("iface_na", np.array([r_ == "NA" for r_ in rl])[uidx]),
                        ("iface_homo", np.array([r_ == acc for r_ in rl])[uidx] & ~qm)):
                    if not pm.any():
                        continue
                    part = atoms[pm]
                    cl = struc.CellList(part, cell_size=cutoff)
                    nb = cl.get_atoms(q.coord, radius=cutoff)
                    hit = (nb >= 0).any(axis=1)
                    if key == "iface_protein":
                        pidx = np.flatnonzero(pm)
                        pu = {rl[k] for k in np.unique(uidx[pidx[np.unique(nb[nb >= 0])]])}
                    for r in np.unique(q.res_id[hit]):
                        up = umap.get(int(r))
                        if up is not None:
                            d = bump(g, up, key, eid)
                            if key == "iface_protein":
                                d["partners"] |= {acc2g.get(p_, p_) for p_ in pu}
            log.append((eid, "ok" if n_g else "no_gene_chain_mapped", atoms.array_length()))
        except Exception as e:
            log.append((eid, f"error:{type(e).__name__}:{str(e)[:60]}", 0))
        if n % 200 == 0 or n == len(by_entry):
            st = {}
            for x in log:
                st[x[1].split(":")[0]] = st.get(x[1].split(":")[0], 0) + 1
            print(f"  {n}/{len(by_entry)} · {time.time() - t0:.0f}s · {st}", flush=True)

    out = os.path.join(outdir, "residue_interfaces.tsv")
    with open(out, "w", newline="") as f:
        w = csv.writer(f, delimiter="\t")
        w.writerow(["gene", "uniprot", "pos", "n_entries_covered", "iface_protein", "iface_na", "iface_homo",
                    "n_entries_iface_protein", "n_entries_iface_na", "protein_partners"])
        for (g, u), d in sorted(res.items()):
            w.writerow([g, g2acc[g], u, len(d["covered"]), int(bool(d["iface_protein"])), int(bool(d["iface_na"])),
                        int(bool(d["iface_homo"])), len(d["iface_protein"]), len(d["iface_na"]),
                        ",".join(sorted(d["partners"]))])
    with open(os.path.join(outdir, "entry_log.tsv"), "w", newline="") as f:
        w = csv.writer(f, delimiter="\t")
        w.writerow(["entry", "status", "assembly_atoms"])
        w.writerows(log)
    st = {}
    for x in log:
        st[x[1].split(":")[0]] = st.get(x[1].split(":")[0], 0) + 1
    genes_cov = {g for (g, u) in res}
    gi = {g for (g, u), d in res.items() if d["iface_protein"] or d["iface_na"]}
    n_if = sum(1 for d in res.values() if d["iface_protein"] or d["iface_na"])
    print(f"[S3] 항목 상태 {st}")
    print(f"[S3] 구조 영역 잔기 {len(res)} ({len(genes_cov)} 유전자) · 1차 결합면 잔기 {n_if} ({len(gi)} 유전자) · "
          f"단백질 {sum(1 for d in res.values() if d['iface_protein'])} · 핵산 "
          f"{sum(1 for d in res.values() if d['iface_na'])} · 동종 {sum(1 for d in res.values() if d['iface_homo'])}")
    print(f"[S3] 접촉 문턱 {cutoff} Å")
    print(f"저장: {out}")


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("cmd", choices=["fetch", "compute"])
    ap.add_argument("--sel", required=True)
    ap.add_argument("--outdir")
    ap.add_argument("--cutoff", type=float, default=CUTOFF,
                    help="접촉 문턱 Å. 1차는 4.5 (설계 고정). 민감도 S-a에서 4.0/5.0을 쓴다")
    a = ap.parse_args()
    fetch(a.sel) if a.cmd == "fetch" else compute(a.sel, a.outdir, a.cutoff)
