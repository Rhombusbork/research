#!/usr/bin/env python3
"""2단계 S4: AlphaFold 단량체 구조에서 잔기별 RSA·pLDDT를 계산한다.

환경: micromamba `bioinfo-py` (biopython, freesasa).
규칙: iei_stage2-design.md 3절 "노출도" — AlphaFold 단량체 RSA, 기준 0.25로 묻힘/노출을 나눈다.

구조 특징 계산은 1단계 `map_variants_structure.py`의 함수를 그대로 가져와 쓴다
(`residues`, `sasa_rel`, STRUCT_DIR, RSA_BURIED). 같은 정의를 두 번 적지 않기 위해서다.

유전자 이름: 구조 파일명은 IUIS 기호다(ADAR1, POLE1 등). S1·S3는 HGNC 기호를 쓰므로
접근번호(UniProt)로 gene_mapping.tsv를 찾아 **HGNC 기호로 바꿔** 내보낸다. 그러지 않으면
ADAR·POLE·SKIC2·STING1·SKIC3가 결합에서 조용히 빠진다.

검사 (결과와 함께 기록한다)
  - AF 모델 잔기의 아미노산이 UniProt 정준 서열과 같은지 (번호 밀림·다른 아이소폼 탐지)
  - 정준 서열 길이에 대한 모델 coverage (단편 모델은 덮은 부분만 쓴다)

제외 규칙 (2026-12-13, H1 결과를 보기 전에 정함)
  모델 잔기의 아미노산이 제 위치의 정준 서열과 일치하는 비율 < 0.95인 유전자는 **통째로 뺀다.**
  일치하는 잔기만 남기면 우연히 맞은 잔기(1/20)가 섞인다. 문턱 0.95는 S1의 전사체 오프셋
  규칙과 같은 값을 쓴 것이다. 단편 모델(일치율은 높고 coverage만 낮음)은 덮은 부분을 쓴다.

사용:
    ~/micromamba/envs/bioinfo-py/bin/python scripts/s4_monomer_rsa.py \
        --fasta results/2026-12-13_s1-clinvar-panel/uniprot_canonical.fasta \
        --outdir results/2026-12-13_s4-monomer-rsa
"""
import argparse
import csv
import os
import sys
import time

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from Bio.SeqUtils import seq1                                    # noqa: E402
from map_variants_structure import RSA_BURIED, STRUCT_DIR, residues, sasa_rel   # noqa: E402

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
MAPPING = os.path.join(ROOT, "results", "2026-12-13_gene-mapping-audit", "gene_mapping.tsv")
AA_MATCH_MIN = 0.95


