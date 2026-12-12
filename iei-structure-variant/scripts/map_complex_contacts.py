#!/usr/bin/env python3
"""마우스 RAG 복합체 실험 구조에서 잔기별 결합면·DNA 접촉을 계산하고 인간 번호로 옮긴다.

환경: micromamba `bioinfo-py` (biotite, biopython).
입력: fetch_rag_complexes.py 산출물 (data/complexes/*.cif.gz, <outdir>/complex_entities.json,
      <outdir>/rag_sequences.fasta)

정의 (결과를 보기 전에 고정, 2026-12-12)
- 접촉: 중원자 간 거리 <= 4.5 Å. 물·이온·리간드(hetero)는 뺀다.
- iface : 자기 사슬이 아닌 RAG1 또는 RAG2 사슬(UniProt P15919/P21784)과 접촉.
          RAG1–RAG2 이종 결합면과 RAG1–RAG1, RAG2–RAG2 동종 결합면을 모두 포함한다.
- dna   : DNA 사슬과 접촉.
- hmgb1 : HMGB1과 접촉. 기록만 하고 규칙에는 쓰지 않는다.
- COVERAGE_ONLY 상태(2V88 PHD, 사후 추가)는 covered만 기록하고 접촉은 계산하지 않는다
  (결정 격자 안 사본끼리의 접촉이 결합면으로 잘못 잡히는 것을 피한다).
- 상태별로 계산하고, 사슬 사본(A/C, B/D) 중 하나라도 접촉하면 그 상태에서 접촉으로 본다.
- 구조 단위 선택: 비대칭 단위와 각 생물학적 조립체 중 RAG 사슬 단위가 가장 많은 것(동률이면 앞의 것).
  1RMD는 비대칭 단위에 사슬이 하나라 이량체가 조립체에만 있고, 5ZE0은 저자 조립체가
  RAG1₂RAG2₂를 절반씩 나누어 비대칭 단위에만 사량체 전체가 있다. (사슬 구성을 보고 정함,
  접촉 결과와 무관.) 사슬 단위 = auth chain_id + 대칭 사본 sym_id.
- 구조 잔기 → 마우스 UniProt 번호: 사슬마다 관측 서열을 UniProt 서열에 국소 정렬
  (저자 번호가 UniProt와 다를 수 있다: 1RMD는 구축체 번호).
- 마우스 → 인간 번호: UniProt 마우스·인간 서열의 전역 정렬.
  정렬 공통 설정은 BLOSUM62, gap open -10, extend -0.5. 정렬되지 않은 잔기는 옮기지 않는다.

사용:
    ~/micromamba/envs/bioinfo-py/bin/python scripts/map_complex_contacts.py \
        --outdir results/<날짜>_<주제>
"""
import argparse
import csv
import gzip
import io
import json
import os

import numpy as np
import biotite.structure as struc
import biotite.structure.io.pdbx as pdbx
from Bio import Align
from Bio.Align import substitution_matrices
from Bio.SeqUtils import seq1

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
CX_DIR = os.path.join(ROOT, "data", "complexes")
CUTOFF = 4.5
MOUSE = {"P15919": "RAG1", "P21784": "RAG2"}
HMGB1 = {"P09429", "P63158"}
COVERAGE_ONLY = {"PHD"}


def read_fasta(path):
    out, name = {}, None
    for l in open(path):
        l = l.strip()
        if l.startswith(">"):
            name = l[1:].split("|")[0]
            out[name] = ""
        elif name:
            out[name] += l
    return out


def aligner(mode):
    al = Align.PairwiseAligner()
    al.mode = mode
    al.substitution_matrix = substitution_matrices.load("BLOSUM62")
    al.open_gap_score, al.extend_gap_score = -10, -0.5
    return al


def chain_to_uniprot(res_ids, res_names, useq):
    """구조 사슬 잔기 번호 → UniProt 번호. 반환 (map, 동일 잔기 수)."""
    cseq = "".join(seq1(n) for n in res_names)
    aln = aligner("local").align(cseq, useq)[0]
    out, ident = {}, 0
    for (cs, ce), (us, ue) in zip(*aln.aligned):
        for k in range(ce - cs):
            out[int(res_ids[cs + k])] = us + k + 1
            ident += cseq[cs + k] == useq[us + k]
    return out, ident


