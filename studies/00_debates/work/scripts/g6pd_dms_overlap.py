#!/usr/bin/env python3
"""Q17 — Geck 2026의 G6PD 다중화 측정과 CPIC G6PD 기능 등급이 몇 개 변이에서 1:1로 붙는가.

6차 판정문의 후보 F의 첫 관문이다. 사전 기준: **20개 미만이면 F를 폐기한다.**

왜 묻는가: Geck 2026(Genome Biol, PMC13455394)은 자기 점수를 표현형·2024 WHO class·ClinVar와
대조했고, CPIC 기능 등급과는 대조하지 않았다(본문 CPIC 언급 1회, 참고문헌).
투약 권고가 걸린 답지는 CPIC다.

하는 일:
  1. CPIC API로 G6PD 관문 집합을 만든다 — 등급 확정 ∧ 정의 변이 1개 ∧ 미스센스 (cpic_gate.py와 동일 기준)
  2. MaveDB에서 Geck의 score set 3종(활성=yeast growth, 발현=VAMP-seq, 결합)의 점수표를 받는다
  3. 단백질 변화(p.Xnnn Y)로 교집합을 센다

실행:
  .venv/bin/python studies/00_debates/work/scripts/g6pd_dms_overlap.py \
      --out studies/00_debates/work/results/2026-12-11_g6pd-cpic-overlap
"""
import argparse
import collections
import csv
import io
import json
import pathlib
import re
import sys
import urllib.request

CPIC = "https://api.cpicpgx.org/v1"
MAVE = "https://api.mavedb.org/api/v1"
UA = {"User-Agent": "research-answer-key-audit/1.0"}

# cpic_gate.py와 같은 패턴: 1문자 코드 미스센스, 종결은 제외
MISSENSE = re.compile(r"^p\.[A-Z]\d+[A-Z]$|^p\.[A-Z][a-z]{2}\d+[A-Z][a-z]{2}$")
STOP = re.compile(r"Ter|\*|X$")

AA3 = {
    "Ala": "A", "Arg": "R", "Asn": "N", "Asp": "D", "Cys": "C", "Gln": "Q", "Glu": "E",
    "Gly": "G", "His": "H", "Ile": "I", "Leu": "L", "Lys": "K", "Met": "M", "Phe": "F",
    "Pro": "P", "Ser": "S", "Thr": "T", "Trp": "W", "Tyr": "Y", "Val": "V",
}

# Geck 2026의 score set (urn, 축 이름). 출처: MaveDB 검색 응답
#   studies/00_debates/work/results/2026-12-11_mave-vep-benchmark/raw/G2_지지_27bfc9bb.txt
SCORE_SETS = [
    ("urn:mavedb:00001266-a-1", "활성(yeast growth)"),
    ("urn:mavedb:00001266-b-1", "발현(VAMP-seq)"),
    ("urn:mavedb:00001266-0-1", "결합(combined)"),
]


def fetch(url, data=None):
    headers = dict(UA)
    body = None
    if data is not None:
        headers["Content-Type"] = "application/json"
        body = json.dumps(data).encode()
    req = urllib.request.Request(url, data=body, headers=headers)
    with urllib.request.urlopen(req, timeout=120) as r:
        return r.read()


def norm(p):
    """단백질 변화를 1문자 코드로 정규화한다. p.Ser188Phe -> S188F"""
    p = (p or "").strip()
    m = re.match(r"^p\.([A-Z][a-z]{2})(\d+)([A-Z][a-z]{2})$", p)
    if m and m.group(1) in AA3 and m.group(3) in AA3:
        return f"{AA3[m.group(1)]}{m.group(2)}{AA3[m.group(3)]}"
    m = re.match(r"^p\.([A-Z])(\d+)([A-Z])$", p)
    if m:
        return f"{m.group(1)}{m.group(2)}{m.group(3)}"
    return None


def cpic_gate():
    """G6PD 관문: 등급 확정 ∧ 정의 변이 1개 ∧ 미스센스."""
    urls = []

    def get(path):
        u = f"{CPIC}/{path}"
        urls.append(u)
        return json.loads(fetch(u))

    alleles = get("allele?genesymbol=eq.G6PD&select=id,name,clinicalfunctionalstatus,strength")
    defs = get("allele_definition?genesymbol=eq.G6PD&select=id,name")
    locs = get("sequence_location?genesymbol=eq.G6PD&select=id,name,proteinlocation")
    alv = get("allele_location_value?select=alleledefinitionid,locationid"
              f"&alleledefinitionid=in.({','.join(str(d['id']) for d in defs)})")

    loc_by_id = {l["id"]: l for l in locs}
    vars_by_def = collections.defaultdict(list)
    for row in alv:
        vars_by_def[row["alleledefinitionid"]].append(row["locationid"])

    meta = {a["name"]: (a.get("clinicalfunctionalstatus"), a.get("strength")) for a in alleles}
    ungraded = (None, "Uncertain function", "Unknown function", "Uncertain Function")

    gate = []
    for d in defs:
        ids = vars_by_def.get(d["id"], [])
        status, strength = meta.get(d["name"], (None, None))
        if status in ungraded or len(ids) != 1:
            continue
        pl = ((loc_by_id.get(ids[0]) or {}).get("proteinlocation") or "").strip()
        if not MISSENSE.match(pl) or STOP.search(pl):
            continue
        key = norm(pl)
        if key:
            gate.append({"allele": d["name"], "protein": pl, "key": key,
                         "status": status, "strength": strength})
    return gate, len(alleles), urls


