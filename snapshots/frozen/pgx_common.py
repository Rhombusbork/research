"""동결·채점이 함께 쓰는 조각. 판단은 하지 않는다."""
import gzip, io, json, pathlib, urllib.request

UA = "research-snapshot/1.0"
CLINVAR = "https://ftp.ncbi.nlm.nih.gov/pub/clinvar/tab_delimited/variant_summary.txt.gz"
ALPHAMISSENSE = "https://zenodo.org/records/8208688/files/AlphaMissense_hg38.tsv.gz"
CPIC_GENES = "https://api.cpicpgx.org/v1/gene?select=symbol"
ENSEMBL = "https://rest.ensembl.org/lookup/symbol/homo_sapiens/{}?content-type=application/json"

PATH = {"pathogenic", "likely pathogenic", "pathogenic/likely pathogenic"}
BENIGN = {"benign", "likely benign", "benign/likely benign"}


def here():
    """코드가 있는 곳."""
    return pathlib.Path(__file__).parent


def data_dir():
    """동결 자료가 쌓이는 곳. log/ 아래에 두는 이유는 main 의 워크플로가 `git add snapshots/log` 만 하기 때문이다
    (main 은 워크플로 파일 하나만 들고 고치지 않는다 — docs/commits.md 6번 예외)."""
    d = here().parent / "log" / "frozen"
    d.mkdir(parents=True, exist_ok=True)
    return d


def get(url, timeout=120):
    req = urllib.request.Request(url, headers={"User-Agent": UA, "Accept": "*/*"})
    with urllib.request.urlopen(req, timeout=timeout) as r:
        return r.read()


def stream_gz(url, timeout=300):
    """gz 를 통째로 받지 않고 줄 단위로 흘린다."""
    req = urllib.request.Request(url, headers={"User-Agent": UA, "Accept": "*/*"})
    with urllib.request.urlopen(req, timeout=timeout) as r:
        with gzip.open(io.BufferedReader(r, 1 << 20), "rt", errors="replace") as f:
            for line in f:
                yield line


def cpic_genes():
    rows = json.loads(get(CPIC_GENES, 60))
    return sorted({r["symbol"] for r in rows if r.get("symbol")})


def gene_spans(symbols):
    """GRCh38 좌표. 실패한 유전자는 빼고 돌려준다."""
    out, miss = {}, []
    for s in symbols:
        try:
            j = json.loads(get(ENSEMBL.format(s), 30))
            out[s] = (str(j["seq_region_name"]), int(j["start"]), int(j["end"]))
        except Exception:
            miss.append(s)
    return out, miss


def span_index(spans):
    """염색체별로 정렬해 두고 이분탐색으로 찾는 함수를 돌려준다.
    선형 탐색이면 AlphaMissense 7천만 행 × 유전자 132개라 끝나지 않는다."""
    import bisect
    by_chrom = {}
    for sym, (c, a, b) in spans.items():
        by_chrom.setdefault(c, []).append((a, b, sym))
    for c in by_chrom:
        by_chrom[c].sort()
    starts = {c: [x[0] for x in v] for c, v in by_chrom.items()}

    def lookup(chrom, pos):
        v = by_chrom.get(chrom)
        if not v:
            return None
        i = bisect.bisect_right(starts[chrom], pos) - 1
        while i >= 0 and pos - v[i][0] < 3_000_000:     # 겹치는 구간 대비, 유전자 길이 상한
            if v[i][0] <= pos <= v[i][1]:
                return v[i][2]
            i -= 1
        return None

    return lookup


def clinvar_snvs(genes):
    """GRCh38 단일염기변이만. key -> (유전자, 분류, 최종평가일, VariationID)"""
    out, head = {}, None
    for line in stream_gz(CLINVAR):
        if head is None:
            head = line.lstrip("#").rstrip("\n").split("\t")
            i = {c: n for n, c in enumerate(head)}
            continue
        f = line.rstrip("\n").split("\t")
        if len(f) < len(head):
            continue
        if f[i["Assembly"]] != "GRCh38" or f[i["Type"]] != "single nucleotide variant":
            continue
        g = f[i["GeneSymbol"]]
        if not any(x in genes for x in g.split(";")):
            continue
        ref, alt = f[i["ReferenceAlleleVCF"]], f[i["AlternateAlleleVCF"]]
        if ref in ("na", "", "-") or alt in ("na", "", "-"):
            continue
        key = f"{f[i['Chromosome']]}:{f[i['PositionVCF']]}:{ref}:{alt}"
        out[key] = (g, f[i["ClinicalSignificance"]], f[i["LastEvaluated"]], f[i["VariationID"]])
    return out


def auc(pos, neg):
    """Mann-Whitney 로 구한 AUC. 표본이 없으면 None."""
    if not pos or not neg:
        return None
    xs = sorted([(v, 1) for v in pos] + [(v, 0) for v in neg])
    ranks, i = {}, 0
    while i < len(xs):
        j = i
        while j + 1 < len(xs) and xs[j + 1][0] == xs[i][0]:
            j += 1
        r = (i + j) / 2 + 1
        for k in range(i, j + 1):
            ranks[k] = r
        i = j + 1
    s = sum(ranks[k] for k, (_, y) in enumerate(xs) if y == 1)
    n1, n0 = len(pos), len(neg)
    return (s - n1 * (n1 + 1) / 2) / (n1 * n0)
