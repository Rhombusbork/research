#!/usr/bin/env python3
"""0단계 공백 검증: 선행연구 원문을 공개 API로 받아 본문 텍스트로 저장한다.

왜 스크립트인가: bioRxiv는 자동 조회에 403, PMC 웹페이지는 reCAPTCHA를 돌려준다
(2026-12-13 web-fetch 4건 전부 실패). 공개 REST API는 막히지 않고, 호출이 파일로 남는다.

경로
  PMC efetch            https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=<번호>&rettype=xml
  Europe PMC fullText   https://www.ebi.ac.uk/europepmc/webservices/rest/<PMCID>/fullTextXML
  bioRxiv 상세           https://api.biorxiv.org/details/biorxiv/<DOI>
  bioRxiv PDF           https://www.biorxiv.org/content/<DOI>v1.full.pdf  (웹페이지는 403이지만 PDF는 받힌다)
  Semantic Scholar      https://api.semanticscholar.org/graph/v1/paper/DOI:<DOI>?fields=...

사용:
    python3 scripts/fetch_prior_fulltext.py --outdir results/2026-12-13_prior-art-fulltext
"""
import argparse
import json
import os
import re
import subprocess
import time
import urllib.error
import urllib.parse
import urllib.request

UA = "iei-structure-study/0.1 (academic research)"
EPMC = "https://www.ebi.ac.uk/europepmc/webservices/rest"

TARGETS = [
    {"key": "janes2024", "doi": "10.1101/2024.05.29.596373", "pmcid": "11160786",
     "note": "Jänes 2024 프리프린트. AF2 복합체 약 50만 개, 기전 주석 웹 자원"},
    {"key": "varland2025", "doi": None, "pmcid": "12816909",
     "note": "Guzmán-Vega 2025 VarLand, J Biol Chem. 질병 범주별 구조 특징"},
    {"key": "pfes2026", "doi": "10.64898/2026.05.26.726248", "pmcid": None, "biorxiv_pdf": True,
     "note": "PFES 2026 프리프린트. 특징 103개, 기능 범주 20개, GOF–PPI 농축"},
    {"key": "salnikova2021", "doi": None, "pmid": "34272616", "pmcid": None,
     "note": "Salnikova 2021 Hum Genet. PID 유전자 변이 개관 (비공개 접근)"},
]


def get(url, timeout=90):
    req = urllib.request.Request(url, headers={"User-Agent": UA})
    with urllib.request.urlopen(req, timeout=timeout) as r:
        return r.read()


def try_get(url):
    try:
        return get(url), None
    except urllib.error.HTTPError as e:
        return None, f"HTTP {e.code}"
    except Exception as e:
        return None, f"{type(e).__name__}: {e}"


