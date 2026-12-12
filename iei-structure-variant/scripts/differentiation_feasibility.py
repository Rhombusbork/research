#!/usr/bin/env python3
"""차별점 후보 3개의 실행 가능성을 공개 데이터로 센다. 표준 라이브러리만. (v2, 2026-12-12)

v2 변경 (reviewer 검토 반영)
- 유전자 집합: audit_gene_mapping.py의 gene_mapping.tsv에서 HGNC로 확정되고 UniProt이 하나로 정해진
  유전자만 쓴다(파서 오류 토큰 8개, RNA 유전자 5개 제외). ClinVar는 HGNC 현행 기호로 조회한다.
- 후보 3: "같은 PDB 항목에 함께 있음" 대신 RCSB가 계산한 생물학적 조립체(조립체 1)의 결합면만 센다.
  엔티티 길이 >= 30 aa(펩타이드 제외), 결합면 면적 >= 200 Å²(사전 고정). 이종(A≠B)과 동종(A=A)을 나눈다.
  UniProt이 2개 이상 붙은 엔티티(융합·키메라)는 표시한다.
- 후보 2: 표기 정규식에 haploinsufficiency, dominant negative, activating을 더했다.
  STAT1·STAT3 P/LP 미스센스의 ClinVar 질환명 분포를 출력한다.

후보 1 (구조 영역 안 배경 대비 농축): 유전자별 ClinVar P/LP 미스센스 레코드 수(esearch 개수, 근사)
후보 2 (기능 방향별 구조 패턴): IUIS GOF/LOF 표기
후보 3 (IEI 복합체 결합면): PDB 생물학적 조립체 안 IEI 단백질의 실제 결합면

사용:
    python3 differentiation_feasibility.py --outdir results/<날짜>_<주제> \
        --mapping results/2026-12-12_gene-mapping-audit/gene_mapping.tsv
"""
import argparse
import csv
import json
import os
import re
import time
import urllib.parse
import urllib.request

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
GENES_CSV = os.path.join(ROOT, "data", "iuis_2024_genes.csv")
UA = "iei-structure-study/0.1 (academic research)"
EUTILS = "https://eutils.ncbi.nlm.nih.gov/entrez/eutils"
MIN_LEN, MIN_AREA = 30, 200.0


def get(url, data=None, retries=5, headers=None):
    h = {"User-Agent": UA, **(headers or {})}
    for a in range(retries):
        try:
            req = urllib.request.Request(url, data=data, headers=h)
            with urllib.request.urlopen(req, timeout=180) as r:
                return r.read()
        except Exception as e:
            err = e
            time.sleep(2 * 2 ** a)
    raise RuntimeError(f"{url[:120]}: {err}")


# ---------- 후보 2: IUIS 표기 ----------
GOF_RE = re.compile(r"\bGOF\b|GAIN[- ]OF[- ]FUNCTION|\bACTIVATING\b")
LOF_RE = re.compile(r"\bLOF\b|\bDN\b|LOSS[- ]OF[- ]FUNCTION|DEFICIENCY|HAPLOINSUFFICIENCY|"
                    r"DOMINANT[- ]NEGATIVE")


def mech_label(row):
    s = f"{row['inheritance']} {row['disease']}".upper()
    gof, lof = bool(GOF_RE.search(s)), bool(LOF_RE.search(s))
    if gof and lof:
        return "GOF+LOF"
    if gof:
        return "GOF"
    if lof:
        return "LOF"
    if row["inheritance"].strip().upper().startswith("AR"):
        return "AR_unlabelled"     # 대개 LOF지만 표에 명시되지 않음 → 공존 판정에서 LOF 쪽으로 센다
    return "unlabelled"


# ---------- 후보 1: ClinVar ----------
def clinvar_count(sym):
    term = (f'{sym}[gene] AND ("clinsig pathogenic"[Properties] OR '
            f'"clinsig likely pathogenic"[Properties]) AND "missense variant"[All Fields]')
    u = f"{EUTILS}/esearch.fcgi?db=clinvar&retmode=json&retmax=0&term={urllib.parse.quote(term)}"
    return int(json.loads(get(u))["esearchresult"]["count"])


