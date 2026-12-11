#!/usr/bin/env python3
"""교차감사 남은 작업 #1: PK-DB 13편의 PMID를 PK-DB 메타데이터에서 직접 받아 CPIC 근거와 교집합을 다시 잰다.

이전 circularity_check.py는 '저자명+연도'로 PubMed를 검색해 PMID를 추정했고, 위양성 1건을 냈다.
여기서는 PK-DB /studies/ 응답의 reference 필드(PubMed ID)를 그대로 쓴다.

세는 것:
  A) PK-DB CYP2D6 유전형 연구 13편 -> PK-DB가 기록한 PMID (추정 없음)
  B) CPIC CYP2D6 citations PMID — 두 분모: 대립유전자 전체(208행) / 활성값 보유 행(연구 02가 쓰는 집합)
  C) A ∩ B, 그리고 교집합 논문이 근거인 대립유전자가 PK-DB 유전형 행에 실제로 나오는지

사용 (워크트리 루트에서):
  .venv/bin/python studies/02_cyp2d6_activity_system/work/scripts/circularity_pmid_exact.py
"""
import collections, csv, json, pathlib, re, sys, urllib.parse

sys.path.insert(0, str(pathlib.Path(__file__).parent))
from pkdb import get, BASE  # noqa: E402
from circularity_check import pkdb_studies, jget, CPIC, PKDB  # noqa: E402

OUT = pathlib.Path("studies/02_cyp2d6_activity_system/work/results/2026-12-11_cross_audit")


def study_meta(name):
    q = urllib.parse.urlencode({"format": "json", "name": name})
    d = get(f"{BASE}studies/?{q}")
    rows = []
    if d:
        dat = d.get("data")
        rows = dat.get("data", []) if isinstance(dat, dict) else (dat or [])
    rows = [r for r in rows if r.get("name") == name] or rows
    return rows[0] if rows else None


def find_pmid(meta):
    """reference 필드 구조가 문서화돼 있지 않아 pmid/pubmed 키를 재귀로 찾는다."""
    hits = []
    def walk(o, path=""):
        if isinstance(o, dict):
            for k, v in o.items():
                p = f"{path}.{k}"
                if re.search(r"pmid|pubmed|reference", k, re.I) and isinstance(v, (str, int)) and re.fullmatch(r"\d{6,9}", str(v)):
                    hits.append((p, str(v)))
                walk(v, p)
        elif isinstance(o, list):
            for i, v in enumerate(o):
                walk(v, f"{path}[{i}]")
    walk(meta)
    return hits


def pkdb_alleles_by_study():
    """PK-DB 유전형 행에 나온 대립유전자 표기(*N)를 연구별로."""
    out = collections.defaultdict(set)
    with PKDB.open(encoding="utf-8", errors="replace") as f:
        for row in csv.DictReader(f, delimiter="\t"):
            mt = (row.get("measurement_type") or "").lower()
            if "cyp2d6" in mt and "genotype" in mt:
                txt = " ".join(str(v) for v in row.values())
                for a in re.findall(r"\*\d+[A-Za-z]?", txt):
                    out[row["study_name"]].add(a)
    return out


def main():
    st = pkdb_studies()
    print(f"PK-DB CYP2D6 유전형 연구: {len(st)}편\n")
    pk = {}
    raw = {}
    for name in sorted(st):
        m = study_meta(name)
        raw[name] = m
        hits = find_pmid(m) if m else []
        pmids = sorted({v for _, v in hits})
        pk[name] = pmids
        where = ",".join(sorted({p for p, _ in hits})) or "-"
        print(f"  {name:<16} PMID {' '.join(pmids) or '없음':<20} (필드 {where})")
    (OUT / "pkdb_study_meta.json").write_text(json.dumps(raw, ensure_ascii=False, indent=1))

    rows = jget(f"{CPIC}/allele?genesymbol=eq.CYP2D6&select=name,activityvalue,strength,citations,findings")
    cit = collections.defaultdict(list)
    for r in rows:
        for c in (r.get("citations") or []):
            cit[str(c)].append(r["name"])
    av_rows = [r for r in rows if r.get("activityvalue") not in (None, "", "n/a")]
    cit_av = {str(c) for r in av_rows for c in (r.get("citations") or [])}
    print(f"\nCPIC CYP2D6 citations PMID: 전체 {len(rows)}행 -> {len(cit)}종 · "
          f"활성값 보유 {len(av_rows)}행 -> {len(cit_av)}종")

    used = pkdb_alleles_by_study()
    print("\n=== 교집합 (PK-DB 정답지 논문 = CPIC 활성값 근거 논문)")
    n = 0
    for name, pmids in pk.items():
        for p in pmids:
            if p in cit:
                n += 1
                al = sorted(cit[p])
                inpk = sorted(set(al) & used.get(name, set()))
                print(f"  {name} PMID {p} -> CPIC 대립유전자 {len(al)}개 {' '.join(al)}; "
                      f"그중 이 연구 유전형 행에 나온 것: {' '.join(inpk) or '없음'}")
    if not n:
        print("  없음")
    allpk = {p for v in pk.values() for p in v}
    print(f"활성값 보유 행 기준 교집합: {len(allpk & cit_av)}건")

    print("\n=== 기질 수준 확인용 findings 원문 (PK-DB와 기질이 겹친다고 적힌 대립유전자)")
    for r in rows:
        if r["name"] in ("*35", "*29"):
            print(f"\n[{r['name']}] av={r.get('activityvalue')} strength={r.get('strength')} "
                  f"citations={' '.join(map(str, r.get('citations') or []))}")
            print(r.get("findings") or "(없음)")

    missing = [k for k, v in pk.items() if not v]
    print(f"\n교집합 {n}건 · PMID 확보 {len(pk) - len(missing)}/{len(pk)}편"
          + (f" · 미확보: {' '.join(missing)}" if missing else ""))


if __name__ == "__main__":
    main()
