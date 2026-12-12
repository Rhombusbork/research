#!/usr/bin/env python3
"""후보 C1 관문 A, 세 번째 경로 — CPIC 기능 배정 표의 **과거 스냅샷**이 받아지는가.

file_artifact.url 이 `https://files.cpicpgx.org/data/report/<YYYY-MM-DD>/...` 꼴이다.
그 날짜를 바꿔 과거 판이 서버에 남아 있으면, 버전 간 diff로 대립유전자별
기능 배정·근거 강도의 변경 이력을 **표에서 직접** 복원할 수 있다(change_log 자유서술에 의존하지 않는다).

하는 일:
  1) type=ALLELE_FUNCTION_REFERENCE 인 file_artifact 와 그 history(변경 날짜) 를 받는다.
  2) 그 fileid들의 changedate 를 스냅샷 후보 날짜로 보고, URL의 날짜만 바꿔 HEAD 로 존재를 확인한다.
  3) 존재하는 날짜가 몇 개인지 = 복원 가능한 버전 수. 관문 A의 실제 분모다.

실행: .venv/bin/python studies/00_debates/work/scripts/cpic_snapshot_probe.py --out <results폴더>
"""
import argparse, collections, json, pathlib, re, sys, urllib.error, urllib.request

CPIC = "https://api.cpicpgx.org/v1"
UA = {"User-Agent": "research-answer-key-audit/1.0"}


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
    req = urllib.request.Request(url, headers=UA, method="HEAD")
    try:
        with urllib.request.urlopen(req, timeout=40) as r:
            return r.status, r.headers.get("Content-Length")
    except urllib.error.HTTPError as e:
        return e.code, None
    except Exception as e:
        return 0, str(e)[:60]


def main():
    ap = argparse.ArgumentParser(); ap.add_argument("--out", required=True)
    a = ap.parse_args()
    out = pathlib.Path(a.out); out.mkdir(parents=True, exist_ok=True)

    arts = [r for r in api("file_artifact?select=*") if r["type"] == "ALLELE_FUNCTION_REFERENCE"]
    print(f"== ALLELE_FUNCTION_REFERENCE 파일 {len(arts)}개")
    for r in sorted(arts, key=lambda x: x["filename"]):
        print(f"  {r['id']}  {r['entityids']}  {r['filename']}")
    print(f"  URL 예: {arts[0]['url']}")

    ids = {r["id"] for r in arts}
    hist = [h for h in api("file_artifact_history?select=*") if h["fileid"] in ids]
    print(f"\n== 그 파일들의 history {len(hist)}행")
    print("  source 분포:", dict(collections.Counter(h["source"] for h in hist)))
    msgs = collections.Counter(h["changemessage"] for h in hist)
    print("  changemessage 상위 10:")
    for m, n in msgs.most_common(10):
        print(f"    {n:>5}  {str(m)[:110]}")
    dates = sorted({h["changedate"][:10] for h in hist})
    print(f"  서로 다른 변경 날짜 {len(dates)}개: {dates[:6]} … {dates[-6:]}")

    # URL의 날짜만 바꿔 과거 판을 찾아본다
    sample = arts[0]
    base = sample["url"]
    cur_date = re.search(r"/report/(\d{4}-\d{2}-\d{2})/", base).group(1)
    print(f"\n== 스냅샷 존재 확인 (파일 {sample['filename']}, 현재 경로 날짜 {cur_date})")
    probe = [cur_date] + [d for d in reversed(dates) if d != cur_date][:14]
    alive = []
    for d in probe:
        url = base.replace(f"/report/{cur_date}/", f"/report/{d}/")
        st, ln = head(url)
        print(f"  {d}  HTTP {st}  len={ln}")
        if st == 200:
            alive.append((d, ln))
    print(f"\n  살아 있는 스냅샷 날짜 {len(alive)}/{len(probe)}개")

    (out / "cpic_snapshot_probe.json").write_text(json.dumps(
        {"artifacts": arts, "history_dates": dates, "alive": alive}, ensure_ascii=False, indent=1))
    return 0


if __name__ == "__main__":
    sys.exit(main())
