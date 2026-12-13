#!/usr/bin/env python3
"""2단계 S2: IEI 단백질의 실험 구조(복합체·단독)를 규칙대로 고른다. 표준 라이브러리만.

규칙: iei_stage2-design.md "S2·S3 규칙" (커밋 23335d2, 메타데이터를 받기 전에 고정).
메타데이터(실험법·해상도·엔티티·조립체 1 결합면 면적)만 쓰고 잔기 수준 결합면은 보지 않는다.

산출 (<outdir>)
  rcsb_meta.json         항목별 메타데이터 캐시 (git 제외)
  selected_entries.tsv   유전자별 선택 항목 (역할: contact/coverage, 상대, 해상도, 원자 수)
  download_list.txt      받을 항목 ID (중복 제거)
사용:
    python3 scripts/s2_select_complexes.py --outdir results/<날짜>_s2-complex-selection
"""
import argparse
import csv
import json
import os
import time
import urllib.request

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
MAPPING = os.path.join(ROOT, "results", "2026-12-13_gene-mapping-audit", "gene_mapping.tsv")
UA = "iei-structure-study/0.1 (academic research)"
MAX_RES, MIN_LEN, MIN_AREA, CAP = 4.0, 30, 200.0, 10
METHODS = {"X-RAY DIFFRACTION", "ELECTRON MICROSCOPY"}
STOP_ENTRIES, STOP_GB, BYTES_PER_ATOM = 4000, 15.0, 20


def post(url, obj, retries=5):
    for a in range(retries):
        try:
            req = urllib.request.Request(url, data=json.dumps(obj).encode(),
                                         headers={"User-Agent": UA, "Content-Type": "application/json"})
            with urllib.request.urlopen(req, timeout=180) as r:
                return json.loads(r.read())
        except Exception as e:
            err = e
            time.sleep(2 * 2 ** a)
    raise RuntimeError(f"{url}: {err}")


GQL = ('{ entries(entry_ids: %s) { rcsb_id exptl { method } '
       'rcsb_entry_info { resolution_combined deposited_atom_count } '
       'polymer_entities { entity_poly { type rcsb_sample_sequence_length } '
       '  rcsb_polymer_entity_container_identifiers { entity_id uniprot_ids } } '
       'assemblies { rcsb_id interfaces { rcsb_interface_info { interface_area } '
       '  rcsb_interface_partner { interface_partner_identifier { entity_id } } } } } }')


