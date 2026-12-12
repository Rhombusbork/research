#!/usr/bin/env python3
"""S7: CYP2D6 대립유전자 활성값을 기질별로 모아 산포를 낸다.

규칙은 같은 폴더 RULES.md. **2026-12-12 검토 반영으로 전면 개정했다** — 변경 이력은 RULES.md.

묻는 것: 두 체계(CPIC·CEPAM)의 간격과, 같은 대립유전자의 기질 간 산포 중 어느 쪽이 큰가.

**검토가 찾은 핵심 결함**: 초판은 `|차| = |CPIC − CEPAM|`과 비교할 산포에 **CEPAM 칸을 넣었다.**
두 양이 CEPAM 항을 공유하므로 독립 비교가 아니다. 그래서 시나리오를 넷으로 나눠 전부 낸다.

  A  모든 생체 내 칸 (CEPAM 포함, 대립유전자 수 미상 포함)  — 초판이 쓴 것
  B  엄격: n<10 과 n 미상 제외                            — RULES §4의 약속
  C  CEPAM 제외 (|차|와 항을 공유하지 않는 유일한 시나리오)
  D  B ∩ C  (가장 보수적)

판정은 **C·D가 지지하는 강도**로 쓴다. A는 참고로만 남긴다.

값의 출처는 SOURCES에 논문별로 있다. 전부 논문 본문·표의 숫자이고 그림 판독은 없다.
DOI는 **손으로 적지 않는다** — `prior_art.tsv`(PubMed에서 받은 것)에서 PMID로 찾는다.
초판은 DOI 3개를 기억으로 적었고 전부 다른 논문을 가리켰다(검토 지적).

사용 (워크트리 루트에서):
  /home/neojun6007/research/.venv/bin/python -u \
    studies/02_cyp2d6_activity_system/work/scripts/s7_activity_matrix.py
선행: fetch_prior_art_activity_systems.py (prior_art.tsv를 만든다)
출력: .../2026-12-12_prior_art_activity_systems/activity_matrix.tsv, s7_out.txt
"""
import csv, pathlib

D = pathlib.Path("studies/02_cyp2d6_activity_system/work/data")
OUT = pathlib.Path("studies/02_cyp2d6_activity_system/work/results/2026-12-12_prior_art_activity_systems")

