#!/usr/bin/env python3
"""폐기 조건 1 — 등급이 바뀐 **각 릴리스**가 환자 몇 %에 닿는가.

`rec_change_dates.py`는 "어느 릴리스에서 등급이 바뀌었나"까지만 센다(키 개수). 키 개수는
희귀 표현형과 흔한 표현형을 똑같이 한 개로 세므로, "편중인가 산재인가"를 가르지 못한다.
여기서 각 (릴리스 × 약물)의 **환자 비율**을 붙인다.

방법:
  · 바뀐 키 찾기: 그 릴리스 전후 두 권고표를 다시 읽어 'Classification of Recommendation'이
    달라진 키만 모은다(문구 변경은 제외).
  · 빈도 붙이기: 유전자별 **최신판** 이배체형표를 (표현형, 활성점수) **칸**으로 뭉친다.
    칸은 서로 겹치지 않으므로 칸 빈도를 더하면 이중 계산이 없다. 유전자 간에는 곱한다.
  · 릴리스의 환자 비율 = 바뀐 키에 해당하는 **칸들의** 빈도 합(집단별).
    키를 직접 더하면 안 된다 — 표가 (표현형)과 (표현형×활성점수) 키를 섞어 쓰면 같은 환자가
    두 키에 들어가 합이 1을 넘는다(첫 실행에서 paroxetine 116.92%).

가정과 한계(수치에 그대로 붙는다):
  · 빈도는 **최신판** 표현형 분포다. 그 릴리스 시점의 분포가 아니다 — 표현형 정의가 그 사이에
    바뀐 유전자에서는 근사다.
  · HWE, 유전자 간 독립. Σp<1인 유전자·집단에서는 하한.
  · 권고표에 없는 표현형(그 릴리스에 키가 추가·삭제된 경우)은 분자에서 빠진다.

실행: .venv/bin/python -I -W ignore scripts/release_patient_weight.py \
        --out-txt <rec_change_dates 출력문> --rec-cache <그 실행이 쓴 캐시> \
        --dip-cache <이배체형 캐시> --out <결과 폴더>
"""
import argparse, collections, csv, importlib.util, json, pathlib, re, sys

HERE = pathlib.Path(__file__).resolve().parent
spec = importlib.util.spec_from_file_location("mg", HERE / "cpic_multigene_drift.py")
mg = importlib.util.module_from_spec(spec); spec.loader.exec_module(mg)

RE_DRUG = re.compile(r"^===== (.+)$")
RE_CH = re.compile(r"^  (\d{4}-\d{2}-\d{2}) -> (\d{4}-\d{2}-\d{2}): 권고문 (\d+) · 등급 (\d+)")