def read_fasta(path):
    """acc → 서열"""
    seqs, acc, buf = {}, None, []
    for line in open(path, encoding="utf-8"):
        if line.startswith(">"):
            if acc:
                seqs[acc] = "".join(buf)
            acc, buf = line.split("|")[1], []
        else:
            buf.append(line.strip())
    if acc:
        seqs[acc] = "".join(buf)
    return seqs


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--fasta", required=True, help="UniProt 정준 서열 (S1 산출)")
    ap.add_argument("--outdir", required=True)
    a = ap.parse_args()
    os.makedirs(a.outdir, exist_ok=True)

    seqs = read_fasta(a.fasta)
    acc2hgnc = {r["uniprot_hgnc"]: r["hgnc_symbol"]
                for r in csv.DictReader(open(MAPPING, encoding="utf-8"), delimiter="\t")
                if r["uniprot_hgnc"] and r["hgnc_symbol"]}

    files = sorted(f for f in os.listdir(STRUCT_DIR) if f.endswith(".pdb"))
    rows, log = [], []
    t0 = time.time()

    def entry(**kw):
        base = {"gene": "", "file_symbol": "", "uniprot": "", "status": "", "n_model_res": 0,
                "n_res": 0, "unp_len": 0, "coverage": "", "aa_match_frac": "",
                "aa_mismatch": "", "mean_plddt": "", "frac_buried": ""}
        base.update(kw); log.append(base)

    for n, fn in enumerate(files, 1):
        fsym, acc = fn[:-4].rsplit("_", 1)
        gene = acc2hgnc.get(acc, "")           # 파일명 기호가 아니라 HGNC 기호를 쓴다
        seq = seqs.get(acc, "")
        if not gene:
            entry(gene=fsym, file_symbol=fsym, uniprot=acc, unp_len=len(seq),
                  status="acc_not_in_mapping")
            continue
        try:
            res = residues(os.path.join(STRUCT_DIR, fn))
            rsa = sasa_rel(os.path.join(STRUCT_DIR, fn))
        except Exception as e:
            entry(gene=gene, file_symbol=fsym, uniprot=acc, unp_len=len(seq),
                  status=f"error:{type(e).__name__}")
            continue
        if not seq:
            entry(gene=gene, file_symbol=fsym, uniprot=acc, status="no_canonical_seq",
                  n_model_res=len(res))
            continue
        cand, mism = [], 0
        for p, r in sorted(res.items()):
            aa = seq1(r.get_resname())
            if p > len(seq) or seq[p - 1] != aa:
                mism += 1
                continue                      # 번호가 맞지 않는 잔기
            v = rsa.get(p)
            if v is None:
                mism += 1
                continue
            cand.append({"gene": gene, "uniprot": acc, "pos": p, "aa": aa,
                         "plddt": round(float(r["CA"].get_bfactor()), 2),
                         "rsa": round(float(v), 4),
                         "buried": int(float(v) < RSA_BURIED)})
        frac = len(cand) / len(res) if res else 0.0
        ent = {"gene": gene, "file_symbol": fsym, "uniprot": acc,
               "n_model_res": len(res), "n_res": len(cand), "unp_len": len(seq),
               "coverage": round(len(cand) / len(seq), 4),
               "aa_match_frac": round(frac, 4), "aa_mismatch": mism,
               "mean_plddt": round(sum(r["plddt"] for r in cand) / len(cand), 2) if cand else "",
               "frac_buried": round(sum(r["buried"] for r in cand) / len(cand), 4) if cand else ""}
        if frac < AA_MATCH_MIN:               # 제외 규칙: 유전자를 통째로 뺀다
            ent.update(status="aa_match_below_min", n_res=0, coverage="",
                       mean_plddt="", frac_buried="")
            entry(**ent)
            continue
        rows += cand
        ent["status"] = "ok" if cand else "no_residue"
        entry(**ent)
        if n % 50 == 0 or n == len(files):
            print(f"  {n}/{len(files)} · {time.time() - t0:.0f}s · 잔기 {len(rows)}", flush=True)

    fp = os.path.join(a.outdir, "monomer_residues.tsv")
    with open(fp, "w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=list(rows[0].keys()), delimiter="\t")
        w.writeheader(); w.writerows(rows)
    lp = os.path.join(a.outdir, "gene_log.tsv")
    with open(lp, "w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=list(log[0].keys()), delimiter="\t")
        w.writeheader(); w.writerows(log)

    st = {}
    for x in log:
        st[x["status"].split(":")[0]] = st.get(x["status"].split(":")[0], 0) + 1
    ok = [x for x in log if x["status"] == "ok"]
    excl = [x for x in log if x["status"] != "ok"]
    part = [x for x in ok if x["coverage"] != "" and x["coverage"] < 0.999]
    print(f"[S4] 유전자 상태 {st}")
    print(f"[S4] 잔기 {len(rows)} ({len(ok)} 유전자) · 묻힘(RSA<{RSA_BURIED}) "
          f"{sum(r['buried'] for r in rows)} ({sum(r['buried'] for r in rows) / len(rows):.3f})")
    print(f"[S4] 정준 서열을 다 덮지 못한 유전자 {len(part)}개" +
          (": " + ", ".join(f"{x['gene']} {x['coverage']}" for x in sorted(part, key=lambda y: y['coverage'])[:10])
           if part else ""))
    print(f"[S4] 아미노산 불일치로 버린 잔기 합 {sum(x['aa_mismatch'] for x in log if x['aa_mismatch'] != '')}")
    for x in excl:
        print(f"[S4] 제외 {x['gene']} ({x['file_symbol']}, {x['uniprot']}) {x['status']}"
              f" 일치율 {x['aa_match_frac']} 모델잔기 {x['n_model_res']}")
    print(f"저장: {fp}, {lp}")


if __name__ == "__main__":
    main()
