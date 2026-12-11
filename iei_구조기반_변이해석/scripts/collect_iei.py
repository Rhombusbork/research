#!/usr/bin/env python3
"""
IEI 유전자 → UniProt → AlphaFold 구조 메타데이터 → ClinVar 병원성 변이 수집.

표준 라이브러리만 사용한다 (micromamba 환경 없이도 돌아감).
2026-12-11에 실제 호출로 검증된 엔드포인트만 쓴다.

사용법:
    python3 collect_iei.py RAG1 RAG2
    python3 collect_iei.py --file genes.txt --out result.tsv

주의: AlphaFold 구조 파일(.pdb/.cif) 자체는 받지 않는다. URL만 수집한다.
      파일 다운로드는 EBI FTP 프로테옴 tar 또는 브라우저로 별도 진행 (연구환경-셋업.md §6).
"""
import argparse
import json
import sys
import time
import urllib.parse
import urllib.request

UA = "iei-structure-study/0.1 (research script)"
PAUSE = 0.4  # NCBI 권장: API 키 없이 초당 3회 이하


def get_json(url: str, retries: int = 3):
    """GET 후 JSON 파싱. 실패하면 None."""
    for attempt in range(retries):
        try:
            req = urllib.request.Request(url, headers={"User-Agent": UA})
            with urllib.request.urlopen(req, timeout=30) as r:
                return json.loads(r.read().decode())
        except Exception as e:
            if attempt == retries - 1:
                print(f"    [실패] {type(e).__name__}: {e}", file=sys.stderr)
                return None
            time.sleep(1.5 * (attempt + 1))
    return None


def uniprot_lookup(gene: str):
    """유전자명 → 인간 UniProt 리뷰완료(Swiss-Prot) 엔트리."""
    q = urllib.parse.quote(f'gene_exact:{gene} AND organism_id:9606 AND reviewed:true')
    url = (f"https://rest.uniprot.org/uniprotkb/search?query={q}"
           f"&fields=accession,id,gene_primary,length,protein_name&format=json&size=1")
    d = get_json(url)
    if not d or not d.get("results"):
        return None
    r = d["results"][0]
    name = (r.get("proteinDescription", {}).get("recommendedName", {})
             .get("fullName", {}).get("value"))
    return {
        "accession": r["primaryAccession"],
        "entry_name": r.get("uniProtkbId"),
        "length": r.get("sequence", {}).get("length"),
        "protein_name": name,
    }


def alphafold_lookup(accession: str):
    """UniProt accession → AlphaFold 모델 메타데이터. URL은 하드코딩하지 않고 API가 준 것을 쓴다."""
    d = get_json(f"https://alphafold.ebi.ac.uk/api/prediction/{accession}")
    if not d or not isinstance(d, list) or not d:
        return None
    m = d[0]
    return {
        "af_version": (m.get("latestVersion") or
                       str(m.get("modelCifUrl", "")).split("_v")[-1].split(".")[0]),
        "af_pdb_url": m.get("pdbUrl"),
        "af_cif_url": m.get("cifUrl"),
        "af_start": m.get("uniprotStart"),
        "af_end": m.get("uniprotEnd"),
    }


def clinvar_count(gene: str, significance: str):
    """해당 유전자에서 특정 임상적 의의를 가진 ClinVar 레코드 수."""
    term = urllib.parse.quote(f"{gene}[gene] AND {significance}[clinical_significance]")
    url = ("https://eutils.ncbi.nlm.nih.gov/entrez/eutils/esearch.fcgi"
           f"?db=clinvar&term={term}&retmode=json&retmax=0")
    d = get_json(url)
    if not d:
        return None
    try:
        return int(d["esearchresult"]["count"])
    except (KeyError, ValueError):
        return None


def collect(gene: str):
    row = {"gene": gene}
    print(f"  [{gene}] UniProt...", end="", flush=True)
    up = uniprot_lookup(gene)
    if not up:
        print(" 없음")
        row["status"] = "uniprot_not_found"
        return row
    row.update(up)
    print(f" {up['accession']} ({up['length']}aa)", end="", flush=True)

    time.sleep(PAUSE)
    print(" | AlphaFold...", end="", flush=True)
    af = alphafold_lookup(up["accession"])
    if af:
        row.update(af)
        print(f" v{af['af_version']}", end="", flush=True)
    else:
        print(" 없음", end="", flush=True)

    time.sleep(PAUSE)
    print(" | ClinVar...", end="", flush=True)
    row["clinvar_pathogenic"] = clinvar_count(gene, "pathogenic")
    time.sleep(PAUSE)
    row["clinvar_benign"] = clinvar_count(gene, "benign")
    print(f" 병원성 {row['clinvar_pathogenic']} / 양성 {row['clinvar_benign']}")

    row["status"] = "ok"
    return row


COLUMNS = ["gene", "accession", "entry_name", "length", "protein_name",
           "af_version", "af_start", "af_end",
           "clinvar_pathogenic", "clinvar_benign",
           "af_pdb_url", "af_cif_url", "status"]


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("genes", nargs="*", help="유전자 심볼")
    ap.add_argument("--file", help="한 줄에 유전자 하나씩 적힌 파일")
    ap.add_argument("--out", help="결과 TSV 경로 (없으면 표준출력 요약만)")
    a = ap.parse_args()

    genes = list(a.genes)
    if a.file:
        with open(a.file) as f:
            genes += [ln.strip() for ln in f
                      if ln.strip() and not ln.startswith("#")]
    if not genes:
        ap.error("유전자를 인자나 --file 로 주세요")

    print(f"수집 대상 {len(genes)}개\n")
    rows = [collect(g) for g in genes]

    ok = [r for r in rows if r.get("status") == "ok"]
    with_af = [r for r in ok if r.get("af_pdb_url")]
    print(f"\n{'='*52}")
    print(f"성공 {len(ok)}/{len(genes)} · AlphaFold 구조 있음 {len(with_af)}")
    tot = sum(r["clinvar_pathogenic"] for r in ok
              if isinstance(r.get("clinvar_pathogenic"), int))
    print(f"병원성 변이 합계: {tot}")

    if a.out:
        with open(a.out, "w") as f:
            f.write("\t".join(COLUMNS) + "\n")
            for r in rows:
                f.write("\t".join(str(r.get(c, "")) for c in COLUMNS) + "\n")
        print(f"저장: {a.out}")


if __name__ == "__main__":
    main()