def mave_scores(urn):
    """score set의 점수표(CSV)를 받아 {1문자 단백질변화: 점수} 로 만든다."""
    url = f"{MAVE}/score-sets/{urn}/scores"
    raw = fetch(url).decode("utf-8", "replace")
    rows = list(csv.DictReader(io.StringIO(raw)))
    out, dup = {}, 0
    for r in rows:
        key = norm(r.get("hgvs_pro") or "")
        if key is None:
            continue
        s = r.get("score")
        try:
            val = float(s)
        except (TypeError, ValueError):
            continue
        if key in out:
            dup += 1
            continue
        out[key] = val
    return out, len(rows), dup, url


def mave_target_sequence(urn):
    """score set의 타깃 단백질 서열과 외부 식별자를 받는다.

    좌표계 확인용이다. 이것 없이 키(ref+pos+alt)만 맞추면, 두 출처가 다른 isoform을
    쓰고 있어도 겹침이 조용히 0이 되고 그 구분을 할 수 없다.
    """
    url = f"{MAVE}/score-sets/{urn}"
    d = json.loads(fetch(url))
    for g in d.get("targetGenes") or []:
        ts = g.get("targetSequence") or {}
        seq = ts.get("sequence")
        if seq:
            ext = {x.get("identifier", {}).get("dbName"): x.get("identifier", {}).get("identifier")
                   for x in (g.get("externalIdentifiers") or [])}
            return seq, ext, url
    return None, {}, url


