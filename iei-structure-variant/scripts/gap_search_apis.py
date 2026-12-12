#!/usr/bin/env python3
"""0단계 공백 검증의 우회 검색: Europe PMC(본문·프리프린트) + Semantic Scholar(인용 추적). 표준 라이브러리만.

Undermind는 OAuth 로그인 계정이 있어야 하고, 약관상 공식 통합(MCP) 밖의 자동 질의를 금지한다.
그래서 공개 API로 같은 질문에 접근한다.
  A. Europe PMC 검색 (PubMed + PMC 전문 + bioRxiv/medRxiv 등 프리프린트)
  B. Semantic Scholar 정방향 인용: 핵심 선행연구를 인용한 논문 중 면역/IEI 관련
결과를 합쳐 중복을 없애고, 제목·초록 키워드로 1차 선별한 표를 만든다. 최종 판정은 사람이 읽고 한다.

사용:
    python3 gap_search_apis.py --outdir results/<날짜>_gap-search-apis
"""
import argparse
import csv
import json
import os
import re
import time
import urllib.parse
import urllib.request

UA = "iei-structure-study/0.1 (academic research)"

EPMC_QUERIES = {
    "E1_iei_structure_variants":
        '("inborn errors of immunity" OR "primary immunodeficiency" OR "primary immunodeficiencies") '
        'AND (AlphaFold OR "protein structure" OR "structural analysis" OR "3D structure") '
        'AND (missense OR "pathogenic variants") AND (PUB_YEAR:[2020 TO 2026])',
    "E2_iuis_panel_structure":
        '(IUIS OR "IEI genes" OR "PID genes" OR "immunodeficiency genes") '
        'AND (AlphaFold OR "structural" OR "protein structure") AND (ClinVar OR missense) '
        'AND (PUB_YEAR:[2020 TO 2026])',
    "E3_iei_interface":
        '("inborn errors of immunity" OR "primary immunodeficiency" OR immunodeficiency) '
        'AND ("protein-protein interface" OR "interaction interface" OR "binding interface") '
        'AND (ClinVar OR "pathogenic missense") AND (PUB_YEAR:[2020 TO 2026])',
    "E4_iei_gof_lof_structure":
        '("inborn errors of immunity" OR "primary immunodeficiency") '
        'AND ("gain-of-function" AND "loss-of-function") AND ("protein structure" OR AlphaFold OR structural) '
        'AND (genes OR panel) AND (PUB_YEAR:[2020 TO 2026])',
    "E5_preprints":
        '(SRC:PPR) AND ("inborn errors of immunity" OR immunodeficiency) '
        'AND (AlphaFold OR "protein structure" OR structural) AND (missense OR variants)',
}

# 인용을 추적할 핵심 선행연구 (DOI)
ANCHORS = {
    "Haque2023_RAG": "10.1016/j.isci.2023.108040",
    "VarLand2025": "10.1016/j.jbc.2025.111071",
    "Badonyi2025_mLOF": "10.1038/s41467-025-63234-3",
    "Gerasimavicius2022": "10.1038/s41467-022-31686-6",
    "Janes2024": "10.1101/2024.05.29.596373",
    "Porfireva2025_PID": "10.3389/fimmu.2025.1492751",
    "IUIS2024": "10.70962/jhi.20250003",
}

IMM = re.compile(r"immun|IEI\b|\bPID\b|\bSCID\b|IUIS", re.I)
STRUCT = re.compile(r"alphafold|protein structure|structural|3D|interface|structure-based", re.I)
PANEL = re.compile(r"\bgenes\b|panel|proteome|systematic|large-scale|\d{2,4} (genes|proteins)", re.I)


def get(url, retries=5):
    for a in range(retries):
        try:
            req = urllib.request.Request(url, headers={"User-Agent": UA})
            with urllib.request.urlopen(req, timeout=120) as r:
                return json.loads(r.read())
        except urllib.error.HTTPError as e:
            if e.code == 404:
                return None
            err = e
        except Exception as e:
            err = e
        time.sleep(3 * 2 ** a)                 # S2 무인증 요청 제한(429) 대비
    raise RuntimeError(f"{url[:120]}: {err}")


def epmc(query, max_n=300):
    out, cursor = [], "*"
    while len(out) < max_n:
        u = ("https://www.ebi.ac.uk/europepmc/webservices/rest/search?format=json&resultType=core"
             f"&pageSize=100&cursorMark={urllib.parse.quote(cursor)}&query={urllib.parse.quote(query)}")
        d = get(u)
        res = d.get("resultList", {}).get("result", [])
        out += res
        nxt = d.get("nextCursorMark")
        if not res or not nxt or nxt == cursor:
            break
        cursor = nxt
        time.sleep(0.3)
    return d.get("hitCount", 0), out[:max_n]


