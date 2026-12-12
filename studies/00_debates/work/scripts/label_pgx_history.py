#!/usr/bin/env python3
"""후보 E2 관문 A, 2부 — 미국 라벨의 **PGx 문구 변경을 버전 간 diff로 날짜와 함께** 잡을 수 있는가.

이것이 E2의 폐기 조건이다. 잡히지 않으면 후보를 버린다.

경로:
  ① openFDA `drug/label.json` 로 약물의 SPL set id 후보를 얻는다.
  ② DailyMed `spls/<setid>/history.json` 로 버전 목록과 날짜를 얻는다.
  ③ DailyMed `spls/<setid>.xml?version=N` 로 각 버전 본문을 받는다.
  ④ 태그를 벗기고 문장으로 쪼갠 뒤, **약물유전자 이름이나 대사자 표현이 들어간 문장만** 남긴다.
  ⑤ 인접 버전 사이에서 그 문장 집합이 달라진 지점을 찾는다 → 라벨의 PGx 변경 날짜.

내려받은 XML은 **외부 파일**이다 — 약물별 빈 폴더에 받고, 경로는 인자로, 실행은 -I.

실행:
  .venv/bin/python -I studies/00_debates/work/scripts/label_pgx_history.py \
      --cache <빈폴더> --out <results폴더> --drugs clopidogrel azathioprine ...
"""
import argparse, collections, csv, difflib, json, pathlib, re, sys, urllib.error, urllib.parse, urllib.request

OPENFDA = "https://api.fda.gov/drug/label.json"
DRUGSFDA = "https://api.fda.gov/drug/drugsfda.json"
DM = "https://dailymed.nlm.nih.gov/dailymed/services/v2/spls"
UA = {"User-Agent": "research-answer-key-audit/1.0"}

GENES = ["CYP2C19", "CYP2D6", "CYP2C9", "CYP2B6", "CYP3A5", "CYP3A4", "DPYD", "TPMT", "NUDT15",
         "SLCO1B1", "UGT1A1", "G6PD", "RYR1", "CACNA1S", "MT-RNR1", "ABCG2", "CFTR", "NAT2",
         "VKORC1", "HLA-B", "HLA-A", "IFNL3"]
PGX_TERMS = ["poor metabolizer", "intermediate metabolizer", "ultrarapid metabolizer",
             "rapid metabolizer", "normal metabolizer", "extensive metabolizer",
             "poor metabolisers", "genotype", "pharmacogenom", "deficien"]


def get(url, timeout=90):
    with urllib.request.urlopen(urllib.request.Request(url, headers=UA), timeout=timeout) as r:
        return r.read()


def nda_brands(drug):
    """성분 이름으로 **NDA 신청의 브랜드명**을 얻는다.
    라벨을 generic_name으로만 찾으면 제네릭(ANDA)만 걸린다 — clopidogrel에서 NDA가 0개로
    나온 것이 그 경우였다(Plavix는 브랜드명으로 색인돼 있다)."""
    q = urllib.parse.quote(f'openfda.generic_name:"{drug}" AND application_number:NDA*')
    url = f"{DRUGSFDA}?search={q}&limit=50"
    try:
        d = json.loads(get(url, 60))
    except Exception:
        return url, []
    out = []
    for r in d.get("results", []):
        app = r.get("application_number", "")
        for pr in r.get("products") or []:
            bn = pr.get("brand_name")
            if bn:
                out.append((bn, app))
    seen, uniq = set(), []
    for bn, app in out:
        if bn.upper() not in seen:
            seen.add(bn.upper()); uniq.append((bn, app))
    return url, uniq


def setids(drug, limit=40):
    """openFDA에서 이 약물의 SPL set id 후보를 모은다.

    **NDA 라벨(혁신자/RLD)을 먼저 고른다.** 버전이 가장 많은 SPL을 고르면 재포장업체 라벨이
    뽑히는데(clopidogrel에서 PD-Rx가 뽑혔다), 그 라벨은 RLD 문구를 복사해 두고 포장 정보만
    바꾸므로 PGx 변경이 0건으로 나온다. 라벨 반영 시점을 보려면 NDA 라벨이어야 한다."""
    q = urllib.parse.quote(f'openfda.generic_name:"{drug}"')
    url = f"{OPENFDA}?search={q}&limit={limit}"
    try:
        d = json.loads(get(url, 60))
    except Exception as e:
        return url, [], f"ERR {str(e)[:40]}"
    out = []
    for r in d.get("results", []):
        of = r.get("openfda") or {}
        sid = (of.get("spl_set_id") or [None])[0] or r.get("set_id")
        if not sid:
            continue
        apps = of.get("application_number") or []
        kind = "NDA" if any(str(x).startswith("NDA") for x in apps) else (
               "ANDA" if any(str(x).startswith("ANDA") for x in apps) else "기타")
        out.append((sid, (of.get("manufacturer_name") or [""])[0],
                    (of.get("brand_name") or [""])[0], kind, ";".join(apps[:2])))
    # NDA 먼저, 그 안에서 브랜드명이 있는 것 먼저
    out.sort(key=lambda t: (0 if t[3] == "NDA" else 1 if t[3] == "기타" else 2, not bool(t[2])))
    return url, out, "ok"


