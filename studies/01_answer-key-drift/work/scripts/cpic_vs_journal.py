#!/usr/bin/env python3
"""다음 단계 — "CPIC 답지가 저널보다 빠르다"를 **사건 1건에서 전수로** 넓혀 검정한다.

종전 근거는 2023-04-12 SSRI 한 건이었다(PubMed 등재 2일 뒤 표가 움직였고, 저널 전자출판보다
7주 빨랐다). 한 건으로는 순서가 우연인지 규칙인지 모른다. 여기서는 CPIC 가이드라인 논문 전부를
놓고 같은 비교를 한다.

설계:
  · 가이드라인 ↔ 논문: CPIC API `publication.guidelineid`. 가이드라인 ↔ 약물: `drug.guidelineid`.
  · 표가 움직인 날: 그 가이드라인에 속한 약물의 권고 파일에서 **내용이 바뀐 릴리스**
    (rec_change_dates.tsv 의 rec_changed>0 또는 class_changed>0). 키 추가·삭제만 있는 릴리스는
    제외한다 — 약물 추가는 가이드라인 개정이 아닐 수 있다.
  · 논문 날짜: PubMed efetch 의 PubMedPubDate(entrez/pubmed/medline)와 ArticleDate(전자출판),
    그리고 History 의 accepted.
  · 짝짓기: 전자출판일(없으면 PubMed 등재일) 기준 ±365일 안에서 **가장 가까운** 표 변경일.
    여러 약물이 같은 날 바뀌면 한 사건으로 센다.

한계(출력에 같이 찍는다): 권고 파일 이력은 2020-10-01 ~ 2026-10-26 구간만 있다. 그 밖의 논문은
검정 대상에서 빠진다. 짝짓기는 날짜 근접이지 인과가 아니다 — 같은 창에 다른 사유의 릴리스가 있으면
잘못 붙을 수 있다. 그래서 짝지은 표 변경일의 약물 목록을 전부 출력해 사람이 볼 수 있게 한다.

실행: .venv/bin/python -I -u scripts/cpic_vs_journal.py \
        --changes results/2026-12-13_change-dates-all/rec_change_dates.tsv --out <결과폴더>
"""
import argparse, collections, csv, datetime as dt, json, pathlib, re, statistics, sys
import urllib.parse, urllib.request, xml.etree.ElementTree as ET

CPIC = "https://api.cpicpgx.org/v1"
EUTILS = "https://eutils.ncbi.nlm.nih.gov/entrez/eutils"
UA = {"User-Agent": "research-answer-key-drift/1.0"}


def get(url):
    with urllib.request.urlopen(urllib.request.Request(url, headers=UA), timeout=90) as r:
        return r.read()


def api(path, step=5000):
    out, off = [], 0
    sep = "&" if "?" in path else "?"
    while True:
        chunk = json.loads(get(f"{CPIC}/{path}{sep}limit={step}&offset={off}"))
        out += chunk
        if len(chunk) < step:
            return out
        off += step


def text(el, path):
    x = el.find(path)
    return "".join(x.itertext()).strip() if x is not None else ""


def d(y, m, day):
    try:
        return dt.date(int(y), int(m or 1), int(day or 1))
    except (ValueError, TypeError):
        return None