def clinvar_traits(sym):
    """P/LP 미스센스 레코드의 질환명 분포 (단일 유전자 레코드만)."""
    term = (f'{sym}[gene] AND ("clinsig pathogenic"[Properties] OR '
            f'"clinsig likely pathogenic"[Properties]) AND "missense variant"[All Fields]')
    d = json.loads(get(f"{EUTILS}/esearch.fcgi?db=clinvar&retmode=json&retmax=1000&term="
                       f"{urllib.parse.quote(term)}"))
    ids = d["esearchresult"]["idlist"]
    recs = []
    for i in range(0, len(ids), 200):
        time.sleep(0.35)
        s = json.loads(get(f"{EUTILS}/esummary.fcgi?db=clinvar&retmode=json&id=" +
                           ",".join(ids[i:i + 200])))["result"]
        for uid in s["uids"]:
            r = s[uid]
            if {g["symbol"] for g in r.get("genes", [])} != {sym}:
                continue
            ts = (r.get("germline_classification") or {}).get("trait_set") or []
            recs.append(sorted({t.get("trait_name", "") for t in ts}))
    return recs


# ---------- 후보 3: RCSB 결합면 ----------
def rcsb_entries(accs):
    q = {"query": {"type": "terminal", "service": "text", "parameters": {
        "attribute": "rcsb_polymer_entity_container_identifiers.reference_sequence_identifiers.database_accession",
        "operator": "in", "value": accs}},
        "return_type": "entry", "request_options": {"return_all_hits": True}}
    d = json.loads(get("https://search.rcsb.org/rcsbsearch/v2/query",
                       data=json.dumps(q).encode(), headers={"Content-Type": "application/json"}))
    return [r["identifier"] for r in d.get("result_set", [])]


GQL = ('{ entries(entry_ids: %s) { rcsb_id '
       'polymer_entities { rcsb_id entity_poly { rcsb_sample_sequence_length } '
       '  rcsb_polymer_entity_container_identifiers { entity_id uniprot_ids } } '
       'assemblies { rcsb_id interfaces { rcsb_interface_info { interface_area } '
       '  rcsb_interface_partner { interface_partner_identifier { entity_id } } } } } }')


