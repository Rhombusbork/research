#!/usr/bin/env python3
"""S5 입력: CPIC 공개 API에서 CYP2D6 대립유전자 빈도를 인구집단별로 받는다.

세 표를 조인한다 (전부 공개, 키 불필요):
  /allele            대립유전자 id → 이름
  /population        population id → ethnicity, population, subjectcount
  /allele_frequency  (alleleid, population) → frequency

사용 (워크트리 루트에서):
  /home/neojun6007/research/.venv/bin/python \
    studies/02_cyp2d6_activity_system/work/scripts/fetch_cpic_frequencies.py
출력: work/data/cpic_cyp2d6_frequency.tsv
"""
import csv, json, pathlib, sys, time, urllib.parse, urllib.request

API = "https://api.cpicpgx.org/v1"
UA = {"User-Agent": "research-cyp2d6-s5/1.0"}
OUT = pathlib.Path("studies/02_cyp2d6_activity_system/work/data/cpic_cyp2d6_frequency.tsv")


def get(path, **params):
    """PostgREST는 기본 1,000행 제한이 있다 → offset으로 끝까지 받는다."""
    rows, offset = [], 0
    while True:
        q = urllib.parse.urlencode({**params, "limit": 1000, "offset": offset})
        url = f"{API}/{path}?{q}"
        for i in range(4):
            try:
                with urllib.request.urlopen(urllib.request.Request(url, headers=UA), timeout=90) as r:
                    chunk = json.loads(r.read())
                break
            except Exception as e:
                if i == 3:
                    print(f"# FAIL {url} :: {e}", file=sys.stderr)
                    return rows
                time.sleep(2 * (i + 1))
        rows += chunk
        if len(chunk) < 1000:
            return rows
        offset += 1000


def main():
    alleles = get("allele", genesymbol="eq.CYP2D6", select="id,name,activityvalue,clinicalfunctionalstatus")
    amap = {a["id"]: a for a in alleles}
    print(f"CYP2D6 대립유전자 {len(alleles)}종")

    # 대립유전자 하나씩 받는다. 필터 없이 전체를 받으면 전 유전자 빈도를 훑어 매우 느리다(실측).
    freqs = []
    for k, aid in enumerate(amap, 1):
        freqs += get("allele_frequency", alleleid=f"eq.{aid}",
                     select="alleleid,population,frequency,subjectsobserved")
        if k % 50 == 0:
            print(f"   ... {k}/{len(amap)}종, 누적 {len(freqs)}행", flush=True)
    print(f"CYP2D6 빈도 행 {len(freqs)}개")

    pops = {p["id"]: p for p in get("population", select="id,ethnicity,population,subjectcount")}
    print(f"인구집단 항목 {len(pops)}개")

    OUT.parent.mkdir(parents=True, exist_ok=True)
    cols = ["allele", "activityvalue", "function", "ethnicity", "population",
            "subjectcount", "subjectsobserved", "frequency"]
    with OUT.open("w", newline="") as f:
        w = csv.DictWriter(f, fieldnames=cols, delimiter="\t")
        w.writeheader()
        n = 0
        for fr in freqs:
            a = amap[fr["alleleid"]]
            p = pops.get(fr["population"], {})
            w.writerow(dict(allele=a["name"], activityvalue=a.get("activityvalue"),
                            function=a.get("clinicalfunctionalstatus"),
                            ethnicity=p.get("ethnicity"), population=p.get("population"),
                            subjectcount=p.get("subjectcount"),
                            subjectsobserved=fr.get("subjectsobserved"),
                            frequency=fr.get("frequency")))
            n += 1
    eth = sorted({pops.get(f["population"], {}).get("ethnicity") for f in freqs} - {None})
    print(f"\n저장 {n}행 → {OUT}")
    print(f"인종집단 {len(eth)}개: " + ", ".join(eth))


if __name__ == "__main__":
    main()
