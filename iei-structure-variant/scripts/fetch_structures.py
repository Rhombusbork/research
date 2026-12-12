#!/usr/bin/env python3
"""IEI 유전자의 AlphaFold 구조만 골라 받는다. 중단·재개 안전, 병렬.

5GB 프로테옴 tar 대신 필요한 유전자(약 485개)만 받는다 — 데이터량 약 1/20.

- 이미 받은 파일은 건너뛴다 → 몇 번을 다시 돌려도 안전하다.
- 부분 파일은 .part 로 받고 완료 시에만 이름을 바꾼다 → 깨진 파일이 남지 않는다.
- UniProt 매핑은 캐시에 저장한다 → 재실행 시 API를 다시 부르지 않는다.

사용:
    python3 fetch_structures.py                 # 기본 8 병렬
    python3 fetch_structures.py --jobs 4
    python3 fetch_structures.py --status        # 진행률만 출력
"""
import argparse
import csv
import json
import os
import sys
import threading
import time
import urllib.error
import urllib.parse
import urllib.request
from concurrent.futures import ThreadPoolExecutor, as_completed

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
GENES_CSV = os.path.join(ROOT, "data", "iuis_2024_genes.csv")
OUT_DIR = os.path.join(ROOT, "data", "structures")
CACHE = os.path.join(ROOT, "data", "uniprot_cache.json")
LOG = os.path.join(ROOT, "data", "fetch_structures.log")

UA = "iei-structure-study/0.1 (academic research)"
_lock = threading.Lock()


def log(msg):
    line = f"[{time.strftime('%Y-%m-%d %H:%M:%S')}] {msg}"
    with _lock:
        print(line, flush=True)
        with open(LOG, "a", encoding="utf-8") as f:
            f.write(line + "\n")


def get(url, timeout=60):
    req = urllib.request.Request(url, headers={"User-Agent": UA})
    with urllib.request.urlopen(req, timeout=timeout) as r:
        return r.read()


class FetchError(Exception):
    """네트워크 실패. '없음'과 구분해 캐시에 남기지 않는다."""


def get_retry(url, timeout=60, retries=5):
    for a in range(retries):
        try:
            return get(url, timeout=timeout)
        except urllib.error.HTTPError as e:
            if e.code == 404:
                raise
            err = e
        except Exception as e:
            err = e
        time.sleep(2 * 2 ** a)        # 2,4,8,16,32초 — 요청 제한(429 등) 대비
    raise FetchError(f"{type(err).__name__}: {err}")


def get_json(url):
    return json.loads(get_retry(url, timeout=30).decode())


def load_genes():
    with open(GENES_CSV, encoding="utf-8") as f:
        return sorted({r["gene"] for r in csv.DictReader(f)
                       if r["gene"] and r.get("is_gene", "1") == "1"})


def load_cache():
    if os.path.exists(CACHE):
        try:
            c = json.load(open(CACHE, encoding="utf-8"))
            return {g: a for g, a in c.items() if a}   # 과거 실패(None)는 다시 조회
        except Exception:
            pass
    return {}


def save_cache(c):
    with _lock:
        tmp = CACHE + ".tmp"
        json.dump(c, open(tmp, "w", encoding="utf-8"), indent=1, ensure_ascii=False)
        os.replace(tmp, CACHE)


def resolve(gene, cache):
    """유전자 → UniProt accession (캐시 우선)."""
    if gene in cache:
        return cache[gene]
    q = urllib.parse.quote(
        f"gene_exact:{gene} AND organism_id:9606 AND reviewed:true")
    d = get_json(f"https://rest.uniprot.org/uniprotkb/search?query={q}"
                 f"&fields=accession&format=json&size=1")   # 실패 시 FetchError
    acc = d["results"][0]["primaryAccession"] if d.get("results") else None
    cache[gene] = acc                 # 응답을 받은 경우만 저장 (None = 실제로 없음)
    return acc


def fetch_one(gene, cache):
    """한 유전자의 구조를 받는다. 반환: (gene, 상태)"""
    try:
        return _fetch_one(gene, cache)
    except FetchError as e:
        return gene, f"네트워크실패_{e}"


def _fetch_one(gene, cache):
    acc = resolve(gene, cache)
    if not acc:
        return gene, "uniprot_없음"

    final = os.path.join(OUT_DIR, f"{gene}_{acc}.pdb")
    if os.path.exists(final) and os.path.getsize(final) > 1000:
        return gene, "건너뜀"

    try:
        meta = get_json(f"https://alphafold.ebi.ac.uk/api/prediction/{acc}")
    except urllib.error.HTTPError:
        return gene, "AF_메타없음"
    if not meta:
        return gene, "AF_메타없음"
    url = meta[0].get("pdbUrl")
    if not url:
        return gene, "AF_구조없음"

    part = final + ".part"
    try:
        data = get_retry(url, timeout=120)
    except urllib.error.HTTPError as e:
        return gene, f"HTTP_{e.code}"
    except Exception as e:
        return gene, f"실패_{type(e).__name__}"

    if b"\nATOM" not in data:        # v6 PDB는 REMARK가 길어 첫 ATOM이 ~10KB 뒤에 온다
        return gene, "내용이상"
    with open(part, "wb") as f:
        f.write(data)
    os.replace(part, final)          # 완료된 것만 최종 이름으로
    return gene, f"받음_{len(data)//1024}KB"


def status():
    genes = load_genes()
    done = [g for g in genes
            if any(f.startswith(g + "_") and f.endswith(".pdb")
                   for f in os.listdir(OUT_DIR))] if os.path.isdir(OUT_DIR) else []
    size = sum(os.path.getsize(os.path.join(OUT_DIR, f))
               for f in os.listdir(OUT_DIR)) if os.path.isdir(OUT_DIR) else 0
    print(f"{len(done)}/{len(genes)} 완료 · {size/1048576:.1f} MB")
    return len(done), len(genes)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--jobs", type=int, default=8)
    ap.add_argument("--status", action="store_true")
    a = ap.parse_args()

    os.makedirs(OUT_DIR, exist_ok=True)
    if a.status:
        status()
        return

    genes = load_genes()
    cache = load_cache()
    todo = [g for g in genes
            if not any(f.startswith(g + "_") and f.endswith(".pdb")
                       for f in os.listdir(OUT_DIR))]
    if not todo:
        log(f"전부 완료 ({len(genes)}개). 할 일 없음.")
        return

    log(f"대상 {len(genes)} · 남은 {len(todo)} · 병렬 {a.jobs}")
    counts, t0 = {}, time.time()
    try:
        with ThreadPoolExecutor(max_workers=a.jobs) as ex:
            futs = {ex.submit(fetch_one, g, cache): g for g in todo}
            for i, fu in enumerate(as_completed(futs), 1):
                g, st = fu.result()
                key = st.split("_")[0]
                counts[key] = counts.get(key, 0) + 1
                if i % 25 == 0 or i == len(todo):
                    save_cache(cache)
                    el = time.time() - t0
                    log(f"  {i}/{len(todo)} · {el:.0f}s · {counts}")
    except KeyboardInterrupt:
        log("중단됨. 받은 파일은 보존됨 — 다시 실행하면 이어서 받는다.")
        save_cache(cache)
        sys.exit(130)

    save_cache(cache)
    log(f"완료 {counts}")
    status()


if __name__ == "__main__":
    main()