def parse_releases(path):
    """[(약물, 이전 날짜, 릴리스 날짜, 등급 변경 키 수)] — 등급 변경이 있는 것만."""
    out, drug = [], None
    for line in open(path, encoding="utf-8", errors="replace"):
        m = RE_DRUG.match(line.rstrip("\n"))
        if m:
            drug = m.group(1).strip(); continue
        m = RE_CH.match(line.rstrip("\n"))
        if m and drug and int(m.group(4)):
            out.append((drug, m.group(1), m.group(2), int(m.group(4))))
    return out


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--out-txt", required=True)
    ap.add_argument("--rec-cache", required=True)
    ap.add_argument("--dip-cache", required=True)
    ap.add_argument("--out", required=True)
    a = ap.parse_args()
    recc, dipc = pathlib.Path(a.rec_cache), pathlib.Path(a.dip_cache)
    out = pathlib.Path(a.out); out.mkdir(parents=True, exist_ok=True)

    rel = parse_releases(a.out_txt)
    print(f"등급 변경이 있는 (약물 × 릴리스) {len(rel)}건\n")
    if not rel:
        return 0

    arts = mg.api("file_artifact?select=*")
    rec_arts = {r["filename"].replace(" recommendation.xlsx", ""): r
                for r in arts if r["type"] == "RECOMMENDATION"}
    dip_arts = {r["filename"].split("_")[0].upper(): r
                for r in arts if r["type"] == "DIPLOTYPE_PHENOTYPE"}
    F = collections.defaultdict(dict)
    for r in mg.api("population_frequency_view?select=genesymbol,name,population_group,"
                    "freq_weighted_avg"):
        if r["freq_weighted_avg"] is not None:
            F[(r["genesymbol"].upper(), r["population_group"])][r["name"]] = r["freq_weighted_avg"]
    groups = sorted({g for _, g in F})

    # 유전자별 최신판 **칸** 빈도: {gene: {group: {(pheno, AS): freq}}}. 칸은 서로 배타적이다.
    CELL = {}

    def cells(gene):
        if gene in CELL:
            return CELL[gene]
        art = dip_arts.get(gene)
        if not art:
            CELL[gene] = None; return None
        dest = dipc / re.search(r"/report/(\d{4}-\d{2}-\d{2})/", art["url"]).group(1) / f"{gene}.xlsx"
        ok, _ = mg.fetch(art["url"], dest)
        tab = mg.read_dip(dest, gene) if ok else None
        if not tab:
            CELL[gene] = None; return None
        acc = {g: collections.Counter() for g in groups}
        for d, cell in tab.items():
            ab = mg.split_dip(d)
            if not ab:
                continue
            for g in groups:
                f = F.get((gene, g), {})
                pa, pb = f.get(ab[0]), f.get(ab[1])
                if pa is None or pb is None:
                    continue
                acc[g][cell] += pa * pa if ab[0] == ab[1] else 2 * pa * pb
        CELL[gene] = acc
        return acc

    rows = []
    for drug, d0, d1, n_cls in rel:
        art = rec_arts.get(drug)
        if not art:
            print(f"  {drug}: 권고 파일 없음"); continue
        fn = art["filename"].replace(" ", "_")
        tabs = {}
        for d in (d0, d1):
            p = recc / d / fn
            try:
                tabs[d] = mg.read_rec(p) if p.exists() else None
            except Exception as e:
                tabs[d] = None
                print(f"  {drug} {d}: 파싱실패 {str(e)[:40]}")
        if not (tabs.get(d0) and tabs.get(d1)):
            print(f"  {drug} {d0}->{d1}: 캐시에 파일 없음 — 건너뜀"); continue
        for sheet in sorted(set(tabs[d0]) & set(tabs[d1])):
            o, n = tabs[d0][sheet], tabs[d1][sheet]
            genes, as_genes = n["genes"], n["as_genes"]
            both = set(o["tab"]) & set(n["tab"])
            changed = {k for k in both if o["tab"][k][1] != n["tab"][k][1]}
            if not changed:
                continue
            # 구조 개편 감지: 같은 이름의 시트가 다른 적응증을 담게 되면 키는 그대로인데 내용이
            # 통째로 바뀐다(2021-06-14 phenytoin의 'pht use >3mos' 시트가 HLA-B 재사용 권고에서
            # CYP2C9 용량 권고로 교체됐다). 그런 릴리스의 '등급 변경'은 권고의 변경이 아니다.
            txt_moved = sum(1 for k in both if o["tab"][k][0] != n["tab"][k][0])
            restructure = len(both) >= 3 and txt_moved == len(both)
            cs = {g: cells(g) for g in genes}
            missing = [g for g in genes if not cs[g]]
            if missing:
                rows.append({"release": d1, "prev": d0, "drug": drug, "sheet": sheet,
                             "genes": ";".join(genes), "n_keys_class_changed": len(changed),
                             "max_group": "", "max_pct": 0.0, "cells_hit": 0,
                             "flag": "빈도 없는 유전자",
                             "genes_without_freq": ";".join(missing),
                             **{f"pct_{g}": 0.0 for g in groups}})
                continue
            # 칸의 곱집합. 각 조합은 서로 배타적이므로 빈도를 그냥 더한다.
            per_gene = [sorted(cs[g][groups[0]]) for g in genes]
            frac = collections.Counter(); hit = 0
            for combo in __import__("itertools").product(*per_gene):
                phenos = [c[0] for c in combo]
                smap = {g: c[1] for g, c in zip(genes, combo)}
                scores = [smap[g] for g in as_genes if g in smap]
                key = next((k for k in (tuple(phenos), tuple(phenos) + tuple(scores))
                            if k in changed), None)
                if key is None:
                    continue
                hit += 1
                for grp in groups:
                    f = 1.0
                    for g, c in zip(genes, combo):
                        f *= cs[g][grp].get(c, 0.0)
                    frac[grp] += f
            top = sorted(frac.items(), key=lambda kv: -kv[1])
            rows.append({"release": d1, "prev": d0, "drug": drug, "sheet": sheet,
                         "genes": ";".join(genes), "n_keys_class_changed": len(changed),
                         "max_group": top[0][0] if top else "",
                         "max_pct": 100 * (top[0][1] if top else 0), "cells_hit": hit,
                         "flag": ("구조 개편 의심" if restructure else
                                  "환산 불가(판정불가 유전형)" if hit == 0 else ""),
                         "genes_without_freq": "",
                         **{f"pct_{g}": 100 * frac.get(g, 0.0) for g in groups}})

    rows.sort(key=lambda r: -r["max_pct"])
    print(f"\n{'릴리스':12} {'약물':22} {'유전자':16} {'등급변경 키':>10} {'최대 환자 비율':>14}  (집단)")
    for r in rows:
        print(f"{r['release']:12} {r['drug'][:22]:22} {r['genes'][:16]:16} "
              f"{r['n_keys_class_changed']:>10} {r['max_pct']:>13.2f}%  ({r['max_group']})"
              + (f"  ← {r['flag']}" if r.get("flag") else ""))
    big = [r for r in rows if r["max_pct"] >= 10]
    clean = [r for r in big if not r.get("flag")]
    print(f"\n환자 10% 이상: {len(big)}건 (릴리스 {sorted({r['release'] for r in big})})")
    print(f"그중 구조 개편·환산 불가를 뺀 것: {len(clean)}건"
          + (f" → 릴리스 {sorted({r['release'] for r in clean})}" if clean else ""))
    unres = [r for r in rows if r.get("flag")]
    print(f"깃발이 붙은 (릴리스 × 약물): {len(unres)}건 — "
          f"구조 개편 {sum(1 for r in unres if r['flag'].startswith('구조'))}, "
          f"환산 불가 {sum(1 for r in unres if r['flag'].startswith('환산'))}, "
          f"빈도 없음 {sum(1 for r in unres if r['flag'].startswith('빈도'))}")
    if rows:
        with (out / "release_patient_weight.tsv").open("w", newline="") as f:
            w = csv.DictWriter(f, delimiter="\t", fieldnames=list(rows[0].keys()))
            w.writeheader(); w.writerows(rows)
        print(f"표: {out/'release_patient_weight.tsv'}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