def rcsb_interfaces(entry_ids, chunk=50):
    out = {}
    for i in range(0, len(entry_ids), chunk):
        q = GQL % json.dumps(entry_ids[i:i + chunk])
        d = json.loads(get("https://data.rcsb.org/graphql", data=json.dumps({"query": q}).encode(),
                           headers={"Content-Type": "application/json"}))
        for e in d["data"]["entries"]:
            ents = {}
            for pe in e.get("polymer_entities") or []:
                c = pe["rcsb_polymer_entity_container_identifiers"]
                ents[c["entity_id"]] = {"len": (pe.get("entity_poly") or {}).get("rcsb_sample_sequence_length") or 0,
                                        "uniprots": c.get("uniprot_ids") or []}
            asm = (e.get("assemblies") or [])
            asm = sorted(asm, key=lambda x: x["rcsb_id"])[:1]          # 조립체 1
            ifs = []
            for a_ in asm:
                for it in a_.get("interfaces") or []:
                    p = [x["interface_partner_identifier"]["entity_id"] for x in it["rcsb_interface_partner"]]
                    ifs.append({"entities": p, "area": (it.get("rcsb_interface_info") or {}).get("interface_area")})
            out[e["rcsb_id"]] = {"entities": ents, "interfaces": ifs}
        time.sleep(0.2)
    return out


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--outdir", required=True)
    ap.add_argument("--mapping", required=True)
    a = ap.parse_args()
    os.makedirs(a.outdir, exist_ok=True)

    mp = {r["iuis_symbol"]: r for r in csv.DictReader(open(a.mapping), delimiter="\t")}
    keep = {g: r for g, r in mp.items() if r["uniprot_hgnc"]}
    dropped = sorted(set(mp) - set(keep))
    print(f"유전자: IUIS {len(mp)} → HGNC·UniProt 확정 {len(keep)} (제외 {len(dropped)}: {dropped})")
    sym = {g: r["hgnc_symbol"] for g, r in keep.items()}
    acc = {g: r["uniprot_hgnc"] for g, r in keep.items()}

    rows = [r for r in csv.DictReader(open(GENES_CSV, encoding="utf-8"))
            if r["is_gene"] == "1" and r["gene"] in keep]
    labs = {}
    for r in rows:
        labs.setdefault(r["gene"], set()).add(mech_label(r))
    mech = {g: {"labels": "|".join(sorted(l)),
                "gof": any("GOF" in x for x in l),
                "lof": any(x in ("LOF", "GOF+LOF", "AR_unlabelled") for x in l)} for g, l in labs.items()}
    for g in keep:
        mech.setdefault(g, {"labels": "", "gof": False, "lof": False})
    genes = sorted(keep)

    # 후보 1
    cv_path = os.path.join(a.outdir, "clinvar_plp_missense_counts.json")
    cv_raw = json.load(open(cv_path)) if os.path.exists(cv_path) else {}
    for g in genes:
        s = sym[g]
        if s not in cv_raw:
            cv_raw[s] = clinvar_count(s)
            time.sleep(0.35)
    json.dump(cv_raw, open(cv_path, "w"), indent=0)
    cv = {g: cv_raw[sym[g]] for g in genes}
    print(f"[후보1] 검증: RAG1 {cv['RAG1']} (정밀 67), RAG2 {cv['RAG2']} (정밀 70) · "
          f"기호 변경 유전자: " + ", ".join(f"{g}→{sym[g]} {cv[g]}" for g in genes if sym[g] != g))
    for t in (1, 10, 20, 50):
        print(f"[후보1] P/LP 미스센스 레코드 >= {t}: {sum(v >= t for v in cv.values())}/{len(cv)} 유전자")
    print(f"[후보1] 총 P/LP 미스센스 레코드 {sum(cv.values())} · 0건 유전자 {sum(v == 0 for v in cv.values())}")

    # 후보 2
    gof = sorted(g for g in genes if mech[g]["gof"])
    dual = sorted(g for g in genes if mech[g]["gof"] and mech[g]["lof"])
    print(f"[후보2] GOF 표기 유전자 {len(gof)}: {gof}")
    print(f"[후보2] GOF와 LOF/AR 공존 {len(dual)}: " +
          ", ".join(f"{g} {cv[g]}" for g in sorted(dual, key=lambda g: -cv[g])))
    for g in ("PIK3CD", "IKZF1", "PLCG2", "NFE2L2", "STING1", "TMEM173", "RELA", "TNFAIP3", "OTULIN"):
        if g in mech:
            print(f"[후보2 점검] {g}: 표기 '{mech[g]['labels']}'")
    tr_path = os.path.join(a.outdir, "clinvar_traits_stat1_stat3.json")
    tr = json.load(open(tr_path)) if os.path.exists(tr_path) else {}
    for g in ("STAT1", "STAT3"):
        if g not in tr:
            tr[g] = clinvar_traits(sym[g])
    json.dump(tr, open(tr_path, "w"), indent=0, ensure_ascii=False)
    for g in ("STAT1", "STAT3"):
        cnt = {}
        for t in tr[g]:
            for name in t:
                cnt[name] = cnt.get(name, 0) + 1
        print(f"[후보2] {g} 단일유전자 P/LP 미스센스 {len(tr[g])}건 · 질환명 상위: " +
              "; ".join(f"{k} {v}" for k, v in sorted(cnt.items(), key=lambda kv: -kv[1])[:8]))

    # 후보 3
    rc_path = os.path.join(a.outdir, "rcsb_interfaces.json")
    if os.path.exists(rc_path):
        rc = json.load(open(rc_path))
    else:
        ents = rcsb_entries(sorted(set(acc.values())))
        rc = {"retrieved": time.strftime("%Y-%m-%d"), "entries": rcsb_interfaces(ents)}
        json.dump(rc, open(rc_path, "w"))
    acc2g = {}
    for g, v in acc.items():
        assert v not in acc2g, f"UniProt {v} 중복 매핑: {acc2g.get(v)}, {g}"
        acc2g[v] = g
    with_struct, hetero, homo, nonIEI, fusion_n = set(), {}, {}, {}, 0
    for eid, e in rc["entries"].items():
        eg = {}
        for k, en in e["entities"].items():
            gs = sorted({acc2g[u] for u in en["uniprots"] if u in acc2g})
            with_struct |= set(gs)
            eg[k] = (gs, en["len"], len(en["uniprots"]) > 1)
        for it in e["interfaces"]:
            if (it["area"] or 0) < MIN_AREA or len(it["entities"]) != 2:
                continue
            x, y = it["entities"]
            if x not in eg or y not in eg or eg[x][1] < MIN_LEN or eg[y][1] < MIN_LEN:
                continue
            gx, gy = eg[x][0], eg[y][0]
            if eg[x][2] or eg[y][2]:
                fusion_n += 1
            for a_ in gx:
                for b_ in gy:
                    if a_ == b_:
                        homo.setdefault(a_, set()).add(eid)
                    else:
                        hetero.setdefault(tuple(sorted((a_, b_))), set()).add(eid)
            for a_, other in ((gx, gy), (gy, gx)):
                if a_ and not other:
                    for g in a_:
                        nonIEI.setdefault(g, set()).add(eid)
    hp = {g for p in hetero for g in p}
    print(f"[후보3] 실험구조 보유 {len(with_struct)}/{len(genes)} · PDB 항목 {len(rc['entries'])} "
          f"(조립체 1, 엔티티 ≥{MIN_LEN} aa, 결합면 ≥{MIN_AREA:.0f} Å²)")
    print(f"[후보3] IEI–IEI 이종 결합면: 쌍 {len(hetero)} · 관여 유전자 {len(hp)} · "
          f"항목 {len(set().union(*hetero.values())) if hetero else 0} · 융합/키메라 엔티티가 낀 결합면 {fusion_n}")
    print(f"[후보3] 동종 결합면 보유 IEI 유전자 {len(homo)} · IEI–비IEI 결합면 보유 유전자 {len(nonIEI)}")
    any_if = hp | set(homo) | set(nonIEI)
    for name, S in (("IEI–IEI 이종 상대 있음", hp), ("결합면 아무거나 있음", any_if)):
        s10 = [g for g in S if cv[g] >= 10]
        print(f"[후보3] {name}: 유전자 {len(S)} · 그중 P/LP ≥10 {len(s10)}개(레코드 합 {sum(cv[g] for g in s10)}) · "
              f"{name} 전체 레코드 합 {sum(cv[g] for g in S)}")
    top = sorted(hetero.items(), key=lambda kv: -len(kv[1]))[:12]
    print("[후보3] 상위 이종 쌍: " + "; ".join(f"{x}–{y} {len(v)}" for (x, y), v in top))

    out = os.path.join(a.outdir, "gene_feasibility.tsv")
    partners = {}
    for (x, y) in hetero:
        partners.setdefault(x, set()).add(y)
        partners.setdefault(y, set()).add(x)
    with open(out, "w", newline="") as f:
        w = csv.writer(f, delimiter="\t")
        w.writerow(["iuis_symbol", "hgnc_symbol", "uniprot", "iuis_mech_labels", "has_gof", "dual_gof_lof",
                    "clinvar_plp_missense_records", "has_pdb", "iei_hetero_partners", "n_homo_entries",
                    "n_nonIEI_interface_entries"])
        for g in genes:
            w.writerow([g, sym[g], acc[g], mech[g]["labels"], int(mech[g]["gof"]),
                        int(mech[g]["gof"] and mech[g]["lof"]), cv[g], int(g in with_struct),
                        ",".join(sorted(partners.get(g, []))), len(homo.get(g, [])), len(nonIEI.get(g, []))])
    pp = os.path.join(a.outdir, "iei_hetero_interfaces.tsv")
    with open(pp, "w", newline="") as f:
        w = csv.writer(f, delimiter="\t")
        w.writerow(["gene_a", "gene_b", "n_entries", "entries"])
        for (x, y), es in sorted(hetero.items(), key=lambda kv: -len(kv[1])):
            w.writerow([x, y, len(es), ",".join(sorted(es))])
    print(f"저장: {out}, {pp}")


if __name__ == "__main__":
    main()
