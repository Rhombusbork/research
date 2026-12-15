#!/usr/bin/env python3
"""예측을 오늘 날짜로 동결한다. 한 번만 돈다.

남기는 것 셋:
  genes.tsv                 CPIC 유전자 × GRCh38 좌표
  clinvar_baseline.tsv.gz   오늘 ClinVar 에 이미 있는 PGx 단일염기변이 (= 채점에서 제외할 것)
  predictions.tsv.gz        AlphaMissense 점수의 PGx 유전자 구간 부분집합 (= 동결된 예측)
  pins.json                 입력 URL·크기·동결 시각

이 뒤에 ClinVar 에 **새로** 들어오는 변이만으로 채점하면 순환성이 원리적으로 없다.
AlphaMissense 는 CC BY-NC-SA 4.0 이다(README 참조). 여기 두는 것은 PGx 유전자 구간의 부분집합이다.
"""
import gzip, json, pathlib, sys, time

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))   # python -I 는 스크립트 폴더를 넣지 않는다
import pgx_common as C  # noqa: E402


def main():
    d = C.data_dir()
    if (d / "predictions.tsv.gz").exists():
        print("already frozen — 다시 동결하지 않는다")
        return 0

    t0 = time.time()
    genes = C.cpic_genes()
    spans, miss = C.gene_spans(genes)
    print(f"genes {len(spans)} (좌표 실패 {len(miss)}: {','.join(miss[:8])})", flush=True)
    (d / "genes.tsv").write_text(
        "gene\tchrom\tstart\tend\n" + "".join(f"{g}\t{c}\t{a}\t{b}\n" for g, (c, a, b) in sorted(spans.items()))
    )

    cv = C.clinvar_snvs(set(spans))
    with gzip.open(d / "clinvar_baseline.tsv.gz", "wt") as f:
        f.write("key\tgene\tclassification\tlast_evaluated\tvariation_id\n")
        for k, v in cv.items():
            f.write(k + "\t" + "\t".join(v) + "\n")
    print(f"clinvar baseline {len(cv)} · {int(time.time()-t0)}s", flush=True)

    n = 0
    lookup = C.span_index(spans)
    with gzip.open(d / "predictions.tsv.gz", "wt") as out:
        out.write("key\tgene\tam_pathogenicity\tam_class\n")
        for line in C.stream_gz(C.ALPHAMISSENSE):
            if line.startswith("#") or line.startswith("CHROM"):
                continue
            f = line.rstrip("\n").split("\t")
            if len(f) < 10:
                continue
            chrom = f[0][3:] if f[0].startswith("chr") else f[0]
            try:
                pos = int(f[1])
            except ValueError:
                continue
            g = lookup(chrom, pos)
            if not g:
                continue
            out.write(f"{chrom}:{pos}:{f[2]}:{f[3]}\t{g}\t{f[8]}\t{f[9]}\n")
            n += 1
            if n % 50000 == 0:
                print(f"predictions {n} · {int(time.time()-t0)}s", flush=True)

    (d / "pins.json").write_text(json.dumps({
        "frozen_at": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime()),
        "clinvar": C.CLINVAR, "alphamissense": C.ALPHAMISSENSE,
        "genes": len(spans), "genes_missing": miss,
        "clinvar_baseline_rows": len(cv), "prediction_rows": n,
    }, indent=1, ensure_ascii=False) + "\n")
    print(f"frozen: predictions {n}, baseline {len(cv)} · {int(time.time()-t0)}s")
    return 0


if __name__ == "__main__":
    sys.exit(main())