def fetch_meta(accs, path):
    if os.path.exists(path):
        return json.load(open(path))
    q = {"query": {"type": "terminal", "service": "text", "parameters": {
        "attribute": "rcsb_polymer_entity_container_identifiers.reference_sequence_identifiers.database_accession",
        "operator": "in", "value": accs}},
        "return_type": "entry", "request_options": {"return_all_hits": True}}
    ids = [r["identifier"] for r in post("https://search.rcsb.org/rcsbsearch/v2/query", q).get("result_set", [])]
    meta = {}
    for i in range(0, len(ids), 50):
        d = post("https://data.rcsb.org/graphql", {"query": GQL % json.dumps(ids[i:i + 50])})
        for e in d["data"]["entries"]:
            info = e.get("rcsb_entry_info") or {}
            res = info.get("resolution_combined") or [None]
            ents = {}
            for pe in e.get("polymer_entities") or []:
                c = pe["rcsb_polymer_entity_container_identifiers"]
                ep = pe.get("entity_poly") or {}
                ents[c["entity_id"]] = {"type": ep.get("type", ""), "len": ep.get("rcsb_sample_sequence_length") or 0,
                                        "uniprots": c.get("uniprot_ids") or []}
            asm = sorted(e.get("assemblies") or [], key=lambda x: x["rcsb_id"])[:1]
            ifs = []
            for a_ in asm:
                for it in a_.get("interfaces") or []:
                    ifs.append({"entities": [x["interface_partner_identifier"]["entity_id"]
                                             for x in it["rcsb_interface_partner"]],
                                "area": (it.get("rcsb_interface_info") or {}).get("interface_area") or 0})
            meta[e["rcsb_id"]] = {"methods": [x["method"] for x in e.get("exptl") or []],
                                  "resolution": res[0], "atoms": info.get("deposited_atom_count") or 0,
                                  "entities": ents, "interfaces": ifs}
        time.sleep(0.2)
    json.dump({"retrieved": time.strftime("%Y-%m-%d"), "entries": meta}, open(path, "w"))
    return json.load(open(path))


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--outdir", required=True)
    a = ap.parse_args()
    os.makedirs(a.outdir, exist_ok=True)
    mp = [r for r in csv.DictReader(open(MAPPING), delimiter="\t") if r["uniprot_hgnc"]]
    acc2g = {r["uniprot_hgnc"]: r["hgnc_symbol"] for r in mp}
    meta = fetch_meta(sorted(acc2g), os.path.join(a.outdir, "rcsb_meta.json"))
    E = meta["entries"]
    print(f"RCSB 후보 항목 {len(E)} (조회 {meta['retrieved']})")

    qual = {k: v for k, v in E.items() if set(v["methods"]) & METHODS and v["resolution"] is not None
            and v["resolution"] <= MAX_RES}
    print(f"자격(X-ray/EM, ≤ {MAX_RES} Å) {len(qual)}")

    contact, coverage = {}, {}      # g → {partner: [(res, id)]}, g → [(res, id)]
    for eid, v in qual.items():
        ents = v["entities"]
        gent = {}       # entity_id → gene (단일 UniProt, 길이 ≥ 30)
        for k, en in ents.items():
            if len(en["uniprots"]) == 1 and en["uniprots"][0] in acc2g and en["len"] >= MIN_LEN \
                    and "polypeptide" in en["type"]:
                gent[k] = acc2g[en["uniprots"][0]]

        def partner_key(k, g):
            en = ents.get(k)
            if en is None:
                return None
            if "nucleotide" in en["type"]:
                return "NA"
            if "polypeptide" in en["type"] and en["len"] >= MIN_LEN and len(en["uniprots"]) == 1:
                u = en["uniprots"][0]
                return None if acc2g.get(u) == g else u
            return None
        found = {}
        for it in v["interfaces"]:
            if it["area"] < MIN_AREA or len(it["entities"]) != 2:
                continue
            x, y = it["entities"]
            for s_, o_ in ((x, y), (y, x)):
                if s_ in gent:
                    pk = partner_key(o_, gent[s_])
                    if pk:
                        found.setdefault(gent[s_], set()).add(pk)
        for g in set(gent.values()):
            if g in found:
                for pk in found[g]:
                    contact.setdefault(g, {}).setdefault(pk, []).append((v["resolution"], eid))
            else:
                coverage.setdefault(g, []).append((v["resolution"], eid))

    rows, ids = [], set()
    for g in sorted(set(contact) | set(coverage)):
        for pk, lst in contact.get(g, {}).items():
            for res, eid in sorted(lst)[:CAP]:
                rows.append({"gene": g, "role": "contact", "partner": pk, "entry": eid, "resolution": res,
                             "atoms": E[eid]["atoms"]})
                ids.add(eid)
        for res, eid in sorted(coverage.get(g, []))[:CAP]:
            rows.append({"gene": g, "role": "coverage", "partner": "", "entry": eid, "resolution": res,
                         "atoms": E[eid]["atoms"]})
            ids.add(eid)
    with open(os.path.join(a.outdir, "selected_entries.tsv"), "w", newline="") as f:
        w = csv.DictWriter(f, fieldnames=list(rows[0].keys()), delimiter="\t")
        w.writeheader()
        w.writerows(rows)
    open(os.path.join(a.outdir, "download_list.txt"), "w").write("\n".join(sorted(ids)) + "\n")

    gb = sum(E[i]["atoms"] for i in ids) * BYTES_PER_ATOM / 1e9
    gc = {r["gene"] for r in rows if r["role"] == "contact"}
    gv = {r["gene"] for r in rows}
    npairs = len({(r["gene"], r["partner"]) for r in rows if r["role"] == "contact"})
    print(f"[선택] 유전자: 구조 있음 {len(gv)} · 결합 정보 있음 {len(gc)} · (g, 상대) 쌍 {npairs} "
          f"(핵산 상대 {len({r['gene'] for r in rows if r['partner'] == 'NA'})} 유전자)")
    print(f"[선택] 고유 항목 {len(ids)} · 추정 용량 {gb:.2f} GB (원자 수 × {BYTES_PER_ATOM} B)")
    stop = len(ids) > STOP_ENTRIES or gb > STOP_GB
    print(f"[중지 기준] 항목 ≤ {STOP_ENTRIES}, 용량 ≤ {STOP_GB} GB → {'중지' if stop else '진행'}")


if __name__ == "__main__":
    main()