# ── 생체 내 추정 출처 ────────────────────────────────────────────────────────
# vals: allele -> (value, lo, hi, n_alleles, note)   n_alleles=None → 논문 미보고
# denom: 1.0의 정의. **출처마다 다르다** — 산포의 일부는 기질이 아니라 이 차이에서 온다(검토 지적)
# group: 같은 연구팀. 독립 출처 수를 셀 때 쓴다 — 초판은 "독립 재현"이라 썼고 과했다(검토 지적)
SOURCES = {
    "Abduljalil2010": dict(
        substrate="덱스트로메토르판", n_study=36, pmid="20881950", group="Cologne",
        design="popPK(NONMEM 5구획), 건강 백인 남성 단회 30mg",
        denom="*1 단독", source_kind="초록만(PMC 비공개)",
        raw_clearance={"*1": 5010.0, "*2": 2020.0, "*41": 85.0}, vals={}),
    "Haslemo2019": dict(
        substrate="벤라팍신(TDM)", n_study=1003, pmid="30312494", group="Oslo",
        design="O/N-데스메틸벤라팍신 대사비, 다중선형회귀 하위군 추정",
        denom="*1/null 대 null/null 하위군 추정에서 역산", source_kind="초록만(PMC 비공개)",
        vals={"*41": (0.095, None, None, 30, "*41/null 보유자 30명에서"),
              "*9":  (0.34, None, None, 17, "*9·*10 묶음(*9-10), 보유자 17명 — 분리 안 됨"),
              "*10": (0.34, None, None, 17, "*9·*10 묶음(*9-10), 보유자 17명 — 분리 안 됨")}),
    "Jukic2021": dict(
        substrate="리스페리돈·벤라팍신·아리피프라졸(TDM)", n_study=4700, pmid="33792048",
        group="Oslo", design="후향 TDM 대사비, 디플로타입 중위값 정규화",
        denom="Norm/Norm 중위값 (Norm에 *2 포함)", source_kind="초록만(PMC 비공개)",
        vals={"*41": (1/6, None, None, None, "논문: Norm의 1/6"),
              "*9":  (1/3, None, None, None, "*9·*10 묶음 — 분리 안 됨"),
              "*10": (1/3, None, None, None, "*9·*10 묶음 — 분리 안 됨")}),
    "Frederiksen2021_vortioxetine": dict(
        substrate="보티옥세틴", n_study=1140, pmid="32599653", group="Lundbeck",
        design="joint popPK + 다중선형회귀, 임상약리 29연구 통합",
        denom="*full = *1+*2 묶음 (P=0.32로 묶음이 적합도를 해치지 않음)",
        source_kind="PMC 전문 Table 3",
        vals={"*9":  (0.22, 0.07, 0.35, 39, ""),
              "*10": (0.37, 0.27, 0.46, 210, ""),
              "*17": (0.17, 0.03, 0.30, 53, ""),
              "*41": (0.21, 0.10, 0.31, 141, "")},
        star2_pooled=True),
    "Frederiksen2021_tedatioxetine": dict(
        substrate="테다티옥세틴", n_study=578, pmid="33932135", group="Lundbeck",
        design="joint popPK + 다중선형회귀",
        denom="*full = *1+*2 묶음 (고정)", source_kind="PMC 전문 Table 3",
        vals={"*9":  (0.46, 0.29, 0.60, 21, ""),
              "*10": (0.34, 0.17, 0.49, 37, ""),
              "*17": (0.01, -0.14, 0.13, 6, "CI가 0을 포함한다"),
              "*29": (0.65, 0.40, 1.03, 3, "CI가 1.0을 포함한다"),
              "*41": (0.21, 0.12, 0.30, 99, "")},
        star2_pooled=True),
    "Frederiksen2023_brexpiprazole": dict(
        substrate="브렉스피프라졸", n_study=496, pmid="36350097", group="Lundbeck",
        design="popPK 3성분, 대사비 DM-3412:모약", denom="*1 단독",
        source_kind="PMC 전문 Table 3",
        vals={"*2":  (0.10, 0.05, 0.15, 183, ""),
              "*9":  (0.23, 0.07, 0.42, 20, ""),
              "*10": (0.32, 0.21, 0.43, 62, ""),
              "*14": (0.64, None, None, 1, "대립유전자 1개"),
              "*17": (0.04, -0.05, 0.14, 37, "CI가 0을 포함한다"),
              "*29": (0.04, -0.12, 0.21, 13, "CI가 0을 포함한다"),
              "*41": (0.09, 0.02, 0.15, 64, "")}),
    "CEPAM_Klima2026": dict(
        substrate="타목시펜", n_study=7000, pmid="", group="CEPAM",
        design="비선형 혼합효과, 환자 7,000명·연구 31개", denom="*1 단독 (APA 100)",
        source_kind="저장소 원자료 activity_tables.tsv (S2)", doi="10.1002/cpt.70560",
        from_repo=True, vals={}),
}
ALLELES = ["*2", "*9", "*10", "*14", "*17", "*29", "*41"]


def load_dois():
    """DOI는 PubMed에서 받은 prior_art.tsv에서 PMID로 찾는다. 손으로 적지 않는다."""
    doi = {}
    f = OUT / "prior_art.tsv"
    if f.exists():
        with f.open() as fh:
            for r in csv.DictReader(fh, delimiter="\t"):
                doi[r["pmid"]] = r["doi"]
    else:
        print("# 주의: prior_art.tsv가 없다. fetch_prior_art_activity_systems.py를 먼저 돌려라")
    return doi


def load_repo_tables():
    """CPIC 활성값과 CEPAM APA를 저장소 원자료에서 읽는다 (S2 산출)."""
    cpic, cepam = {}, {}
    with (D / "activity_tables.tsv").open() as f:
        for r in csv.DictReader(f, delimiter="\t"):
            a, raw = r["allele"], r["cpic_activityvalue"]
            if raw and raw != "n/a":                      # CPIC 미결정은 'n/a'
                cpic[a] = float(raw.lstrip("≥"))     # '≥3.0'은 하한 (s3_lib.num_ge와 같은 규칙)
            if r["apa_limited"]:
                rd = lambda v: round(float(v) / 100, 4) if v else None
                cepam[a] = (rd(r["apa_limited"]), rd(r["apa_limited_lo"]),
                            rd(r["apa_limited_hi"]),
                            int(r["cepam_n"]) if r.get("cepam_n") else None)
    return cpic, cepam