def s2_citations(doi):
    out, off = [], 0
    while True:
        u = (f"https://api.semanticscholar.org/graph/v1/paper/DOI:{urllib.parse.quote(doi)}/citations"
             f"?fields=title,year,abstract,externalIds,venue&limit=1000&offset={off}")
        d = get(u)
        if not d:
            return None
        data = d.get("data", [])
        out += [x["citingPaper"] for x in data]
        if "next" not in d or not data:
            break
        off = d["next"]
        time.sleep(1.5)
    return out


def norm(t):
    return re.sub(r"\W+", " ", (t or "").lower()).strip()


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--outdir", required=True)
    a = ap.parse_args()
    os.makedirs(a.outdir, exist_ok=True)
    raw_path = os.path.join(a.outdir, "raw.json")
    raw = json.load(open(raw_path)) if os.path.exists(raw_path) else {"epmc": {}, "s2": {}}

    for k, q in EPMC_QUERIES.items():
        if k not in raw["epmc"]:
            hit, res = epmc(q)
            raw["epmc"][k] = {"query": q, "hitCount": hit, "results": [
                {"title": r.get("title"), "year": r.get("pubYear"), "doi": r.get("doi"),
                 "pmid": r.get("pmid"), "source": r.get("source"),
                 "journal": (r.get("journalInfo") or {}).get("journal", {}).get("title")
                            or r.get("bookOrReportDetails", {}).get("publisher"),
                 "abstract": r.get("abstractText")} for r in res]}
            json.dump(raw, open(raw_path, "w"))
        print(f"[EuropePMC] {k}: hitCount {raw['epmc'][k]['hitCount']} · 받음 {len(raw['epmc'][k]['results'])}")

    for k, doi in ANCHORS.items():
        if k not in raw["s2"]:
            c = s2_citations(doi)
            raw["s2"][k] = {"doi": doi, "citing": c}
            json.dump(raw, open(raw_path, "w"))
            time.sleep(2)
        c = raw["s2"][k]["citing"]
        print(f"[S2 인용] {k}: " + ("논문 못 찾음" if c is None else f"인용 논문 {len(c)}"))
    raw["retrieved"] = raw.get("retrieved") or time.strftime("%Y-%m-%d")
    json.dump(raw, open(raw_path, "w"))

    # 합치기 + 1차 선별
    recs = {}
    for k, v in raw["epmc"].items():
        for r in v["results"]:
            key = (r.get("doi") or "").lower() or norm(r["title"])
            e = recs.setdefault(key, {**r, "found_by": set()})
            e["found_by"].add(k)
    for k, v in raw["s2"].items():
        for p in v["citing"] or []:
            ext = p.get("externalIds") or {}
            doi = (ext.get("DOI") or "").lower()
            key = doi or norm(p.get("title"))
            e = recs.setdefault(key, {"title": p.get("title"), "year": p.get("year"), "doi": doi,
                                      "pmid": ext.get("PubMed"), "source": "S2", "journal": p.get("venue"),
                                      "abstract": p.get("abstract"), "found_by": set()})
            e["found_by"].add(f"cites:{k}")
            if not e.get("abstract") and p.get("abstract"):
                e["abstract"] = p["abstract"]
    rows = []
    for key, r in recs.items():
        txt = f"{r.get('title') or ''} {r.get('abstract') or ''}"
        r["imm"], r["struct"], r["panel"] = bool(IMM.search(txt)), bool(STRUCT.search(txt)), bool(PANEL.search(txt))
        r["flag"] = r["imm"] and r["struct"] and r["panel"]
        rows.append(r)
    out = os.path.join(a.outdir, "candidates.tsv")
    cols = ["flag", "imm", "struct", "panel", "year", "title", "journal", "doi", "pmid", "found_by"]
    with open(out, "w", newline="", encoding="utf-8") as f:
        w = csv.writer(f, delimiter="\t")
        w.writerow(cols)
        for r in sorted(rows, key=lambda r: (not r["flag"], -(int(r.get("year") or 0)))):
            w.writerow([int(r["flag"]), int(r["imm"]), int(r["struct"]), int(r["panel"]), r.get("year"),
                        (r.get("title") or "").replace("\t", " "), r.get("journal") or "", r.get("doi") or "",
                        r.get("pmid") or "", ";".join(sorted(r["found_by"]))])
    print(f"고유 문헌 {len(rows)} · 1차 선별(면역 ∧ 구조 ∧ 다유전자 키워드) {sum(r['flag'] for r in rows)}")
    print(f"저장: {out}, {raw_path}")


if __name__ == "__main__":
    main()


# ---------- 2차 선별 (2026-12-12 추가: 1차 키워드가 '유전체 구조 변이' 등을 잘못 잡음) ----------
PROT_STRUCT = re.compile(r"alphafold|protein structur|3D structur|structural (analysis|model|bioinformatic|"
                         r"mapping|landscape|context|interpretation)|structure-based|protein[- ]protein interface|"
                         r"binding interface|interaction interface", re.I)