def xml_to_text(xml):
    """JATS XML → 읽을 수 있는 평문. 절 제목은 유지한다."""
    s = xml.decode("utf-8", "replace")
    s = re.sub(r"<(ref-list|back|fig|table-wrap|graphic|inline-formula|disp-formula)\b.*?</\1>",
               " ", s, flags=re.S)
    s = re.sub(r"<title>(.*?)</title>", r"\n\n## \1\n", s, flags=re.S)
    s = re.sub(r"</(p|sec|abstract|caption)>", "\n", s)
    s = re.sub(r"<[^>]+>", " ", s)
    s = (s.replace("&lt;", "<").replace("&gt;", ">").replace("&amp;", "&")
          .replace("&#x000a0;", " ").replace("&#x02009;", " "))
    s = re.sub(r"[ \t]+", " ", s)
    s = re.sub(r"\n\s*\n\s*\n+", "\n\n", s)
    return s.strip()


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--outdir", required=True)
    a = ap.parse_args()
    os.makedirs(a.outdir, exist_ok=True)
    a_outdir = a.outdir
    log = []
    for t in TARGETS:
        k = t["key"]
        got, how, err = None, None, []
        if t.get("pmcid"):
            for how_, url in (
                ("europepmc_fullTextXML", f"{EPMC}/PMC{t['pmcid']}/fullTextXML"),
                ("pmc_efetch", "https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi"
                               f"?db=pmc&id={t['pmcid']}&rettype=xml")):
                b, e = try_get(url)
                if b and len(b) > 20000 and b"<body" in b:
                    got, how = b, how_
                    break
                err.append(f"{how_}: {e or str(len(b or b'')) + ' bytes, 본문 없음'}")
                time.sleep(1)
        if got is None and t.get("biorxiv_pdf"):
            # bioRxiv 웹페이지는 자동 조회에 403을 주지만 PDF는 준다 (2026-12-13 확인).
            # 내려받은 PDF는 신뢰하지 않는 입력이므로 별도 폴더에 두고 pdftotext로만 읽는다.
            raw = os.path.join(a_outdir, "_pdf")
            os.makedirs(raw, exist_ok=True)
            pdf = os.path.join(raw, f"{k}.pdf")
            b_, e = try_get(f"https://www.biorxiv.org/content/{t['doi']}v1.full.pdf")
            if b_ and b_[:4] == b"%PDF":
                open(pdf, "wb").write(b_)
                txt = os.path.join(raw, f"{k}.pdftotext")
                rc = subprocess.run(["pdftotext", "-layout", pdf, txt],
                                    capture_output=True).returncode
                if rc == 0 and os.path.exists(txt):
                    got, how = open(txt, "rb").read(), "biorxiv_pdf+pdftotext"
                else:
                    err.append("pdftotext 실패 (poppler-utils 필요)")
            else:
                err.append(f"biorxiv_pdf: {e or 'PDF 아님'}")
        if got is None and t.get("doi"):
            b, e = try_get("https://api.biorxiv.org/details/biorxiv/"
                           + urllib.parse.quote(t["doi"], safe=""))
            if b:
                try:
                    d = json.loads(b)
                    open(os.path.join(a.outdir, f"{k}_biorxiv_meta.json"), "wb").write(b)
                    coll = d.get("collection") or []
                    if coll and coll[-1].get("abstract"):
                        got = coll[-1]["abstract"].encode()
                        how = "biorxiv_api_abstract_only"
                except Exception as e2:
                    err.append(f"biorxiv_api: {type(e2).__name__}: {e2}")
            else:
                err.append(f"biorxiv_api: {e}")
        if got is None:
            b, e = try_get("https://api.semanticscholar.org/graph/v1/paper/"
                           f"DOI:{t['doi']}?fields=title,abstract,openAccessPdf"
                           if t.get("doi") else
                           f"https://api.semanticscholar.org/graph/v1/paper/PMID:{t.get('pmid')}"
                           "?fields=title,abstract,openAccessPdf")
            if b:
                d = json.loads(b)
                if d.get("abstract"):
                    got, how = d["abstract"].encode(), "semanticscholar_abstract_only"
                open(os.path.join(a.outdir, f"{k}_s2.json"), "wb").write(b)
            else:
                err.append(f"semanticscholar: {e}")
        if got is None:
            # 마지막 수단: Europe PMC 초록 (구독 장벽 논문은 여기까지가 공개 범위다)
            q = (f'DOI:"{t["doi"]}"' if t.get("doi") else
                 f'EXT_ID:{t["pmid"]} AND SRC:MED' if t.get("pmid") else None)
            if q:
                b_, e = try_get(f"{EPMC}/search?" + urllib.parse.urlencode(
                    {"query": q, "resultType": "core", "format": "json", "pageSize": 1}))
                if b_:
                    r = json.loads(b_).get("resultList", {}).get("result", [])
                    if r and r[0].get("abstractText"):
                        got, how = r[0]["abstractText"].encode(), "europepmc_abstract_only"
                    else:
                        err.append("europepmc: 초록 없음")
                else:
                    err.append(f"europepmc_abstract: {e}")
        if got is None:
            log.append({"key": k, "status": "FAILED", "errors": err, "note": t["note"]})
            print(f"[{k}] 실패: {err}", flush=True)
            continue
        text = xml_to_text(got) if got.lstrip().startswith(b"<") else got.decode("utf-8", "replace")
        p = os.path.join(a.outdir, f"{k}.txt")
        open(p, "w", encoding="utf-8").write(text)
        log.append({"key": k, "status": "ok", "route": how, "chars": len(text),
                    "errors": err, "note": t["note"]})
        print(f"[{k}] {how} · {len(text):,}자 → {p}", flush=True)
        time.sleep(1)
    json.dump(log, open(os.path.join(a.outdir, "fetch_log.json"), "w"),
              indent=1, ensure_ascii=False)
    print("저장:", os.path.join(a.outdir, "fetch_log.json"))


if __name__ == "__main__":
    main()