def check_coords(gate, seq):
    """CPIC의 참조 아미노산이 MaveDB 타깃 서열과 맞는지 센다.

    돌려주는 것: (일치 수, 불일치 목록). 불일치는 두 출처의 좌표계가 어긋났다는 신호이거나
    CPIC 레코드 자체의 오류다. 둘을 가르려면 위치별로 봐야 한다.
    """
    ok, bad = 0, []
    for g in gate:
        ref, pos = g["key"][0], int(g["key"][1:-1])
        if 1 <= pos <= len(seq) and seq[pos - 1] == ref:
            ok += 1
        else:
            actual = seq[pos - 1] if 1 <= pos <= len(seq) else "?"
            bad.append((g["allele"], g["protein"], g["key"], actual))
    return ok, bad


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--out", required=True)
    a = ap.parse_args()
    outdir = pathlib.Path(a.out)
    outdir.mkdir(parents=True, exist_ok=True)

    gate, n_alleles, cpic_urls = cpic_gate()
    print("== 조회 URL (CPIC)")
    for u in cpic_urls:
        print("  ", u[:150])
    print(f"\n== CPIC G6PD: 대립유전자 {n_alleles}개 → 관문 {len(gate)}개")
    print("   관문 = 등급 확정 ∧ 정의 변이 1개 ∧ 미스센스 (종결 제외)")
    by_status = collections.Counter(g["status"] for g in gate)
    for k, v in sorted(by_status.items()):
        print(f"   {k:<28} {v:>4}")

    # 표본 단위 점검: 같은 단백질 변화를 가진 대립유전자가 둘 이상인가 (의사반복)
    key_count = collections.Counter(g["key"] for g in gate)
    repeats = {k: c for k, c in key_count.items() if c > 1}
    print(f"\n   표본 단위는 **대립유전자**다: {len(gate)}개, 고유 단백질 변화 {len(key_count)}개")
    for k, c in sorted(repeats.items()):
        print(f"   의사반복: {k} ×{c} — {[g['allele'] for g in gate if g['key'] == k]}")

    axes = {}
    print()
    for urn, label in SCORE_SETS:
        scores, nrow, dup, url = mave_scores(urn)
        axes[label] = scores
        print(f"== MaveDB {urn} — {label}")
        print(f"   {url}")
        print(f"   점수표 {nrow}행 → 미스센스 1:1 키 {len(scores)}개 (중복 키 {dup}건 무시)")

    # 축 사이의 포함 관계: "양 축" 수가 새 정보인지 아닌지를 가른다
    act, abu = set(axes["활성(yeast growth)"]), set(axes["발현(VAMP-seq)"])
    print(f"\n== 축 사이 포함 관계 (전체 키 기준)")
    print(f"   활성 {len(act)} ⊆ 발현 {len(abu)} ? {act <= abu}  (활성−발현 차집합 {len(act - abu)}개)")
    if act <= abu:
        print("   → 활성이 측정된 변이는 모두 발현도 측정됐다. 따라서 아래의 '양 축' 수는")
        print("      활성 축 수와 **구조적으로 같고**, 새 정보가 아니다.")

    # 좌표계 확인 — 이것 없이는 겹침 수를 해석할 수 없다
    seq, ext, surl = mave_target_sequence(SCORE_SETS[0][0])
    print(f"\n== 좌표계 확인")
    print(f"   {surl}")
    if seq:
        print(f"   MaveDB 타깃 서열 길이 {len(seq)} aa, 외부 식별자 {ext}")
        ok, bad = check_coords(gate, seq)
        print(f"   CPIC 관문 {len(gate)}개 중 참조 아미노산이 타깃 서열과 일치하는 것 {ok}개")
        for allele, prot, key, actual in bad:
            print(f"   **불일치**: {allele} {prot} (키 {key}) — 서열 {key[1:-1]}번은 '{actual}'")
        if ok >= len(gate) - 2:
            print("   → 두 출처는 같은 isoform·같은 번호를 쓴다. 겹침 수는 좌표계 어긋남의 산물이 아니다.")
    else:
        print("   타깃 서열을 못 받았다 — 좌표계 미확인 [모름]")
        bad = []

    print("\n== 겹침 (관문 대립유전자 기준)")
    # 참조 아미노산이 CPIC 쪽에서 틀린 경우(위 불일치)는 위치+대체 아미노산으로 한 번 더 찾는다.
    bad_keys = {b[2]: b[3] for b in bad}
    rescued = []
    for g in gate:
        hit = {lab: axes[lab].get(g["key"]) for lab in axes}
        if g["key"] in bad_keys and all(v is None for v in hit.values()):
            alt_key = f"{bad_keys[g['key']]}{g['key'][1:]}"   # 서열의 실제 참조 AA로 교체
            alt_hit = {lab: axes[lab].get(alt_key) for lab in axes}
            if any(v is not None for v in alt_hit.values()):
                hit = alt_hit
                rescued.append((g["allele"], g["key"], alt_key))
        g["hit"] = hit
    for allele, k, ak in rescued:
        print(f"   참조 AA 교정 후 회수: {allele} {k} → {ak}")

    counts = {lab: sum(1 for g in gate if g["hit"][lab] is not None) for lab in axes}
    both = sum(1 for g in gate if g["hit"]["활성(yeast growth)"] is not None
               and g["hit"]["발현(VAMP-seq)"] is not None)
    for lab, c in counts.items():
        print(f"   {lab:<22} {c:>4} / {len(gate)}")
    print(f"   {'활성 ∧ 발현 (양 축)':<22} {both:>4} / {len(gate)}")

    print("\n== 등급별 겹침 (양 축 기준) — 클래스 공백 점검")
    cross = collections.Counter(
        g["status"] for g in gate
        if g["hit"]["활성(yeast growth)"] is not None and g["hit"]["발현(VAMP-seq)"] is not None)
    for k, v in sorted(cross.items()):
        print(f"   {k:<28} {v:>4}")
    normals = [g for g in gate if g["status"] and g["status"].endswith("Normal")]
    normal_both = [g for g in normals
                   if g["hit"]["활성(yeast growth)"] is not None
                   and g["hit"]["발현(VAMP-seq)"] is not None]
    print(f"\n   정상 기능(IV/Normal) 관문 {len(normals)}개 중 양 축 측정된 것 {len(normal_both)}개")
    for g in normal_both:
        print(f"     {g['allele']} {g['protein']} 활성={g['hit']['활성(yeast growth)']:.4f} "
              f"발현={g['hit']['발현(VAMP-seq)']:.4f}")

    print(f"\n== 관문 통과 판정: 양 축 {both}개 — 사전 기준 20개 "
          f"{'이상 → F 진행' if both >= 20 else '미만 → F 폐기'}")

    path = outdir / "g6pd_cpic_dms_merged.tsv"
    with path.open("w", newline="") as f:
        w = csv.writer(f, delimiter="\t")
        w.writerow(["allele", "protein", "key", "clinicalfunctionalstatus", "strength",
                    "activity_yeast", "abundance_vampseq", "combined"])
        for g in sorted(gate, key=lambda x: x["key"]):
            w.writerow([g["allele"], g["protein"], g["key"], g["status"], g["strength"],
                        g["hit"]["활성(yeast growth)"], g["hit"]["발현(VAMP-seq)"],
                        g["hit"]["결합(combined)"]])
    print(f"\n병합표: {path}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