def build_rows(cpic, cepam, doi):
    rows = []
    for key, s in SOURCES.items():
        vals = dict(s["vals"])
        if s.get("from_repo"):                            # CEPAM은 저장소 표에서
            for a, (v, lo, hi, nc) in cepam.items():
                vals[a] = (v, lo, hi, nc, "APA/100")
        if "raw_clearance" in s:                          # 청소율 → *1 기준 상대 활성
            ref = s["raw_clearance"]["*1"]
            for a, cl in s["raw_clearance"].items():
                vals[a] = (round(cl / ref, 4), None, None, None,
                           f"청소율 {cl:g} L/h ÷ *1 {ref:g} L/h")
        for a, (v, lo, hi, na, note) in vals.items():
            rows.append(dict(allele=a, source=key, substrate=s["substrate"], kind="in_vivo",
                             value=round(v, 4), lo=lo, hi=hi, n_study=s["n_study"],
                             n_alleles=na, denominator=s["denom"], team=s["group"],
                             pmid=s["pmid"], doi=s.get("doi") or doi.get(s["pmid"], ""),
                             source_kind=s["source_kind"], note=note))
        if s.get("star2_pooled"):
            rows.append(dict(allele="*2", source=key, substrate=s["substrate"], kind="pooled",
                             value="", lo="", hi="", n_study=s["n_study"], n_alleles=None,
                             denominator=s["denom"], team=s["group"], pmid=s["pmid"],
                             doi=doi.get(s["pmid"], ""), source_kind=s["source_kind"],
                             note="*2를 *1과 묶어 분모로 고정 — 따로 검정된 것이 아니다. 산포 제외"))
    for a, v in cpic.items():
        rows.append(dict(allele=a, source="CPIC_Caudle2020", substrate="(기질 무관 합의)",
                         kind="consensus", value=v, lo="", hi="", n_study="", n_alleles=None,
                         denominator="*1 = 1.0 (정의)", team="CPIC", pmid="31647186",
                         doi=doi.get("31647186", ""), source_kind="저장소 원자료 (CPIC API)",
                         note="전문가 합의 — 기준선. 산포에서 뺀다"))
    order = {a: i for i, a in enumerate(ALLELES)}
    rows.sort(key=lambda r: (order.get(r["allele"], 99), r["allele"], r["source"]))
    return rows


def spread(cells, drop_unknown_n=False, drop_cepam=False):
    """조건에 맞는 칸만 남겨 (최소, 최대, 쓴 칸 수)를 낸다."""
    c = [r for r in cells if r["kind"] == "in_vivo"]
    if drop_cepam:
        c = [r for r in c if r["source"] != "CEPAM_Klima2026"]
    if drop_unknown_n:
        c = [r for r in c if r["n_alleles"] is not None and r["n_alleles"] >= 10]
    else:
        c = [r for r in c if r["n_alleles"] is None or r["n_alleles"] >= 10]
    v = [r["value"] for r in c]
    return (min(v), max(v), len(v)) if len(v) >= 2 else (None, None, len(v))