def mouse_to_human(mseq, hseq):
    al = Align.PairwiseAligner()
    al.mode = "global"
    al.substitution_matrix = substitution_matrices.load("BLOSUM62")
    al.open_gap_score, al.extend_gap_score = -10, -0.5
    aln = al.align(mseq, hseq)[0]
    m2h = {}
    for (ms, me), (hs, he) in zip(*aln.aligned):
        for k in range(me - ms):
            m2h[ms + k + 1] = hs + k + 1          # 1-based
    ident = sum(mseq[m - 1] == hseq[h - 1] for m, h in m2h.items())
    return m2h, ident, len(m2h)


def load(pid, rag_chain_ids):
    """반환 (원자 배열, 고른 단위 이름)."""
    with gzip.open(os.path.join(CX_DIR, f"{pid}.cif.gz"), "rt") as f:
        cif = pdbx.CIFFile.read(io.StringIO(f.read()))
    cands = []
    au = pdbx.get_structure(cif, model=1, use_author_fields=True)
    au.add_annotation("sym_id", dtype=int)
    cands.append(("AU", au))
    for k in pdbx.list_assemblies(cif):
        cands.append((f"assembly_{k}",
                      pdbx.get_assembly(cif, assembly_id=k, model=1, use_author_fields=True)))
    best, best_n = None, -1
    for name, a in cands:
        a = a[(~a.hetero) & (a.element != "H") & (a.element != "D")]
        a.add_annotation("unit", dtype="U12")
        a.unit = np.char.add(np.char.add(a.chain_id.astype("U8"), "_"), a.sym_id.astype("U3"))
        n = len({u for u, c in zip(a.unit, a.chain_id) if c in rag_chain_ids})
        if n > best_n:
            best, best_n = (a, name), n
    return best


