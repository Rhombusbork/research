#!/usr/bin/env python3
"""2단계 S1: IEI 469 유전자의 ClinVar 미스센스(P/LP, B/LB)를 ClinVar 일괄 파일에서 정밀 수집하고,
GLOF GOF/LOF 표기를 유전체 좌표로 결합한 뒤 S0-c를 다시 판정한다.

환경: micromamba `bioinfo-py` (pandas).
규칙: iei_stage2-design.md "S1 규칙" (커밋 94ab3aa, ClinVar 파일을 받기 전에 고정).

입력
  data/clinvar/variant_summary.txt.gz  (없으면 NCBI FTP에서 받는다. git 제외)
  results/2026-12-13_gene-mapping-audit/gene_mapping.tsv
  data/iuis_2024_genes.csv, data/glof/glof_dataset.parquet
  results/2026-12-13_s0-mechanism-labels/s0b_iuis_vs_glof.tsv 의 IUIS 방향 (규칙 1)
산출 (<outdir>)
  clinvar_source.json            원자료 버전(Last-Modified, SHA-256, 받은 날)
  uniprot_canonical.fasta        469 UniProt 정준 서열
  iei_clinvar_missense.tsv       레코드 단위
  iei_residues.tsv               잔기 단위 (H1·H2 입력)
  gene_summary.tsv               유전자별 수
사용:
    ~/micromamba/envs/bioinfo-py/bin/python scripts/s1_clinvar_panel.py --outdir results/<날짜>_s1-clinvar-panel
"""
import argparse
import hashlib
import json
import os
import re
import time
import urllib.parse
import urllib.request

import pandas as pd

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
CV_URL = "https://ftp.ncbi.nlm.nih.gov/pub/clinvar/tab_delimited/variant_summary.txt.gz"
CV = os.path.join(ROOT, "data", "clinvar", "variant_summary.txt.gz")
MAPPING = os.path.join(ROOT, "results", "2026-12-13_gene-mapping-audit", "gene_mapping.tsv")
GENES_CSV = os.path.join(ROOT, "data", "iuis_2024_genes.csv")
GLOF = os.path.join(ROOT, "data", "glof", "glof_dataset.parquet")
S0B = os.path.join(ROOT, "results", "2026-12-13_s0-mechanism-labels", "s0b_iuis_vs_glof.tsv")
UA = "iei-structure-study/0.1 (academic research)"

AA3 = {"Ala": "A", "Arg": "R", "Asn": "N", "Asp": "D", "Cys": "C", "Gln": "Q", "Glu": "E", "Gly": "G",
       "His": "H", "Ile": "I", "Leu": "L", "Lys": "K", "Met": "M", "Phe": "F", "Pro": "P", "Ser": "S",
       "Thr": "T", "Trp": "W", "Tyr": "Y", "Val": "V"}
PCH = re.compile(r"\(p\.([A-Z][a-z]{2})(\d+)([A-Z][a-z]{2})\)")
PATH = {"Pathogenic", "Likely pathogenic", "Pathogenic/Likely pathogenic"}
BEN = {"Benign", "Likely benign", "Benign/Likely benign"}
IEI_RE = re.compile(r"immun|SCID|agammaglobulin|candidiasis|mycobacter|autoinflammat|inflammasome|"
                    r"interferonopath|neutropeni|granulomatous|hyper-?Ig|lymphoprolif|lymphohistiocytosis|"
                    r"Wiskott|complement|angioedema|periodic fever", re.I)


def ensure_clinvar(outdir):
    meta_p = os.path.join(outdir, "clinvar_source.json")
    if not os.path.exists(CV):
        os.makedirs(os.path.dirname(CV), exist_ok=True)
        req = urllib.request.Request(CV_URL, headers={"User-Agent": UA})
        with urllib.request.urlopen(req, timeout=600) as r, open(CV + ".part", "wb") as f:
            lm = r.headers.get("Last-Modified")
            while True:
                b = r.read(1 << 20)
                if not b:
                    break
                f.write(b)
        os.replace(CV + ".part", CV)
        sha = hashlib.sha256(open(CV, "rb").read()).hexdigest()
        json.dump({"url": CV_URL, "last_modified": lm, "sha256": sha,
                   "retrieved": time.strftime("%Y-%m-%d")}, open(meta_p, "w"), indent=1)
    meta = json.load(open(meta_p))
    assert hashlib.sha256(open(CV, "rb").read()).hexdigest() == meta["sha256"], "ClinVar 파일이 바뀜"
    return meta


