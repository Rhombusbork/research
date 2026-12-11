"""S4 돌파: /api/v1/_datafiles/ 전량 색인을 받아 저장한다 (2026-12-11).
발견: 관측 PK 값은 outputs API로는 안 나오지만, 큐레이션 원본 TSV가
      https://pk-db.com/media/data/<name> 로 공개돼 있다 (HTTP 200, 익명).
출력: work/data/datafile_index.tsv  (id, file_url, basename)
실행: python3 work/scripts/fetch_datafile_index.py
"""
import json, os, urllib.request, urllib.error, time

UA = {"User-Agent": "research-script/1.0"}
B = "https://pk-db.com/api/v1/_datafiles/"
OUT = os.path.join(os.path.dirname(__file__), "..", "data", "datafile_index.tsv")
OUT = os.path.abspath(OUT)

def page(n, size=500):
    url = f"{B}?format=json&page_size={size}&page={n}"
    for attempt in range(4):
        try:
            req = urllib.request.Request(url, headers=UA)
            with urllib.request.urlopen(req, timeout=120) as r:
                return json.loads(r.read().decode())
        except Exception as e:
            if attempt == 3:
                raise
            time.sleep(3 * (attempt + 1))

seen = 0
with open(OUT, "w") as fh:                      # 증분 저장 (CLAUDE.md 규칙)
    fh.write("id\tfile_url\tbasename\n")
    n = 1
    while True:
        d = page(n)
        rows = d["data"]["data"]
        if not rows:
            break
        for r in rows:
            url = r["file"]
            fh.write(f"{r['id']}\t{url}\t{url.rsplit('/', 1)[-1]}\n")
        fh.flush()
        seen += len(rows)
        total = d["data"]["count"]
        print(f"page {n}: +{len(rows)}  누적 {seen}/{total}", flush=True)
        if seen >= total or not d.get("next_page_url"):
            break
        n += 1
print("저장:", OUT, "행", seen)
