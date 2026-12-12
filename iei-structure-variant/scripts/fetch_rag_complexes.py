#!/usr/bin/env python3
"""RAG 복합체 실험 구조(마우스)와 정렬용 UniProt 서열을 받는다. 표준 라이브러리만.

주형 선택은 Haque et al. 2023 (doi:10.1016/j.isci.2023.108040) Methods를 따른다:
  PRC 6OEM, NFC 6OEO, HFC 5ZE0, STC 6OET (RAG1–RAG2–DNA 코어 복합체, 네 기능 상태)
  1RMD (RAG1 ZDD 이량체; 논문은 이것으로 ZDD 이량체를 모델링)
  2V88 (마우스 RAG2 PHD; 논문은 이것으로 PHD를 모델링) — 2026-12-12 사후 추가, 포함 범위만

산출
  data/complexes/<ID>.cif.gz            구조 (git 제외)
  <outdir>/complex_entities.json        체인 → 분자 종류·UniProt (RCSB Data API 응답 요약)
  <outdir>/rag_sequences.fasta          인간·마우스 RAG1/RAG2 UniProt 서열

사용:
    python3 fetch_rag_complexes.py --outdir results/<날짜>_<주제>
"""
import argparse
import gzip
import json
import os
import time
import urllib.request

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
CX_DIR = os.path.join(ROOT, "data", "complexes")
UA = "iei-structure-study/0.1 (academic research)"

STATES = {"6OEM": "PRC", "6OEO": "NFC", "5ZE0": "HFC", "6OET": "STC", "1RMD": "ZDD",
          "2V88": "PHD"}   # 2V88: RAG2 PHD (논문이 PHD 모델링에 씀). 포함 범위 판정에만 사용
SEQS = {"human_RAG1": "P15918", "human_RAG2": "P55895",
        "mouse_RAG1": "P15919", "mouse_RAG2": "P21784"}


def get(url, retries=5):
    for a in range(retries):
        try:
            req = urllib.request.Request(url, headers={"User-Agent": UA})
            with urllib.request.urlopen(req, timeout=120) as r:
                return r.read()
        except urllib.error.HTTPError as e:
            if e.code == 404:
                return None
            err = e
        except Exception as e:
            err = e
        time.sleep(2 * 2 ** a)
    raise RuntimeError(f"{url}: {err}")


def entities(pdb_id):
    out, e = [], 1
    while True:
        raw = get(f"https://data.rcsb.org/rest/v1/core/polymer_entity/{pdb_id}/{e}")
        if raw is None:
            break
        d = json.loads(raw)
        c = d["rcsb_polymer_entity_container_identifiers"]
        out.append({"entity": e,
                    "description": d["rcsb_polymer_entity"].get("pdbx_description"),
                    "type": d["entity_poly"]["type"],
                    "auth_asym_ids": c.get("auth_asym_ids"),
                    "uniprot_ids": c.get("uniprot_ids")})
        e += 1
    return out


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--outdir", required=True)
    a = ap.parse_args()
    os.makedirs(CX_DIR, exist_ok=True)
    os.makedirs(a.outdir, exist_ok=True)

    meta = {"retrieved": time.strftime("%Y-%m-%d"), "structures": {}}
    for pid, state in STATES.items():
        path = os.path.join(CX_DIR, f"{pid}.cif.gz")
        if not os.path.exists(path):
            data = get(f"https://files.rcsb.org/download/{pid}.cif.gz")
            gzip.decompress(data)                      # 깨진 파일 검사
            open(path, "wb").write(data)
        ents = entities(pid)
        meta["structures"][pid] = {"state": state, "entities": ents}
        print(f"{pid} {state}: " + "; ".join(
            f"{x['description']} {x['auth_asym_ids']} {x['uniprot_ids'] or ''}" for x in ents))
    json.dump(meta, open(os.path.join(a.outdir, "complex_entities.json"), "w"),
              indent=1, ensure_ascii=False)

    with open(os.path.join(a.outdir, "rag_sequences.fasta"), "w") as f:
        for name, acc in SEQS.items():
            fa = get(f"https://rest.uniprot.org/uniprotkb/{acc}.fasta").decode()
            seq = "".join(fa.splitlines()[1:])
            f.write(f">{name}|{acc}\n{seq}\n")
            print(f"{name} {acc}: {len(seq)} aa")


if __name__ == "__main__":
    main()