def uniprot_fasta(accs, outdir):
    p = os.path.join(outdir, "uniprot_canonical.fasta")
    if not os.path.exists(p):
        txt = ""
        for i in range(0, len(accs), 80):
            q = " OR ".join(f"accession:{a}" for a in accs[i:i + 80])
            u = "https://rest.uniprot.org/uniprotkb/stream?format=fasta&query=" + urllib.parse.quote(q)
            req = urllib.request.Request(u, headers={"User-Agent": UA})
            txt += urllib.request.urlopen(req, timeout=120).read().decode()
            time.sleep(0.5)
        open(p, "w").write(txt)
    seqs, cur = {}, None
    for l in open(p):
        l = l.strip()
        if l.startswith(">"):
            cur = l.split("|")[1]
            seqs[cur] = ""
        elif cur:
            seqs[cur] += l
    return seqs


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--outdir", required=True)
    a = ap.parse_args()
    os.makedirs(a.outdir, exist_ok=True)
    meta = ensure_clinvar(a.outdir)
    print(f"ClinVar variant_summary: Last-Modified {meta['last_modified']} · SHA-256 {meta['sha256'][:16]}…")

    mp = pd.read_csv(MAPPING, sep="\t")
    mp = mp[mp.uniprot_hgnc.notna()]
    sym2acc = dict(zip(mp.hgnc_symbol, mp.uniprot_hgnc))
    sym2iuis = dict(zip(mp.hgnc_symbol, mp.iuis_symbol))
    seqs = uniprot_fasta(sorted(set(sym2acc.values())), a.outdir)
    print(f"IEI 유전자 {len(sym2acc)} · UniProt 서열 {sum(v in seqs for v in sym2acc.values())}")

    iuis = pd.read_csv(GENES_CSV, dtype=str).fillna("")
    iuis_omim = {}
    for r in iuis.itertuples():
        if r.is_gene == "1" and r.omim.isdigit():
            iuis_omim.setdefault(r.gene, set()).add(r.omim)

    cols = ["Type", "Name", "GeneSymbol", "ClinicalSignificance", "PhenotypeIDS", "PhenotypeList",
            "ReviewStatus", "Assembly", "Chromosome", "PositionVCF", "ReferenceAlleleVCF",
            "AlternateAlleleVCF", "VariationID", "NumberSubmitters"]
    n_all = 0
    keep = []
    for ch in pd.read_csv(CV, sep="\t", usecols=cols, dtype=str, chunksize=500_000):
        n_all += len(ch)
        ch = ch[(ch.Assembly == "GRCh38") & (ch.Type == "single nucleotide variant") &
                ch.GeneSymbol.isin(sym2acc)]
        keep.append(ch)
    cv = pd.concat(keep)
    print(f"[수집] 전체 {n_all} 행 → GRCh38·SNV·IEI 단일유전자 {len(cv)}")
    m = cv.Name.str.extract(PCH)
    cv = cv.assign(ref3=m[0], pos=pd.to_numeric(m[1]), alt3=m[2])
    cv = cv[cv.ref3.isin(AA3) & cv.alt3.isin(AA3) & (cv.ref3 != cv.alt3)]
    cv["group"] = cv.ClinicalSignificance.map(lambda s: "pathogenic" if s in PATH else "benign" if s in BEN else None)
    print(f"[수집] 미스센스 {len(cv)} · 분류 {cv.ClinicalSignificance.isin(PATH).sum()} P/LP, "
          f"{cv.ClinicalSignificance.isin(BEN).sum()} B/LB, 기타 {cv.group.isna().sum()} (제외)")
    cv = cv[cv.group.notna()].copy()
    cv["ref"] = cv.ref3.map(AA3)
    cv["alt"] = cv.alt3.map(AA3)
    cv["uniprot"] = cv.GeneSymbol.map(sym2acc)

    # 전사체 단위 번호 보정 (설계 변경 기록 2026-12-13): ClinVar Name의 NM_ 전사체마다
    # WT 일치를 최대화하는 오프셋(−150~+150)을 찾고, ≥95% 설명하면 전 레코드에 적용, 아니면 전사체 제외
    cv["tx"] = cv.Name.str.extract(r"^(N[MR]_\d+\.\d+)")[0].fillna("NA")

    def wt_at(acc, pos, ref):
        s_ = seqs.get(acc, "")
        return 1 <= pos <= len(s_) and s_[int(pos) - 1] == ref
    tx_rows, offs = [], {}
    for tx, d in cv.groupby("tx"):
        acc_ = d.uniprot.iloc[0]
        cands = range(-150, 151) if len(d) >= 5 else [0]
        best = max(cands, key=lambda o: (sum(wt_at(acc_, p_ + o, r_) for p_, r_ in zip(d.pos, d.ref)), -abs(o)))
        n_ok = sum(wt_at(acc_, p_ + best, r_) for p_, r_ in zip(d.pos, d.ref))
        n0 = sum(wt_at(acc_, p_, r_) for p_, r_ in zip(d.pos, d.ref))
        keep_tx = n_ok / len(d) >= 0.95
        offs[tx] = best if keep_tx else None
        tx_rows.append({"transcript": tx, "gene": d.GeneSymbol.iloc[0], "n": len(d), "offset": best,
                        "explained": n_ok, "explained_at_0": n0, "kept": int(keep_tx)})
    txs = pd.DataFrame(tx_rows)
    txs.to_csv(os.path.join(a.outdir, "transcript_offsets.tsv"), sep="\t", index=False)
    shifted = txs[(txs.kept == 1) & (txs.offset != 0)]
    dropped = txs[txs.kept == 0]
    print(f"[번호] 전사체 {len(txs)} · 오프셋 적용 {len(shifted)}: " +
          ", ".join(f"{r.gene} {r.transcript} {r.offset:+d} ({r.explained}/{r.n})" for r in shifted.itertuples()))
    print(f"[번호] 제외 전사체 {len(dropped)} (레코드 {int(dropped.n.sum())}): " +
          ", ".join(f"{r.gene} {r.transcript} {r.explained}/{r.n}" for r in dropped.sort_values('n', ascending=False).head(12).itertuples()))
    cv["offset"] = cv.tx.map(offs)
    cv = cv[cv.offset.notna()].copy()
    cv["pos_clinvar"] = cv.pos
    cv["pos"] = (cv.pos + cv.offset).astype(int)
    cv["wt_match"] = [wt_at(r.uniprot, r.pos, r.ref) for r in cv.itertuples()]
    print(f"[WT] 보정 후 일치 {int(cv.wt_match.sum())} · 불일치 {int((~cv.wt_match).sum())} (제외)")
    cv = cv[cv.wt_match].copy()

    def iei_ctx(r):
        ids = set(re.findall(r"OMIM:(\d+)", r.PhenotypeIDS or ""))
        if ids & iuis_omim.get(sym2iuis[r.GeneSymbol], set()):
            return "omim"
        if IEI_RE.search(r.PhenotypeList or ""):
            return "keyword"
        return ""
    cv["iei_context"] = [iei_ctx(r) for r in cv.itertuples()]
    p = cv[cv.group == "pathogenic"]
    print(f"[IEI 맥락] 병원성 레코드 {len(p)}: OMIM 일치 {int((p.iei_context == 'omim').sum())}, "
          f"키워드 {int((p.iei_context == 'keyword').sum())}, 해당 없음 {int((p.iei_context == '').sum())}")

    # GLOF 결합 (유전체 좌표)
    g = pd.read_parquet(GLOF)[["VARIANTKEY", "LABEL"]]
    cv["key"] = cv.Chromosome + "-" + cv.PositionVCF + "-" + cv.ReferenceAlleleVCF + "-" + cv.AlternateAlleleVCF
    cv = cv.merge(g.rename(columns={"VARIANTKEY": "key", "LABEL": "glof"}), on="key", how="left")
    pj = cv[cv.group == "pathogenic"]
    print(f"[GLOF 결합] 병원성 레코드 중 GLOF 키 일치 {int(pj.glof.notna().sum())}/{len(pj)} · "
          f"표기 {pj.glof.value_counts().to_dict()}")
    cv.to_csv(os.path.join(a.outdir, "iei_clinvar_missense.tsv"), sep="\t", index=False)

    # 규칙 (1): IUIS 반대 방향 표기 제거
    s0b = pd.read_csv(S0B, sep="\t")
    idir = dict(zip(s0b.gene, s0b.iuis))
    opp = {"GOF": "LOF", "LOF": "GOF"}

    # 잔기 단위
    rows = []
    for (gene, pos), d in cv.groupby(["GeneSymbol", "pos"]):
        dp = d[d.group == "pathogenic"]
        ctx = dp[dp.iei_context != ""]
        labs = set(ctx.glof.dropna()) - {"NEUTRAL"}
        if gene in idir and idir[gene] in opp:
            labs -= {opp[idir[gene]]}
        lab = labs.pop() if len(labs) == 1 else ("mixed" if len(labs) > 1 else "")
        rows.append({"gene": gene, "uniprot": sym2acc[gene], "pos": int(pos), "ref": d.ref.iloc[0],
                     "n_path": len(dp), "n_benign": int((d.group == "benign").sum()),
                     "is_path": int(len(dp) > 0), "is_benign_only": int(len(dp) == 0),
                     "iei_context_path": int(len(ctx) > 0),
                     "max_stars_path": dp.ReviewStatus.map(stars).max() if len(dp) else -1,
                     "mech": lab})
    res = pd.DataFrame(rows)
    res.to_csv(os.path.join(a.outdir, "iei_residues.tsv"), sep="\t", index=False)
    rp = res[res.is_path == 1]
    print(f"[잔기] 병원성 잔기 {len(rp)} ({rp.gene.nunique()} 유전자) · 양성만 잔기 "
          f"{int(res.is_benign_only.sum())} ({res[res.is_benign_only == 1].gene.nunique()} 유전자) · "
          f"IEI 맥락 병원성 잔기 {int(rp.iei_context_path.sum())}")
    for t in (1, 2):
        print(f"[잔기] 병원성 잔기 중 리뷰 별 ≥ {t}: {int((rp.max_stars_path >= t).sum())}")

    # S0-c 재판정
    out = {}
    for lab in ("GOF", "LOF"):
        r = rp[rp.mech == lab]
        out[lab] = (len(r), r.gene.nunique())
        top = r.gene.value_counts().head(8)
        print(f"[S0-c 재판정] {lab}: {len(r)} 잔기 ({r.gene.nunique()} 유전자) · 상위: " +
              ", ".join(f"{k} {v}" for k, v in top.items()))
    # 민감도: PSEN1 제외 — IEI 맥락 GOF 레코드 전부에 알츠하이머/치매가 함께 달려 있음(검토 확인)
    psen = cv[(cv.GeneSymbol == "PSEN1") & (cv.group == "pathogenic") & (cv.glof == "GOF") & (cv.iei_context != "")]
    alz = psen.PhenotypeList.str.contains("Alzheimer|dementia", case=False, na=False).sum()
    print(f"[민감도] PSEN1 IEI 맥락 GOF 레코드 {len(psen)} 중 알츠하이머/치매 동반 {int(alz)}")
    r = rp[(rp.mech == "GOF") & (rp.gene != "PSEN1")]
    print(f"[민감도] PSEN1 제외 GOF {len(r)} 잔기 ({r.gene.nunique()} 유전자)")
    print(f"[S0-c 재판정] mixed 잔기 {int((rp.mech == 'mixed').sum())} (제외)")
    ok = all(out[l][0] >= 100 and out[l][1] >= 10 for l in out)
    print(f"[S0-c 재판정] → {'통과: H2 진행' if ok else '미달: H2 중지'} (기준 각 ≥ 100 잔기, ≥ 10 유전자)")

    gs = res.groupby("gene").agg(n_res_path=("is_path", "sum"), n_res_benign_only=("is_benign_only", "sum"),
                                 n_gof=("mech", lambda s: int((s == "GOF").sum())),
                                 n_lof=("mech", lambda s: int((s == "LOF").sum()))).reset_index()
    gs.to_csv(os.path.join(a.outdir, "gene_summary.tsv"), sep="\t", index=False)
    print(f"[유전자] 병원성 잔기 ≥ 1: {int((gs.n_res_path >= 1).sum())} · ≥ 10: {int((gs.n_res_path >= 10).sum())}")


def stars(rs):
    rs = rs or ""
    if "practice guideline" in rs:
        return 4
    if "expert panel" in rs:
        return 3
    if "multiple submitters, no conflicts" in rs:
        return 2
    if "single submitter" in rs or "conflicting" in rs:
        return 1
    return 0


if __name__ == "__main__":
    main()
