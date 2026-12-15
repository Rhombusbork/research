#!/usr/bin/env python3
"""동결 뒤 ClinVar 에 새로 들어온 변이만으로 채점한다. 월 1회.

새 변이 = 오늘 ClinVar 에는 있고 clinvar_baseline.tsv.gz 에는 없던 key.
그 중 P/LP 와 B/LB 만 써서 동결된 AlphaMissense 점수의 AUC 를 낸다.
결과는 ../log/frozen-score.tsv 에 한 줄, 새 변이 표는 new/<날짜>.tsv.gz 에 둔다.
"""
import gzip, pathlib, sys, time

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))   # python -I 는 스크립트 폴더를 넣지 않는다
import pgx_common as C  # noqa: E402


def main():
    d = C.here()
    if not (d / "predictions.tsv.gz").exists():
        print("아직 동결되지 않았다 — freeze.py 를 먼저 돌린다")
        return 1

    base = set()
    with gzip.open(d / "clinvar_baseline.tsv.gz", "rt") as f:
        next(f)
        for line in f:
            base.add(line.split("\t", 1)[0])

    genes = {l.split("\t")[0] for l in (d / "genes.tsv").read_text().splitlines()[1:] if l.strip()}
    cv = C.clinvar_snvs(genes)
    new = {k: v for k, v in cv.items() if k not in base}
    print(f"clinvar {len(cv)} · new since freeze {len(new)}", flush=True)

    pred = {}
    with gzip.open(d / "predictions.tsv.gz", "rt") as f:
        next(f)
        for line in f:
            k, g, p, c = line.rstrip("\n").split("\t")
            if k in new:
                pred[k] = (float(p), c)

    pos = [pred[k][0] for k, v in new.items() if k in pred and v[1].strip().lower() in C.PATH]
    neg = [pred[k][0] for k, v in new.items() if k in pred and v[1].strip().lower() in C.BENIGN]
    a = C.auc(pos, neg)

    run_date = time.strftime("%Y-%m-%d", time.gmtime())
    (d / "new").mkdir(exist_ok=True)
    with gzip.open(d / "new" / f"{run_date}.tsv.gz", "wt") as f:
        f.write("key\tgene\tclassification\tlast_evaluated\tvariation_id\tam_pathogenicity\tam_class\n")
        for k, v in sorted(new.items()):
            p = pred.get(k, ("", ""))
            f.write(k + "\t" + "\t".join(v) + f"\t{p[0]}\t{p[1]}\n")

    logp = d.parent / "log" / "frozen-score.tsv"
    logp.parent.mkdir(exist_ok=True)
    if not logp.exists():
        logp.write_text("run_date\tclinvar_rows\tnew_variants\tscored\tpathogenic\tbenign\tauc\n")
    with logp.open("a") as f:
        f.write(f"{run_date}\t{len(cv)}\t{len(new)}\t{len(pred)}\t{len(pos)}\t{len(neg)}\t"
                f"{'' if a is None else round(a, 4)}\n")
    print(f"done {run_date}: new {len(new)}, P/LP {len(pos)}, B/LB {len(neg)}, AUC {a}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
