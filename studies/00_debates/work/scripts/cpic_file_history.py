#!/usr/bin/env python3
"""후보 C1 관문 A, 두 번째 경로 — CPIC가 기능 배정 표를 **버전별 파일**로 남겼는가.

change_log로는 대립유전자 단위 변경이 10건밖에 복원되지 않았다
(`cpic_revision_history_out.txt`). 스키마에 file_artifact / file_artifact_history /
change_log_release 가 있으므로, "표의 옛 버전을 받아 직접 diff한다"는 경로가 남아 있다.
그 경로가 실제로 열리는지(버전이 몇 개고 내려받을 수 있는지)만 본다.

실행: .venv/bin/python studies/00_debates/work/scripts/cpic_file_history.py --out <results폴더>
"""
import argparse, collections, json, pathlib, sys, urllib.request

CPIC = "https://api.cpicpgx.org/v1"
UA = {"User-Agent": "research-answer-key-audit/1.0"}


def get(path, step=5000):
    out, off = [], 0
    sep = "&" if "?" in path else "?"
    while True:
        url = f"{CPIC}/{path}{sep}limit={step}&offset={off}"
        with urllib.request.urlopen(urllib.request.Request(url, headers=UA), timeout=90) as r:
            chunk = json.loads(r.read())
        print(f"  GET {url[:130]} -> {len(chunk)}행")
        out += chunk
        if len(chunk) < step:
            return out
        off += step


def main():
    ap = argparse.ArgumentParser(); ap.add_argument("--out", required=True)
    a = ap.parse_args()
    out = pathlib.Path(a.out); out.mkdir(parents=True, exist_ok=True)

    for table in ("file_artifact", "file_artifact_history", "change_log_release", "statistic"):
        print(f"\n== {table}")
        try:
            rows = get(f"{table}?select=*")
        except Exception as e:
            print(f"  실패: {e}")
            continue
        if not rows:
            print("  0행")
            continue
        print(f"  {len(rows)}행, 열: {sorted(rows[0].keys())}")
        print(f"  첫 행: {json.dumps(rows[0], ensure_ascii=False)[:600]}")
        for key in ("filetype", "type", "entityid", "genesymbol", "name"):
            if key in rows[0]:
                c = collections.Counter(str(r.get(key)) for r in rows)
                print(f"  {key} 분포(상위 12): {dict(c.most_common(12))}")
        # 버전 축이 있으면 몇 버전까지 있나
        for key in ("version", "deployedrelease", "release"):
            if key in rows[0]:
                vs = sorted({str(r.get(key)) for r in rows if r.get(key) is not None})
                print(f"  {key}: {len(vs)}개 값, 예 {vs[:8]} … {vs[-4:] if len(vs) > 8 else ''}")
        (out / f"{table}.json").write_text(json.dumps(rows[:50], ensure_ascii=False, indent=1))
    return 0


if __name__ == "__main__":
    sys.exit(main())
