"""S2 — PK-DB 유전형·표현형 476행에 보고 등급 A/B/C/D를 붙인다.

규칙은 `work/results/s2_classification_rules.md`와 같다. 이 코드가 기준이다.
손으로 등급을 고치지 않는다. 규칙을 바꾸려면 문서와 코드를 함께 고치고 다시 돌린다.

사용:
    python3 classify.py --rows <pkdb_genotype_rows.tsv> --out <classified_rows.tsv> --counts <s2_counts.md>
"""
import argparse, collections, csv, re, sys

CATEGORIES = {"em", "im", "pm", "um", "nm", "rm", "am", "irm"}  # 대사 표현형 범주 어휘
NR_TOKENS = {"nr", "n.r.", "na", "n/a", "not reported", "not-reported"}
UNKNOWN_ALLELE = re.compile(r"\*(other|x|unknown|\?)|/null|null/", re.I)
NEGATIVE = re.compile(r"^\s*no\s+\*", re.I)
STRUCTURAL = {"wildtype gene", "gene duplication", "wild type gene", "duplication"}
# 변이 수준: c.521 T/C, C3435T C/T, g.11187 G/A, rs… 꼴
VARIANT_LEVEL = re.compile(r"^\s*(c\.|g\.|p\.|rs\d|[ACGT]?\d{3,}[ACGT]?(/[ACGT])?\s)", re.I)
HAPLO_STRING = re.compile(r"^[ACGT]{2,}$")
STAR_PAIR = re.compile(r"^\s*\*[^/\s]+\s*/\s*\*[^/\s]+\s*$")
CNV_UNSPEC = re.compile(r"\*\d+x[nN](?![0-9])")
CNV_NUM = re.compile(r"\*\d+x(\d+)")


def classify(measurement_type: str, choice: str):
    """한 행의 (등급, 이유)를 돌려준다. 판정 순서는 C -> A -> B -> D."""
    c = (choice or "").strip()
    low = c.lower()

    # --- C. 결측을 어휘로 밝혔다
    if c == "" or low in {"none", "null"}:
        return "C", "empty_choice"
    if low in NR_TOKENS:
        return "C", "explicit_nr"
    if "not-reported" in low or "not reported" in low:
        return "C", "not_reported_vocab"

    # --- D 중 A보다 먼저 걸러야 하는 것 (star 꼴이지만 번역 불가)
    if NEGATIVE.match(c):
        return "D", "negative_statement"
    if CNV_UNSPEC.search(c):
        return "D", "cnv_unspecified"
    if UNKNOWN_ALLELE.search(c):
        return "D", "unknown_allele"

    # --- A. 대립유전자 수준 디플로타입
    if STAR_PAIR.match(c):
        return "A", "star_diplotype_cnv" if CNV_NUM.search(c) else "star_diplotype"

    # --- B. 범주
    parts = [p.strip().lower() for p in re.split(r"[/,;]", low) if p.strip()]
    if parts and all(p in CATEGORIES for p in parts):
        return ("B", "category_single") if len(set(parts)) == 1 else ("B", "ambiguous_category")

    # --- D. 나머지
    if low in STRUCTURAL:
        return "D", "structural_statement"
    if VARIANT_LEVEL.match(c) or re.match(r"^[ACGT]\d+[ACGT]/?[ACGT]?\s", c):
        return "D", "variant_level"
    if HAPLO_STRING.match(c):
        return "D", "haplotype_string"
    if "/" in c and any(ch.isdigit() for ch in c):
        return "D", "variant_level"
    return "D", "unclassified"


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--rows", required=True)
    ap.add_argument("--out", required=True)
    ap.add_argument("--counts", required=True)
    a = ap.parse_args()

    with open(a.rows, encoding="utf-8") as fh:
        rows = [r for r in csv.DictReader(fh, delimiter="\t")]
    rows = [r for r in rows if r.get("measurement_type") != "measurement_type"]  # 페이지 머리 중복 제거

    grade_rows = collections.Counter()
    grade_people = collections.Counter()
    grade_studies = collections.defaultdict(set)
    reason_rows = collections.Counter()
    mt_grade = collections.defaultdict(collections.Counter)
    nr_vocab = 0

    with open(a.out, "w", encoding="utf-8", newline="") as fh:
        w = csv.writer(fh, delimiter="\t")
        w.writerow(["study_sid", "study_name", "group_pk", "group_count",
                    "measurement_type", "choice", "grade", "reason"])
        for r in rows:
            g, why = classify(r["measurement_type"], r["choice"])
            w.writerow([r["study_sid"], r["study_name"], r["group_pk"], r["group_count"],
                        r["measurement_type"], r["choice"], g, why])
            grade_rows[g] += 1
            reason_rows[why] += 1
            grade_studies[g].add(r["study_sid"])
            mt_grade[r["measurement_type"]][g] += 1
            try:
                grade_people[g] += int(r["group_count"])
            except (TypeError, ValueError):
                pass
            if why in {"explicit_nr", "not_reported_vocab"}:
                nr_vocab += 1

    total = sum(grade_rows.values())
    out = [f"# S2 집계 — 보고 등급 분포\n",
           f"대상 {total}행 · 고유 연구 {len({r['study_sid'] for r in rows})}개. "
           f"규칙 `s2_classification_rules.md`, 코드 `work/scripts/classify.py`.\n",
           "| 등급 | 행 | 비율 | 연구 | 인원 합 |", "|---|---|---|---|---|"]
    for g in "ABCD":
        out.append(f"| {g} | {grade_rows[g]} | {grade_rows[g]/total:.3f} | "
                   f"{len(grade_studies[g])} | {grade_people[g]} |")
    out += ["", "## 이유별", "", "| 이유 | 행 |", "|---|---|"]
    for why, n in reason_rows.most_common():
        out.append(f"| `{why}` | {n} |")
    out += ["", "## 측정유형 × 등급", "", "| 측정유형 | A | B | C | D |", "|---|---|---|---|---|"]
    for mt, cnt in sorted(mt_grade.items(), key=lambda kv: -sum(kv[1].values())):
        out.append(f"| {mt} | {cnt['A']} | {cnt['B']} | {cnt['C']} | {cnt['D']} |")
    out += ["", f"`*-not-reported`·`NR` 계열 어휘를 쓴 행: **{nr_vocab}**"]
    open(a.counts, "w", encoding="utf-8").write("\n".join(out) + "\n")
    print(f"rows={total} " + " ".join(f"{g}={grade_rows[g]}" for g in "ABCD"), file=sys.stderr)


if __name__ == "__main__":
    main()
