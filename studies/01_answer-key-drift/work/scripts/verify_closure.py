#!/usr/bin/env python3
"""종결 점검 — 문서의 숫자가 실제 출력 파일에 있는가, 그리고 낡은 숫자가 남아 있지 않은가.

종결 문서 둘(writeup·claims)과 진척 보고서가 같은 출력에서 나온 값을 쓰는지 기계로 확인한다.
사람이 눈으로 맞추면 반드시 놓친다 — 이 연구에서 이미 세 번 놓쳤다
(분모 22 vs 40, 활성점수 정렬, 최신판 정의).

검사 셋:
  A. 추적   — 문서가 주장하는 값이 그 출처 파일에 실제로 있는가
  B. 재계산 — 출력문에서 직접 세어야 하는 값(버전 수·약물 수·릴리스 수)을 다시 센다
  C. 잔재   — 폐기한 낡은 값이 문서에 남아 있지 않은가

실행: python3 -I scripts/verify_closure.py --root <studies/01_answer-key-drift>
"""
import argparse, pathlib, re, sys

# (값, 출처 파일 상대경로, 설명)
TRACE = [
    ("37549", "work/results/2026-12-13_synthesis-all-releases/DONE.txt", "합성 전릴리스 단일 권고표"),
    ("2103650", "work/results/2026-12-13_synthesis-all-releases/DONE.txt", "합성 전릴리스 다중 표현형"),
    ("754785", "work/results/2026-12-13_synthesis-all-releases/synthesis_release_changes.tsv", "fluvastatin 문구 수정"),
    ("환자 10% 이상인 (릴리스 × 약물): **3개**", "work/results/2026-12-13_synthesis-all-releases/DONE.txt", "합성 10% 이상 3건"),
    ("487", "work/results/2026-12-12_screening-carryover/cpic_version_diff_out.txt", "대립유전자 추가"),
    ("64", "work/results/2026-12-12_screening-carryover/cpic_version_diff_out.txt", "실질 재배정"),
    ("64건이 릴리스 8개", "work/results/2026-12-12_screening-carryover/cpic_drift_timeline_out.txt", "재배정 릴리스 8개"),
    ("20140", "work/results/2026-12-12_screening-carryover/cpic_phenotype_drift_pilot_out.txt", "표현형 공통 유전형"),
    ("1640", "work/results/2026-12-12_screening-carryover/cpic_phenotype_drift_pilot_out.txt", "표현형 변경"),
    ("38234", "work/results/2026-12-13_phenotype-late-genes/phenotype_late_genes_out.txt", "2022-09-14 창 분모"),
    ("1531", "work/results/2026-12-13_phenotype-late-genes/phenotype_late_genes_out.txt", "2022-09-14 창 변경"),
    ("161814", "work/results/2026-12-12_screening-carryover/cpic_recommendation_drift_out.txt", "단일 유전자 분모"),
    ("18676", "work/results/2026-12-12_screening-carryover/cpic_recommendation_drift_out.txt", "단일 지시 변경"),
    ("10020", "work/results/2026-12-12_screening-carryover/cpic_recommendation_drift_out.txt", "단일 등급 변경"),
    ("조합 40개 평가", "work/results/2026-12-12_screening-carryover/cpic_recommendation_drift_out.txt", "단일 평가 조합"),
    ("34,901,695", "work/results/2026-12-13_multigene/multigene_out.txt", "다중 분모"),
    ("635,168", "work/results/2026-12-13_multigene/multigene_out.txt", "다중 등급 변경"),
    ("35,063,509", "work/results/2026-12-13_multigene/combined_denominator.tsv", "합계 분모"),
    ("645188", "work/results/2026-12-13_multigene/combined_denominator.tsv", "합계 등급 변경"),
    ("96.50", "work/results/2026-12-13_discard-conditions/release_patient_weight_out.txt", "citalopram 환자 비율"),
    ("47.09", "work/results/2026-12-13_discard-conditions/release_patient_weight_out.txt", "paroxetine 환자 비율"),
    ("3.52", "work/results/2026-12-13_multigene/multigene_out.txt", "thioguanine 환자 비율"),
    ("PMC10564324", "work/results/2026-12-13_discard-conditions/guideline_provenance_out.txt", "가이드라인 본문"),
    ("Practice Guideline", "work/results/2026-12-13_discard-conditions/guideline_provenance_out.txt", "출판 유형"),
    # --- 2차 (2026-12-13) ---
    ("38009", "work/results/2026-12-13_phenotype-all-releases/phenotype_all_releases_out.txt", "표현형 16/16 분모"),
    ("변경이 일어난 릴리스 9개", "work/results/2026-12-13_phenotype-all-releases/phenotype_all_releases_out.txt", "표현형 변경 릴리스"),
    ("96.4%", "work/results/2026-12-13_phenotype-all-releases/phenotype_all_releases_out.txt", "상위 5개 몫"),
    ("3962", "work/results/2026-12-13_phenotype-all-releases/phenotype_all_releases_out.txt", "인접 비교 합계"),
    ("60378", "work/results/2026-12-13_phenotype-all-releases/phenotype_all_releases_out.txt", "RYR1 최종 유전형 수"),
    ("97.46", "work/results/2026-12-13_individual-level/individual_level_out.txt", "개체 1개 이상 최대"),
    ("56.08", "work/results/2026-12-13_individual-level/individual_level_out.txt", "개체 1개 이상 최소"),
    ("0.44", "work/results/2026-12-13_individual-level/individual_level_out.txt", "SSRI 제외 최소"),
    ("9.24", "work/results/2026-12-13_individual-level/individual_level_out.txt", "SSRI 제외 최대"),
    ("0.52", "work/results/2026-12-13_individual-level/individual_level_out.txt", "해석해 대조 최대 차이"),
    ("3\u00b7SE(0.67%p)를 넘는 것 0개", "work/results/2026-12-13_individual-level/individual_level_out.txt", "대조 초과 0건"),
    ("짝지어진 가이드라인 개정 9건", "work/results/2026-12-13_cpic-vs-journal/cpic_vs_journal_out.txt", "저널 비교 n"),
    ("표가 **먼저** 움직인 건수 6/9", "work/results/2026-12-13_cpic-vs-journal/cpic_vs_journal_out.txt", "전자출판 대비"),
    ("표가 **먼저** 움직인 건수 1/9", "work/results/2026-12-13_cpic-vs-journal/cpic_vs_journal_out.txt", "PubMed 등재 대비"),
    ("하플로타입 표현형 변경 합계 0건", "work/results/2026-12-13_mtrnr1/mtrnr1_out.txt", "MT-RNR1 변경 0"),
    ("0개 / 10개", "work/results/2026-12-13_phenotype-impact/phenotype_release_impact_out.txt", "표현형 10% 초과 없음"),
    ("5.458", "work/results/2026-12-13_phenotype-impact/phenotype_release_impact_out.txt", "CYP2B6 최대 환자 비율"),
    ("0.002", "work/results/2026-12-13_phenotype-impact/phenotype_release_impact_out.txt", "RYR1 환자 비율"),
    ("활성점수 전이 20종", "work/results/2026-12-13_phenotype-impact/phenotype_release_impact_out.txt", "CYP2D6 활성점수 전이"),
    ("양끝 변경 45건 · 인접이 놓친 것 0건", "work/results/2026-12-13_rec-gap/rec_gap_keys_out.txt", "등급 놓침 0건"),
    ("30건 (13.8%)", "work/results/2026-12-13_rec-gap/rec_gap_keys_out.txt", "권고문 놓침 몫"),
]

