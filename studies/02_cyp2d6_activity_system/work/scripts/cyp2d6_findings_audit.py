#!/usr/bin/env python3
"""연구 02(CYP2D6 활성체계 검증)의 '심판 대상'인 CPIC 활성값이 무엇으로 매겨졌는지 센다.

답지감사(studies/00_debates/.../cpic_evidence_audit.py)의 질문을 연구 02의 집합에 적용한다.
감사 쪽 '관문'(정의 변이 1개·미스센스)은 DMS 대조용 정의라 CYP2D6에서 6개로 줄어든다.
연구 02가 실제로 쓰는 집합은 **활성값(activityvalue)이 달린 대립유전자 전체**이므로
그쪽을 대상으로 한다.

세는 것:
  1) activityvalue가 달린 대립유전자 수, 기능등급 확정 수
  2) strength 분포 (Limited 비율)
  3) findings 본문의 근거 유형 (문자열 heuristic — 수동 검증 전)
  4) findings가 변이효과 예측기를 인용하는가 (TPMT/NUDT15에서 100%였던 그 문장)
  5) PK-DB 덱스트로메토르판 연구에 실제로 등장하는 대립유전자만 따로

사용: .venv/bin/python studies/02_cyp2d6_activity_system/work/scripts/cyp2d6_findings_audit.py
"""
import collections, json, re, sys, urllib.request

API = "https://api.cpicpgx.org/v1"
UA = {"User-Agent": "research-cyp2d6-audit/1.0"}
VITRO = re.compile(r"in vitro", re.I)
VIVO = re.compile(r"\bpatient|\bsubject|in vivo|healthy volunteer", re.I)
PRED = re.compile(r"variant effect predictor|in silico|predict(ed|s|ion)? ", re.I)
UNGRADED = (None, "Uncertain function", "Unknown function", "n/a")


def get(path):
    url = f"{API}/{path}"
    with urllib.request.urlopen(urllib.request.Request(url, headers=UA), timeout=60) as r:
        return json.loads(r.read())


def main():
    rows = get("allele?genesymbol=eq.CYP2D6&select=name,clinicalfunctionalstatus,"
               "activityvalue,strength,findings,citations")
    graded = [r for r in rows if r.get("clinicalfunctionalstatus") not in UNGRADED]
    withav = [r for r in rows if r.get("activityvalue") not in (None, "", "n/a")]

    print(f"CPIC CYP2D6 대립유전자 전체: {len(rows)}")
    print(f"  기능 등급 확정: {len(graded)}")
    print(f"  활성값(activityvalue) 있음: {len(withav)}   <- 연구 02가 쓰는 집합")

    for label, subset in (("활성값 보유 집합", withav), ("등급 확정 전체", graded)):
        print(f"\n=== {label} (n={len(subset)})")
        st = collections.Counter((r.get("strength") or "(없음)") for r in subset)
        for k, v in st.most_common():
            print(f"  strength {k:<28} {v:>4}  ({v/len(subset)*100:.0f}%)")
        nof = sum(1 for r in subset if not (r.get("findings") or "").strip())
        print(f"  findings 공백: {nof} / {len(subset)}")
        vit = [r for r in subset if VITRO.search(r.get("findings") or "")]
        viv = [r for r in subset if VIVO.search(r.get("findings") or "")]
        only_vit = [r for r in vit if r not in viv]
        pred = [r for r in subset if PRED.search(r.get("findings") or "")]
        print(f"  in vitro 언급: {len(vit)}   사람 근거 언급: {len(viv)}   "
              f"in vitro 전용: {len(only_vit)} ({len(only_vit)/len(subset)*100:.0f}%)")
        print(f"  예측기/in silico 인용: {len(pred)} ({len(pred)/len(subset)*100:.0f}%)")
        if pred:
            for r in pred[:5]:
                txt = re.sub(r"\s+", " ", r["findings"])[:160]
                print(f"    - {r['name']}: {txt}")
        lens = sorted(len(r.get("findings") or "") for r in subset)
        med = lens[len(lens)//2] if lens else 0
        print(f"  findings 길이 중위: {med}자")
        cits = collections.Counter()
        for r in subset:
            for c in (r.get("citations") or []):
                cits[str(c)] += 1
        if cits:
            top = cits.most_common(3)
            print(f"  최다 인용 PMID: " + ", ".join(f"{p}({n}개)" for p, n in top))
            print(f"  인용 PMID 종류: {len(cits)}")

    # PK-DB 덱스트로메토르판 연구에 등장하는 대립유전자
    try:
        import csv, pathlib
        p = pathlib.Path("resources/lit-sweep/round2/pkdb_genotype_rows.tsv")
        txt = p.read_text(encoding="utf-8", errors="replace")
        found = set(re.findall(r"CYP2D6[^\t\n]*?(\*\d+[A-Za-z]?)", txt))
        print(f"\n=== PK-DB 유전형 행에 등장하는 CYP2D6 대립유전자: {len(found)}종")
        byname = {r["name"]: r for r in rows}
        hit = [byname[a] for a in sorted(found) if a in byname]
        print(f"  CPIC에 매칭: {len(hit)}")
        miss = sorted(a for a in found if a not in byname)
        if miss:
            print(f"  CPIC 미매칭: {' '.join(miss)}")
        if hit:
            st = collections.Counter((r.get("strength") or "(없음)") for r in hit)
            print("  이들의 strength 분포: " + ", ".join(f"{k}={v}" for k, v in st.most_common()))
            nof = sum(1 for r in hit if not (r.get("findings") or "").strip())
            print(f"  이들 중 findings 공백: {nof} / {len(hit)}")
            print("  대립유전자별:")
            for r in sorted(hit, key=lambda x: x["name"]):
                f = re.sub(r"\s+", " ", (r.get("findings") or ""))
                print(f"    {r['name']:<8} av={str(r.get('activityvalue')):<6} "
                      f"strength={str(r.get('strength')):<20} findings={len(f)}자")
    except FileNotFoundError:
        print("\n(PK-DB 유전형 파일 없음 — 건너뜀)")


if __name__ == "__main__":
    main()
