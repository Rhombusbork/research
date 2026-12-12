#!/usr/bin/env python3
"""S5 입력: CPIC 공개 API에서 CYP2D6 대립유전자 빈도를 인구집단별로 받는다.

**집계는 CPIC가 한 것을 쓴다.** `/population_frequency_view`가 집단별 가중평균 빈도를 주고,
그 값은 집단마다 정확히 1.0으로 합산된다(실측). 처음에는 `/allele_frequency`의 원 행을 직접
평균했는데, 대립유전자마다 평균에 들어간 연구 집합이 달라 합이 1.15~1.38이 됐다(검토에서 지적).

함께 받는 것:
  `/allele_frequency` × `/population`  — 연구(population id) 단위 원 행. 집계 민감도 분석용으로
  남긴다. 라벨만 남기면 같은 라벨 아래 다른 연구를 구분할 수 없다(검토 지적).

사용 (워크트리 루트에서):
  /home/neojun6007/research/.venv/bin/python -u \
    studies/02_cyp2d6_activity_system/work/scripts/fetch_cpic_frequencies.py
출력: work/data/cpic_cyp2d6_frequency.tsv       (주 분석용, CPIC 집계)
      work/data/cpic_cyp2d6_frequency_raw.tsv   (연구 단위 원 행, 민감도용)
"""
import csv, json, pathlib, sys, time, urllib.parse, urllib.request

API = "https://api.cpicpgx.org/v1"
UA = {"User-Agent": "research-cyp2d6-s5/1.0"}
D = pathlib.Path("studies/02_cyp2d6_activity_system/work/data")
OUT = D / "cpic_cyp2d6_frequency.tsv"
RAW = D / "cpic_cyp2d6_frequency_raw.tsv"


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
    D.mkdir(parents=True, exist_ok=True)

    # --- 주 분석용: CPIC 집계 ---
    pfv = get("population_frequency_view", genesymbol="eq.CYP2D6")
    print(f"population_frequency_view: {len(pfv)}행")
    cols = ["allele", "population_group", "subjectcount",
            "freq_weighted_avg", "freq_avg", "freq_min", "freq_max"]
    with OUT.open("w", newline="") as f:
        w = csv.DictWriter(f, fieldnames=cols, delimiter="\t")
        w.writeheader()
        for r in pfv:
            w.writerow(dict(allele=r["name"], population_group=r["population_group"],
                            subjectcount=r.get("subjectcount"),
                            freq_weighted_avg=r.get("freq_weighted_avg"),
                            freq_avg=r.get("freq_avg"), freq_min=r.get("freq_min"),
                            freq_max=r.get("freq_max")))
    groups = sorted({r["population_group"] for r in pfv})
    chk = {g: round(sum(r["freq_weighted_avg"] for r in pfv
                        if r["population_group"] == g and r.get("freq_weighted_avg") is not None), 4)
           for g in groups}
    print(f"저장 {len(pfv)}행 → {OUT}")
    print(f"집단 {len(groups)}개 · 가중평균 빈도 합: " +
          ", ".join(f"{g}={v}" for g, v in chk.items()))

    # --- 민감도용: 연구 단위 원 행 (population id 포함) ---
    alleles = get("allele", genesymbol="eq.CYP2D6", select="id,name,activityvalue")
    amap = {a["id"]: a for a in alleles}
    freqs = []
    for k, aid in enumerate(amap, 1):
        freqs += get("allele_frequency", alleleid=f"eq.{aid}",
                     select="alleleid,population,frequency")
        if k % 50 == 0:
            print(f"   ... 원 행 {k}/{len(amap)}종, 누적 {len(freqs)}", flush=True)
    pops = {p["id"]: p for p in get("population", select="id,ethnicity,population,subjectcount")}
    have = [f for f in freqs if f.get("frequency") is not None]
    with RAW.open("w", newline="") as f:
        w = csv.DictWriter(f, fieldnames=["allele", "population_id", "ethnicity", "population",
                                          "subjectcount", "frequency"], delimiter="\t")
        w.writeheader()
        for fr in have:
            p = pops.get(fr["population"], {})
            w.writerow(dict(allele=amap[fr["alleleid"]]["name"], population_id=fr["population"],
                            ethnicity=p.get("ethnicity"), population=p.get("population"),
                            subjectcount=p.get("subjectcount"), frequency=fr["frequency"]))
    print(f"원 행 {len(freqs)}개 중 빈도값 보유 {len(have)}개 → {RAW}")


if __name__ == "__main__":
    main()