def main():
    OUT.mkdir(parents=True, exist_ok=True)
    doi = load_dois()
    cpic, cepam = load_repo_tables()
    rows = build_rows(cpic, cepam, doi)

    cols = ["allele", "source", "substrate", "kind", "value", "lo", "hi", "n_study",
            "n_alleles", "denominator", "team", "pmid", "doi", "source_kind", "note"]
    with (OUT / "activity_matrix.tsv").open("w", newline="") as f:
        w = csv.DictWriter(f, fieldnames=cols, delimiter="\t", extrasaction="ignore")
        w.writeheader()
        for r in rows:
            w.writerow({k: ("" if r.get(k) is None else r.get(k, "")) for k in cols})

    iv = [r for r in rows if r["kind"] == "in_vivo" and r["source"] != "CEPAM_Klima2026"]
    hand = [r for r in iv if r["source"] != "CPIC_Caudle2020"]
    print(f"행렬 {len(rows)}칸 → {OUT / 'activity_matrix.tsv'}")
    print(f"  이 중 손으로 입력한 생체 내 칸: {len(hand)}  "
          f"(CEPAM 27칸·CPIC {len(cpic)}칸은 저장소 원자료에서 읽은 것)")
    srcs = {k: s for k, s in SOURCES.items()}
    print(f"출처 {len(srcs)}종 · 약물 "
          f"{len({x.strip() for s in srcs.values() for x in s['substrate'].replace('(TDM)','').split('·')})}종 "
          f"· **독립 연구팀 {len({s['group'] for s in srcs.values()})}곳** "
          f"({', '.join(sorted({s['group'] for s in srcs.values()}))})")
    print("  Lundbeck 3편은 같은 팀·같은 방법이고, Oslo 2편은 같은 TDM 코호트 계열이다 →")
    print("  '독립 재현'이라 부를 수 없다 (검토 지적)\n")

    SC = [("A", "전부(CEPAM·n미상 포함)", False, False),
          ("B", "엄격(n>=10만)", True, False),
          ("C", "CEPAM 제외", False, True),
          ("D", "엄격+CEPAM 제외", True, True)]
    hdr = (f"{'대립':<5}{'CPIC':>6}{'CEPAM':>7}{'|차|':>7}   " +
           "".join(f"{n:>22}" for n, *_ in SC))
    print(hdr)
    print(f"{'':<25}   " + "".join(f"{'최소~최대   비(칸)':>22}" for _ in SC))
    print("-" * len(hdr))
    counts = {n: [0, 0] for n, *_ in SC}
    for a in ALLELES:
        cells = [r for r in rows if r["allele"] == a]
        gap = abs(cpic[a] - cepam[a][0])
        line = f"{a:<5}{cpic[a]:>6.2f}{cepam[a][0]:>7.3f}{gap:>7.3f}   "
        for n, _lab, du, dc in SC:
            lo, hi, k = spread(cells, du, dc)
            if lo is None:
                line += f"{'칸 ' + str(k) + ' — 산출불가':>22}"
                continue
            ratio = (hi - lo) / gap if gap else float("inf")
            counts[n][1] += 1
            counts[n][0] += 1 if ratio > 1 else 0
            line += f"{lo:>7.3f}~{hi:<6.3f}{ratio:>5.1f}({k})"
        print(line)
    print("\n  |차| = |CPIC − CEPAM|   비 = (기질 간 최대−최소) / |차|")
    print("  비 > 1 이면 기질 선택이 두 체계 차이보다 결과를 더 움직인다")
    for n, lab, *_ in SC:
        w, t = counts[n]
        print(f"    시나리오 {n} ({lab}): 비>1 인 대립유전자 {w}/{t}종")
    print("\n  **A만 CEPAM을 양쪽에 쓴다**(|차|에도, 산포에도) → 독립 비교가 아니다.")
    print("  판정은 C·D 기준으로 쓴다.")

    print("\n분모(1.0의 정의)가 출처마다 다르다 — 산포의 일부는 기질이 아니라 이 차이다:")
    for k, s in SOURCES.items():
        print(f"  {k:<32} {s['denom']}")

    print("\nS3·S5가 재분류 동인으로 지목한 대립유전자:")
    for a in ["*2", "*41"]:
        print(f"  {a}  CPIC {cpic[a]:.2f} · CEPAM(타목시펜) {cepam[a][0]:.3f}")
        for r in [r for r in rows if r["allele"] == a and r["source"] != "CEPAM_Klima2026"
                  and r["kind"] in ("in_vivo", "pooled")]:
            v = f"{r['value']:.3f}" if r["value"] != "" else "분모로 묶임"
            na = f", 대립유전자 {r['n_alleles']}개" if r["n_alleles"] else ", 개수 미보고"
            print(f"       {v:>12}  {r['substrate']} (n={r['n_study']}{na}) [{r['team']}]")

    print("\n산포 순위 (시나리오 D 기준, 큰 것부터):")
    rank = []
    for a in ALLELES:
        lo, hi, k = spread([r for r in rows if r["allele"] == a], True, True)
        if lo is not None:
            rank.append((hi - lo, hi / lo if lo > 0 else float("inf"), a, k))
    for s_, f_, a, k in sorted(rank, reverse=True):
        print(f"  {a:<5} 산포 {s_:.3f} · 배수 {f_:>5.1f}x · 칸 {k}")
    if rank:
        print(f"  → 산포 최대는 {max(rank)[2]}. "
              f"초판이 '*2·*41이 가장 큰 둘'이라 적은 것은 틀렸다 (검토 지적)")


if __name__ == "__main__":
    main()