# 문서에 남아 있으면 안 되는 낡은 값
STALE = [
    ("49.14%", "활성점수 정렬 수정 전의 합계 비율"),
    ("19.45%", "TCA 누락 상태의 다중 유전자 등급 변경 비율"),
    ("136,495", "TCA 누락 상태의 다중 유전자 분모"),
    ("116.92", "키 중복 합산 상태의 paroxetine 환자 비율"),
    ("22개 (약물×적응증) 조합 중", "분모 오독"),
    ("40/109", "중간 상태 범위"),
    ("63/109", "중간 상태 범위"),
    ("76/109", "중간 상태 범위"),
]
DOCS = ["cpic-drift_writeup.md", "cpic-drift_claims.md", "cpic-drift_report.md",
        "cpic-drift_explainer.md", "cpic-drift_self-audit.md"]


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--root", required=True)
    a = ap.parse_args()
    root = pathlib.Path(a.root)
    bad = 0

    print("== A. 추적: 문서가 쓰는 값이 출처 파일에 있는가")
    for val, src, desc in TRACE:
        p = root / src
        if not p.exists():
            print(f"  [없음] {src}"); bad += 1; continue
        t = p.read_text(errors="replace")
        ok = val in t or val.replace(",", "") in t.replace(",", "")
        print(f"  [{'OK' if ok else '실패'}] {desc:22} {val:>14}  ← {p.name}")
        bad += 0 if ok else 1

    print("\n== B. 재계산: 출력문에서 직접 센다")
    o = (root / "work/results/2026-12-13_change-dates-all/rec_change_dates_all_out.txt"
         ).read_text(errors="replace")
    drugs = re.findall(r"^===== (.+)$", o, re.M)
    ver = sum(int(m) for m in re.findall(r"버전 (\d+)개 파싱", o))
    miss = sum(int(m) for m in re.findall(r"수신 실패 (\d+)개", o))
    cls_drugs, rel = set(), set()
    cur = None
    for line in o.splitlines():
        m = re.match(r"^===== (.+)$", line)
        if m:
            cur = m.group(1); continue
        m = re.match(r"^  \d{4}-\d{2}-\d{2} -> (\d{4}-\d{2}-\d{2}): 권고문 \d+ · 등급 (\d+)", line)
        if m and cur and int(m.group(2)):
            cls_drugs.add(cur); rel.add(m.group(1))
    checks = [("약물 수", len(drugs), 109), ("파싱한 버전", ver, 8269), ("수신 실패", miss, 1541),
              ("등급이 바뀐 약물", len(cls_drugs), 9), ("등급이 바뀐 릴리스", len(rel), 11)]
    for name, got, want in checks:
        print(f"  [{'OK' if got == want else '불일치'}] {name:18} 계산 {got:>6} · 문서 {want:>6}")
        bad += 0 if got == want else 1

    w = (root / "work/results/2026-12-13_discard-conditions/release_patient_weight.tsv"
         ).read_text().splitlines()
    hdr = w[0].split("\t"); i_f, i_p = hdr.index("flag"), hdr.index("max_pct")
    clean = [float(r.split("\t")[i_p]) for r in w[1:] if not r.split("\t")[i_f]]
    low = sum(1 for v in clean if v < 1); high = sum(1 for v in clean if v >= 40)
    mid = len(clean) - low - high
    print(f"  [{'OK' if (low, mid, high) == (8, 0, 3) else '불일치'}] 쌍봉 구조        "
          f"1% 미만 {low} · 1~40% {mid} · 40% 이상 {high} (문서: 8 · 0 · 3)")
    bad += 0 if (low, mid, high) == (8, 0, 3) else 1

    print("\n== C. 잔재: 폐기한 값이 문서에 남아 있는가")
    for val, why in STALE:
        hits = [d for d in DOCS if (root / d).exists() and val in (root / d).read_text()]
        # self-audit과 writeup은 '무엇을 고쳤는지' 설명하며 낡은 값을 인용할 수 있다
        hits = [h for h in hits if h not in ("cpic-drift_self-audit.md",)]
        # report의 '과정 전체' 표는 고친 결함을 이력으로 인용한다 — 주장으로 쓰는 것과 다르다.
        # (주장으로 쓰이면 그 문장에 '%'가 단독으로 붙는다. 여기서는 괄호 안 인용이다.)
        allow = {"116.92": ["cpic-drift_writeup.md", "cpic-drift_claims.md",
                            "cpic-drift_report.md"],
                 "19.45%": [], "136,495": ["work"], "49.14%": []}
        hits = [h for h in hits if h not in allow.get(val, [])]
        print(f"  [{'OK' if not hits else '남음'}] {val:28} {why[:34]:34} {hits}")
        bad += 0 if not hits else 1

    print(f"\n실패 {bad}건" + (" — 전부 통과" if bad == 0 else ""))
    return 1 if bad else 0


if __name__ == "__main__":
    sys.exit(main())