def contacts(atoms, query_mask, partner_mask):
    """query 원자 중 partner 원자와 CUTOFF 이내인 원자의 (chain, res_id) 집합."""
    if not partner_mask.any():
        return set()
    part = atoms[partner_mask]
    cl = struc.CellList(part, cell_size=CUTOFF)
    q = atoms[query_mask]
    idx = cl.get_atoms(q.coord, radius=CUTOFF)
    hit = (idx >= 0).any(axis=1)
    return set(zip(q.unit[hit], q.res_id[hit].tolist()))


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--outdir", required=True)
    a = ap.parse_args()
    meta = json.load(open(os.path.join(a.outdir, "complex_entities.json")))
    seqs = read_fasta(os.path.join(a.outdir, "rag_sequences.fasta"))

    maps = {}
    for g in ("RAG1", "RAG2"):
        m2h, ident, n = mouse_to_human(seqs[f"mouse_{g}"], seqs[f"human_{g}"])
        maps[g] = m2h
        print(f"정렬 {g}: 마우스 {len(seqs['mouse_' + g])} / 인간 {len(seqs['human_' + g])} aa, "
              f"정렬 잔기 {n}, 동일 {ident} ({ident / n:.3f})")

    # flags[(gene, human_pos)][state] = {"covered","iface","dna","hmgb1"}
    flags = {}
    states = []
    for pid, info in meta["structures"].items():
        st = info["state"]
        states.append(st)
        role = {}
        for e in info["entities"]:
            for ch in e["auth_asym_ids"] or []:
                ups = set(e["uniprot_ids"] or [])
                if ups & set(MOUSE):
                    role[ch] = MOUSE[next(iter(ups & set(MOUSE)))]
                elif ups & HMGB1:
                    role[ch] = "HMGB1"
                elif "polydeoxyribonucleotide" in e["type"]:
                    role[ch] = "DNA"
                else:
                    role[ch] = "other"
        atoms, unit_name = load(pid, {c for c, r in role.items() if r in ("RAG1", "RAG2")})
        urole = {str(u): role.get(str(u).split("_")[0], "other") for u in np.unique(atoms.unit)}
        rag_chains = [u for u, r in urole.items() if r in ("RAG1", "RAG2")]
        chain_arr = atoms.unit
        is_rag = np.isin(chain_arr, rag_chains)
        is_dna = np.isin(chain_arr, [u for u, r in urole.items() if r == "DNA"])
        is_hm = np.isin(chain_arr, [u for u, r in urole.items() if r == "HMGB1"])
        if is_hm.any():   # HMGB1 접촉 0의 확인용: 최소 거리
            from scipy.spatial import cKDTree
            hm = atoms.coord[is_hm]
            d_rag = cKDTree(atoms.coord[is_rag]).query(hm)[0].min()
            d_dna = cKDTree(atoms.coord[is_dna]).query(hm)[0].min() if is_dna.any() else float("nan")
            print(f"  {pid}: HMGB1 최소 거리 → RAG {d_rag:.2f} Å, DNA {d_dna:.2f} Å")

        mism = tot = 0
        sets = {"iface": set(), "dna": set(), "hmgb1": set()}
        for ch in (rag_chains if st not in COVERAGE_ONLY else []):
            qm = chain_arr == ch
            sets["iface"] |= contacts(atoms, qm, is_rag & ~qm)
            sets["dna"] |= contacts(atoms, qm, is_dna)
            sets["hmgb1"] |= contacts(atoms, qm, is_hm)
        n_cnt = {k: 0 for k in sets}
        for ch in rag_chains:
            g = urole[ch]
            mseq = seqs[f"mouse_{g}"]
            sub = atoms[chain_arr == ch]
            rid, rnm = struc.get_residues(sub)
            c2u, ident = chain_to_uniprot(rid, rnm, mseq)
            tot += len(rid)
            mism += len(rid) - ident          # 정렬 안 된 잔기 + 정렬됐지만 다른 잔기
            for r in rid.tolist():
                u = c2u.get(r)
                h = maps[g].get(u) if u else None
                if h is None:
                    continue
                d = flags.setdefault((g, h), {}).setdefault(
                    st, {"covered": 0, "iface": 0, "dna": 0, "hmgb1": 0})
                d["covered"] = 1
                for k in sets:
                    if (ch, r) in sets[k]:
                        d[k] = 1
        for (g, h), dd in flags.items():
            if st in dd:
                for k in sets:
                    n_cnt[k] += dd[st][k]
        print(f"{pid} {st} [{unit_name}]: 사슬단위 {urole}, RAG 잔기 {tot}, 정렬 후 마우스 UniProt와 불일치 {mism}, "
              f"인간 잔기 접촉 수 {n_cnt}")

    rows = []
    for g, L in (("RAG1", len(seqs["human_RAG1"])), ("RAG2", len(seqs["human_RAG2"]))):
        for h in range(1, L + 1):
            dd = flags.get((g, h), {})
            row = {"gene": g, "pos": h, "aa": seqs[f"human_{g}"][h - 1]}
            for st in states:
                s = dd.get(st, {"covered": 0, "iface": 0, "dna": 0, "hmgb1": 0})
                for k in ("covered", "iface", "dna", "hmgb1"):
                    row[f"{k}_{st}"] = s[k]
            for k in ("covered", "iface", "dna", "hmgb1"):
                row[f"{k}_any"] = int(any(row[f"{k}_{st}"] for st in states))
            rows.append(row)
    out = os.path.join(a.outdir, "residue_contacts.tsv")
    with open(out, "w", newline="") as f:
        w = csv.DictWriter(f, fieldnames=list(rows[0].keys()), delimiter="\t")
        w.writeheader(); w.writerows(rows)
    for g in ("RAG1", "RAG2"):
        gr = [r for r in rows if r["gene"] == g]
        print(f"{g}: 인간 잔기 {len(gr)}, 실험구조 포함 {sum(r['covered_any'] for r in gr)}, "
              f"결합면 {sum(r['iface_any'] for r in gr)}, DNA {sum(r['dna_any'] for r in gr)}, "
              f"HMGB1 {sum(r['hmgb1_any'] for r in gr)}")
    print(f"저장: {out}")


if __name__ == "__main__":
    main()
