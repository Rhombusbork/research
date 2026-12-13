#!/usr/bin/env python3
"""후보 C4 관문 A — 답지의 **어느 층까지** 과거 버전이 남아 있는가.

환자 수준 드리프트를 원인별로 분해하려면 네 층이 다 버전별로 필요하다:
  ① 대립유전자 정의(ALLELE_DEFINITION)  — 새 대립유전자가 언제 추가됐나
  ② 기능 배정(ALLELE_FUNCTION_REFERENCE) — 기능이 언제 바뀌었나
  ③ 유전형→표현형(DIPLOTYPE_PHENOTYPE)   — 활성점수·표현형 경계가 언제 움직였나
  ④ 권고(RECOMMENDATION)                 — 표현형→투약 권고가 언제 바뀌었나
  + 빈도(FREQUENCY) — 각 변화에 인구 가중치를 주려면 필요하다

하는 일: 각 type의 file_artifact 하나를 골라 URL의 날짜만 바꿔 HEAD 로 존재를 확인한다.
실행: .venv/bin/python studies/00_debates/work/scripts/cpic_snapshot_scope.py --out <results폴더>
"""
import argparse, collections, json, pathlib, re, sys, urllib.error, urllib.request

CPIC = "https://api.cpicpgx.org/v1"
UA = {"User-Agent": "research-answer-key-audit/1.0"}
TYPES = ["ALLELE_DEFINITION", "ALLELE_FUNCTION_REFERENCE", "DIPLOTYPE_PHENOTYPE",
         "RECOMMENDATION", "FREQUENCY", "GENE_PHENOTYPE"]


def api(path, step=5000):
    out, off = [], 0
    sep = "&" if "?" in path else "?"
    while True:
        url = f"{CPIC}/{path}{sep}limit={step}&offset={off}"
        with urllib.request.urlopen(urllib.request.Request(url, headers=UA), timeout=90) as r:
            chunk = json.loads(r.read())
        out += chunk
        if len(chunk) < step:
            return out
        off += step


def head(url):
    try:
        with urllib.request.urlopen(urllib.request.Request(url, headers=UA, method="HEAD"), timeout=40) as r:
            return r.status, r.headers.get("Content-Length")
    except urllib.error.HTTPError as e:
        return e.code, None
    except Exception as e:
        return 0, str(e)[:40]


def main():
    ap = argparse.ArgumentParser(); ap.add_argument("--out", required=True)
    a = ap.parse_args()
    out = pathlib.Path(a.out); out.mkdir(parents=True, exist_ok=True)

    arts = api("file_artifact?select=*")
    hist = api("file_artifact_history?select=*")
    by_file = collections.defaultdict(set)
    for h in hist:
        by_file[h["fileid"]].add(h["changedate"][:10])

    report = {}
    for t in TYPES:
        pool = [r for r in arts if r["type"] == t]
        print(f"\n== {t}: file_artifact {len(pool)}개")
        if not pool:
            continue
        # CYP2C19 쪽을 우선 고른다(비교 기준을 한 유전자로 모은다)
        pool.sort(key=lambda r: (0 if any("CYP2C19" in str(e) for e in (r.get("entityids") or [])) else 1,
                                 r["filename"]))
        s = pool[0]
        dates = sorted(by_file.get(s["id"], []))
        cur = re.search(r"/report/(\d{4}-\d{2}-\d{2})/", s["url"])
        print(f"  표본: {s['filename']} (entity={s.get('entityids')}), history 날짜 {len(dates)}개")
        if not cur:
            print(f"  URL에 날짜 없음: {s['url']}"); continue
        cur = cur.group(1)
        probe = [cur] + [d for d in reversed(dates) if d != cur][:7]
        alive, sizes = 0, []
        for d in probe:
            st, ln = head(s["url"].replace(f"/report/{cur}/", f"/report/{d}/"))
            if st == 200:
                alive += 1; sizes.append(ln)
            print(f"    {d}  HTTP {st}  len={ln}")
        report[t] = {"n_files": len(pool), "sample": s["filename"], "n_history_dates": len(dates),
                     "probed": len(probe), "alive": alive,
                     "distinct_sizes": len(set(sizes))}
        print(f"  -> 살아 있는 스냅샷 {alive}/{len(probe)}, 서로 다른 크기 {len(set(sizes))}개")

    (out / "cpic_snapshot_scope.json").write_text(json.dumps(report, ensure_ascii=False, indent=1))
    print("\n== 요약")
    for t, r in report.items():
        print(f"  {t:<28} 파일 {r['n_files']:>4}개 · 버전날짜 {r['n_history_dates']:>3}개 · "
              f"스냅샷 {r['alive']}/{r['probed']} · 크기변화 {r['distinct_sizes']}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