def pubmed_dates(pmids):
    """{pmid: {'entrez':date,'pubmed':date,'medline':date,'epub':date,'accepted':date,'title':..}}"""
    out = {}
    for i in range(0, len(pmids), 50):
        q = urllib.parse.urlencode({"db": "pubmed", "id": ",".join(pmids[i:i + 50]),
                                    "retmode": "xml"})
        root = ET.fromstring(get(f"{EUTILS}/efetch.fcgi?{q}"))
        for art in root.findall(".//PubmedArticle"):
            pmid = text(art, ".//PMID")
            rec = {"title": text(art, ".//ArticleTitle"),
                   "journal": text(art, ".//Journal/ISOAbbreviation")}
            for pd in art.findall(".//PubMedPubDate"):
                rec[pd.get("PubStatus")] = d(text(pd, "Year"), text(pd, "Month"), text(pd, "Day"))
            ad = art.find(".//ArticleDate")
            rec["epub"] = d(text(ad, "Year"), text(ad, "Month"), text(ad, "Day")) if ad is not None else None
            out[pmid] = rec
    return out


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--changes", required=True, help="rec_change_dates.tsv (전 약물)")
    ap.add_argument("--out", required=True)
    ap.add_argument("--window", type=int, default=365)
    a = ap.parse_args()
    out = pathlib.Path(a.out); out.mkdir(parents=True, exist_ok=True)

    guides = {g["id"]: g["name"] for g in api("guideline?select=*")}
    drugs_of = collections.defaultdict(set)
    for dr in api("drug?select=*"):
        if dr.get("guidelineid"):
            drugs_of[dr["guidelineid"]].add(dr["name"].lower())
    pubs = collections.defaultdict(list)
    for p in api("publication?select=*"):
        if p.get("guidelineid") and p.get("pmid"):
            pubs[p["guidelineid"]].append(p)

    # 표가 **내용** 때문에 움직인 날: 약물별 릴리스
    chg = collections.defaultdict(set)      # drug -> {date}
    cls_chg = collections.defaultdict(set)  # drug -> {date}  (권고등급까지 바뀐 것)
    with open(a.changes) as f:
        for r in csv.DictReader(f, delimiter="\t"):
            if int(r["rec_changed"]) or int(r["class_changed"]):
                chg[r["drug"].lower()].add(r["to_date"])
            if int(r["class_changed"]):
                cls_chg[r["drug"].lower()].add(r["to_date"])
    file_dates = sorted({x for s in chg.values() for x in s})
    print(f"내용이 바뀐 (약물×릴리스) {sum(len(v) for v in chg.values())}건 · 약물 {len(chg)}개 · "
          f"릴리스 {len(file_dates)}개 ({file_dates[0]} ~ {file_dates[-1]})")

    # 권고 파일이 **처음 등장한** 날 (신설 가이드라인용)
    rec_art = {r["filename"].replace(" recommendation.xlsx", "").lower(): r["id"]
               for r in api("file_artifact?select=*") if r["type"] == "RECOMMENDATION"}
    hist_by_id = collections.defaultdict(set)
    for h in api("file_artifact_history?select=*"):
        hist_by_id[h["fileid"]].add(h["changedate"][:10])
    first_date = {dg: dt.date.fromisoformat(min(hist_by_id[i]))
                  for dg, i in rec_art.items() if hist_by_id.get(i)}

    all_pmids = [p["pmid"] for v in pubs.values() for p in v]
    meta = pubmed_dates(sorted(set(all_pmids)))
    print(f"가이드라인 연결 논문 {len(all_pmids)}건 · PubMed 레코드 {len(meta)}건 수신\n")

    # 권고 파일 이력의 구간 — 이 밖의 논문은 검정 불가
    hist_lo, hist_hi = dt.date(2020, 10, 1), dt.date(2026, 10, 26)

    rows, skipped = [], []
    for gid, plist in sorted(pubs.items(), key=lambda kv: guides.get(kv[0], "")):
        gname = guides.get(gid, str(gid))
        gdrugs = drugs_of.get(gid, set())
        for p in sorted(plist, key=lambda x: -(x.get("year") or 0)):
            m = meta.get(p["pmid"])
            if not m:
                skipped.append([gname, p["pmid"], "PubMed 레코드 없음"]); continue
            anchor = m.get("epub") or m.get("pubmed") or m.get("entrez")
            if anchor is None:
                skipped.append([gname, p["pmid"], "날짜 없음"]); continue
            if not (hist_lo <= anchor <= hist_hi):
                skipped.append([gname, p["pmid"], f"파일 이력 구간 밖 ({anchor})"]); continue
            cands = []
            for drug in gdrugs:
                for s in chg.get(drug, ()):
                    cands.append((dt.date.fromisoformat(s), drug))
                # 신설 가이드라인은 '변경'이 아니라 **파일 등장**으로 나타난다
                # (인접 버전 비교로는 잡히지 않는다 — NAT2·methadone 처럼 그 전에 파일이 없던 경우)
                fd = first_date.get(drug)
                if fd and fd > hist_lo:
                    cands.append((fd, drug + "(신설)"))
            near = [(abs((x - anchor).days), x, drug) for x, drug in cands
                    if abs((x - anchor).days) <= a.window]
            if not near:
                skipped.append([gname, p["pmid"], f"±{a.window}일 안에 내용 변경 없음 ({anchor})"])
                continue
            best_date = min(near)[1]
            same = sorted({drug for _, x, drug in near if x == best_date})
            cls_here = sorted({drug for drug in same if best_date.isoformat() in cls_chg.get(drug, ())})
            rows.append({
                "guideline": gname, "pmid": p["pmid"], "year": p.get("year"),
                "journal": m.get("journal", ""),
                "accepted": m.get("accepted").isoformat() if m.get("accepted") else "",
                "pubmed_entry": m.get("pubmed").isoformat() if m.get("pubmed") else "",
                "journal_epub": m.get("epub").isoformat() if m.get("epub") else "",
                "table_move": best_date.isoformat(),
                "d_vs_pubmed": (best_date - m["pubmed"]).days if m.get("pubmed") else "",
                "d_vs_epub": (best_date - m["epub"]).days if m.get("epub") else "",
                "d_vs_accepted": (best_date - m["accepted"]).days if m.get("accepted") else "",
                "n_drugs": len(same), "drugs": ";".join(same),
                "drugs_class_changed": ";".join(cls_here)})

    print(f"== 짝지어진 가이드라인 개정 {len(rows)}건 (검정 대상)")
    hdr = f"{'가이드라인':<34}{'PMID':<10}{'PubMed등재':<12}{'저널전자':<12}{'표이동':<12}{'Δ등재':>6}{'Δ전자':>6}"
    print(hdr)
    for r in sorted(rows, key=lambda x: x["table_move"]):
        print(f"{r['guideline'][:33]:<34}{r['pmid']:<10}{r['pubmed_entry']:<12}"
              f"{r['journal_epub']:<12}{r['table_move']:<12}"
              f"{r['d_vs_pubmed']:>6}{r['d_vs_epub']:>6}   {r['drugs'][:50]}")

    def stat(key, label):
        vals = [r[key] for r in rows if r[key] != ""]
        if not vals:
            print(f"\n{label}: 값 없음"); return
        earlier = sum(1 for v in vals if v < 0)
        print(f"\n{label} (n={len(vals)}): 중앙값 {statistics.median(vals):+.0f}일 · "
              f"범위 {min(vals):+d} ~ {max(vals):+d} · "
              f"표가 **먼저** 움직인 건수 {earlier}/{len(vals)}")
    stat("d_vs_pubmed", "표 이동 − PubMed 등재일")
    stat("d_vs_epub", "표 이동 − 저널 전자출판일")
    stat("d_vs_accepted", "표 이동 − 저널 accepted")

    print(f"\n== 검정에서 빠진 논문 {len(skipped)}건")
    for s in skipped:
        print(f"  {s[0][:40]:<42}{s[1]:<10}{s[2]}")

    p1 = out / "cpic_vs_journal.tsv"
    with p1.open("w", newline="") as f:
        w = csv.DictWriter(f, delimiter="\t", fieldnames=list(rows[0].keys()))
        w.writeheader(); w.writerows(rows)
    (out / "cpic_vs_journal_skipped.json").write_text(
        json.dumps(skipped, ensure_ascii=False, indent=1))
    print(f"\n표: {p1}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