def history(setid):
    try:
        d = json.loads(get(f"{DM}/{setid}/history.json", 60))
    except Exception as e:
        return [], f"ERR {str(e)[:40]}"
    h = d.get("data", {}).get("history", [])
    return [(x["spl_version"], x["published_date"]) for x in h], "ok"


def fetch_version(setid, ver, dest):
    dest.parent.mkdir(parents=True, exist_ok=True)
    if dest.exists() and dest.stat().st_size > 1000:
        return True, "cached"
    try:
        dest.write_bytes(get(f"{DM}/{setid}.xml?version={ver}"))
        return True, "ok"
    except urllib.error.HTTPError as e:
        return False, f"HTTP {e.code}"
    except Exception as e:
        return False, f"ERR {str(e)[:40]}"


SENT = re.compile(r"(?<=[.;:])\s+")
TOKEN_KEYS = GENES + ["poor metabolizer", "intermediate metabolizer", "ultrarapid metabolizer",
                      "rapid metabolizer", "normal metabolizer", "genotyping", "phenotyping",
                      "deficiency", "reduce the dose", "alternative therap", "contraindicated",
                      "starting dose", "avoid"]


def pgx_tokens(sents):
    """PGx 문장들에서 핵심 어휘의 **출현 횟수 가방**을 만든다.
    문장 집합이 달라도 이 가방이 같으면 **재배열**일 가능성이 높다(문장 분할·절 이동).
    azathioprine v2->v3->v4 가 서로 역방향으로 나온 것이 그 신호였다."""
    blob = " ".join(sorted(sents)).lower()
    return {k: blob.count(k.lower()) for k in TOKEN_KEYS}