GENOMIC_SV = re.compile(r"structural variant|structural variation|copy number", re.I)
SMALL_ANCHORS = {"Haque2023_RAG", "VarLand2025", "Badonyi2025_mLOF", "Janes2024", "Porfireva2025_PID"}


def screen2(outdir):
    raw = json.load(open(os.path.join(outdir, "raw.json")))
    recs = {}

    def add(key, r, tag):
        e = recs.setdefault(key, {**r, "found_by": set()})
        e["found_by"].add(tag)
        if not e.get("abstract") and r.get("abstract"):
            e["abstract"] = r["abstract"]
    for k, v in raw["epmc"].items():
        for r in v["results"]:
            add((r.get("doi") or "").lower() or norm(r["title"]), r, k)
    for k, v in raw["s2"].items():
        for p in v["citing"] or []:
            ext = p.get("externalIds") or {}
            doi = (ext.get("DOI") or "").lower()
            add(doi or norm(p.get("title")),
                {"title": p.get("title"), "year": p.get("year"), "doi": doi, "pmid": ext.get("PubMed"),
                 "journal": p.get("venue"), "abstract": p.get("abstract")}, f"cites:{k}")
    out = []
    for r in recs.values():
        title = r.get("title") or ""
        txt = f"{title} {r.get('abstract') or ''}"
        small = any(t.split(":")[1] in SMALL_ANCHORS for t in r["found_by"] if t.startswith("cites:"))
        hit = (IMM.search(txt) and PROT_STRUCT.search(txt) and not GENOMIC_SV.search(title))
        if small or hit:
            out.append({"reason": "small_anchor_citer" if small else "imm+protein_structure",
                        "year": r.get("year"), "title": re.sub(r"<[^>]+>|&lt;.*?&gt;", "", title),
                        "journal": r.get("journal") or "", "doi": r.get("doi") or "",
                        "found_by": ";".join(sorted(r["found_by"])),
                        "abstract": (r.get("abstract") or "").replace("\n", " ").replace("\t", " ")})
    path = os.path.join(outdir, "screen2.tsv")
    with open(path, "w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=list(out[0].keys()), delimiter="\t")
        w.writeheader()
        w.writerows(sorted(out, key=lambda r: (r["reason"], -(int(r["year"] or 0)))))
    print(f"[2차 선별] {len(out)}건 (소규모 앵커 인용 {sum(r['reason'] == 'small_anchor_citer' for r in out)}, "
          f"면역∧단백질구조 {sum(r['reason'] != 'small_anchor_citer' for r in out)}) → {path}")


if __name__ == "__main__" and os.environ.get("SCREEN2"):
    import sys
    screen2(sys.argv[sys.argv.index("--outdir") + 1])


# ---------- 핵심 문헌 초록 조회 (2026-12-12 추가) ----------
KEY_DOIS = ["10.21203/rs.3.rs-9451647/v1", "10.64898/2026.06.05.729843",
            "10.64898/2026.05.26.726248", "10.1038/s41588-026-02763-z"]


def key_abstracts(outdir):
    out = {}
    for doi in KEY_DOIS:
        d = get("https://www.ebi.ac.uk/europepmc/webservices/rest/search?format=json&resultType=core&query="
                + urllib.parse.quote(f'DOI:"{doi}"'))
        res = (d or {}).get("resultList", {}).get("result", [])
        r = res[0] if res else {}
        out[doi] = {"title": r.get("title"), "abstract": r.get("abstractText"),
                    "authors": r.get("authorString"), "source": r.get("source"), "year": r.get("pubYear")}
        if not r.get("abstractText"):        # Europe PMC에 없으면 Crossref
            c = get(f"https://api.crossref.org/works/{urllib.parse.quote(doi)}")
            m = (c or {}).get("message", {})
            out[doi]["title"] = out[doi]["title"] or (m.get("title") or [None])[0]
            out[doi]["abstract"] = re.sub(r"<[^>]+>", " ", m.get("abstract") or "") or None
            out[doi]["authors"] = out[doi]["authors"] or ", ".join(
                f"{a.get('family','')}" for a in (m.get("author") or [])[:6])
        time.sleep(0.5)
    json.dump(out, open(os.path.join(outdir, "key_abstracts.json"), "w"), indent=1, ensure_ascii=False)
    for doi, v in out.items():
        print(f"## {v['title']} ({v['year']}) [{v['source']}] doi:{doi}\n   {v['authors']}\n   "
              f"{(v['abstract'] or '(초록 없음)')[:1800]}\n")


if __name__ == "__main__" and os.environ.get("KEYABS"):
    import sys
    key_abstracts(sys.argv[sys.argv.index("--outdir") + 1])