def pgx_sentences(path):
    """라벨 본문에서 PGx 문장만 뽑는다. 태그를 벗기고 공백을 정규화한다."""
    raw = path.read_text(errors="replace")
    txt = re.sub(r"<[^>]+>", " ", raw)
    txt = re.sub(r"&[a-z]+;|&#\d+;", " ", txt)
    txt = re.sub(r"\s+", " ", txt)
    keep = []
    for s in SENT.split(txt):
        s = s.strip()
        if len(s) < 20 or len(s) > 600:
            continue
        low = s.lower()
        if any(g.lower() in low for g in GENES) or any(t in low for t in PGX_TERMS):
            keep.append(s)
    # 같은 문장이 여러 번 나오므로 집합으로 본다(표·본문 중복)
    return set(keep)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--cache", required=True)
    ap.add_argument("--out", required=True)
    ap.add_argument("--drugs", nargs="+", required=True)
    ap.add_argument("--max-versions", type=int, default=25)
    a = ap.parse_args()
    cache = pathlib.Path(a.cache); out = pathlib.Path(a.out); out.mkdir(parents=True, exist_ok=True)

    rows, summary = [], []
    for drug in a.drugs:
        print(f"\n===== {drug}")
        url, cands, msg = setids(drug)
        nda = [c for c in cands if c[3] == "NDA"]
        if not nda:
            # 성분 검색으로 NDA가 안 나오면 브랜드명으로 다시 찾는다
            u2, brands = nda_brands(drug)
            print(f"  NDA 라벨 미발견 → drugsfda로 브랜드 조회: {[b for b, _ in brands][:6]}")
            for bn, app in brands[:4]:
                q = urllib.parse.quote(f'openfda.brand_name:"{bn}"')
                try:
                    d2 = json.loads(get(f"{OPENFDA}?search={q}&limit=10", 60))
                except Exception:
                    continue
                for r in d2.get("results", []):
                    of = r.get("openfda") or {}
                    sid = (of.get("spl_set_id") or [None])[0] or r.get("set_id")
                    apps = of.get("application_number") or []
                    if sid and any(str(x).startswith("NDA") for x in apps):
                        nda.append((sid, (of.get("manufacturer_name") or [""])[0], bn, "NDA",
                                    ";".join(apps[:2])))
            cands = cands + nda
        print(f"  openFDA {msg}: SPL 후보 {len(cands)}개 (NDA {len(nda)}개)")
        if not cands:
            summary.append((drug, 0, 0, 0, "openFDA 후보 없음")); continue
        # NDA 후보 중 버전 이력이 가장 긴 것. NDA가 없으면 전체에서 고르고 그 사실을 적는다.
        pool = (nda or cands)[:6]
        best, best_h = None, []
        for sid, maker, brand, kind, apps in pool:
            h, m = history(sid)
            print(f"    {sid[:8]}… [{kind}] {brand[:18]:<18} {maker[:24]:<24} 버전 {len(h)}개 ({m}) {apps}")
            if len(h) > len(best_h):
                best, best_h = (sid, f"{brand or maker} [{kind}]"), h
        if not best_h:
            summary.append((drug, len(cands), 0, 0, "이력 없음")); continue
        sid, maker = best
        if not nda:
            print("    주의: NDA 라벨을 못 찾아 비-NDA 라벨을 썼다 — 반영 시점 해석에 쓰지 않는다")
        vers = sorted(best_h)[-a.max_versions:]
        print(f"  선택: {sid} [{maker[:40]}], 버전 {len(vers)}개 "
              f"{vers[0][1]} ~ {vers[-1][1]}")

        sets, got = {}, 0
        for v, pub in vers:
            dest = cache / drug / f"v{v:03d}.xml"
            ok, m = fetch_version(sid, v, dest)
            if not ok:
                print(f"    v{v} {pub}: {m}"); continue
            got += 1
            sets[v] = (pub, pgx_sentences(dest))
        print(f"  본문 수신 {got}/{len(vers)}개. PGx 문장 수: "
              f"{ {v: len(s) for v, (p, s) in sorted(sets.items())} }")

        changes = 0
        order = sorted(sets)
        for i in range(1, len(order)):
            v0, v1 = order[i - 1], order[i]
            p0, s0 = sets[v0]
            p1, s1 = sets[v1]
            add, rm = s1 - s0, s0 - s1
            if not add and not rm:
                continue
            t0, t1 = pgx_tokens(s0), pgx_tokens(s1)
            tok_diff = {k: (t0[k], t1[k]) for k in t0 if t0[k] != t1[k]}
            kind = "내용변경" if tok_diff else "재배열(토큰 동일)"
            changes += 1 if tok_diff else 0
            print(f"    변경 v{v0}({p0}) -> v{v1}({p1}): 추가 {len(add)} 삭제 {len(rm)} [{kind}]")
            if tok_diff:
                print(f"       토큰 차이: {dict(list(tok_diff.items())[:8])}")
            for s in list(add)[:2]:
                print(f"       + {s[:150]}")
            for s in list(rm)[:2]:
                print(f"       - {s[:150]}")
            rows.append({"drug": drug, "setid": sid, "kind": kind,
                         "token_diff": json.dumps(tok_diff, ensure_ascii=False)[:300],
                         "from_version": v0, "to_version": v1,
                         "from_date": p0, "to_date": p1, "n_added": len(add), "n_removed": len(rm),
                         "sample_added": (list(add)[:1] or [""])[0][:300],
                         "sample_removed": (list(rm)[:1] or [""])[0][:300]})
        summary.append((drug, len(cands), got, changes, "ok"))

    print("\n== 요약")
    print(f"{'약물':<20}{'SPL후보':>8}{'버전수신':>9}{'PGx변경':>9}  비고")
    ok_drugs = 0
    for drug, nc, got, ch, m in summary:
        print(f"{drug[:20]:<20}{nc:>8}{got:>9}{ch:>9}  {m}")
        if got >= 3 and ch >= 1:
            ok_drugs += 1
    print(f"\n관문 A 기준: 약물 5개 이상에서 버전 3개 이상을 받고 PGx 변경을 1건 이상 잡아야 한다.")
    print(f"  충족 약물 {ok_drugs}개 → {'통과' if ok_drugs >= 5 else '미달'}")

    if rows:
        p = out / "label_pgx_history.tsv"
        with p.open("w", newline="") as f:
            w = csv.DictWriter(f, delimiter="\t", fieldnames=list(rows[0].keys()))
            w.writeheader(); w.writerows(rows)
        print(f"\n표: {p}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
