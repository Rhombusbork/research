"""모집단 전체(중복 제거)에서 제목·초록 신호어 비율을 연도별로 센다.

표본 200편의 손코딩을 모집단 규모로 확인하기 위한 보조 측정이다.
신호어는 상한을 준다: 단어가 있다고 그 일을 제대로 했다는 뜻은 아니다.

사용: python3 -I signals.py <corpus.tsv>
"""
import collections, csv, re, sys

csv.field_size_limit(10**8)

SIG = {
    # 연구 유형 신호
    "평가·벤치마크": r"\bbenchmark|\bwe (?:evaluat|assess|compar)|\bsystematic(?:ally)? (?:evaluat|compar|assess)|\bhead-to-head",
    "새 모델·도구 제시": r"\bwe (?:present|introduce|propose|develop|describe)\b|\bhere we (?:present|introduce)\b",
    "리뷰·전망": r"\bthis review\b|\bwe review\b|\breview(?:s)? (?:the|recent|current)\b|\bperspective\b|\bthis (?:article|chapter|opinion)\b",
    "재현·독립검증": r"\breproduc|\breplicat|\bindependent(?:ly)? (?:validat|evaluat|replicat)|\bexternal(?:ly)? validat",
    # 검증 강도 신호
    "단순 기준선 비교": r"\bsimple(?:r)? baselines?\b|\blinear baselines?\b|\bclassical (?:method|model|baseline)|\bone-hot\b|\btask-matched baseline",
    "실험 검증": r"\bexperimental(?:ly)? (?:validat|confirm|test|verif)|\bin vitro\b|\bin vivo\b|\bwet(?:-| )lab\b|\bprospective",
    "보류·외부 코호트": r"\bheld-out\b|\bhold-out\b|\bhidden (?:cohort|test)|\bexternal cohort|\bindependent cohort",
    "음성대조·순열": r"\bnegative control|\bpermutation (?:null|test)|\bdecoy|\bshuffl(?:ed|ing) (?:sequence|control)|\bsynthetic control",
    "누출 경계": r"\bdata leakage\b|\bcontamination\b|\btrain(?:ing)?[- ]test overlap|\bcircular",
    # 부정 결과 신호
    "한계·실패 보고": r"\bfail(?:s|ed|ure)\b|\bdo(?:es)? not (?:outperform|generalize|transfer|improve)|\bno (?:reliable|significant) (?:evidence|improvement)|\blimitation(?:s)? (?:of|in)|\bworse than|\bminimal\b|\bhallucinat",
    # 모델 종류 신호
    "LLM·챗봇": r"\blarge language model|\bLLMs?\b|\bGPT-|\bChatGPT\b|\bClaude\b|\bGemini\b|\bDeepSeek\b|\bLlama\b",
    "에이전트": r"\bagent(?:ic|s)?\b|\bmulti-agent\b|\bco-scientist\b|\bMCP\b|\btool(?:-| )(?:use|call)",
    "서열 기초모델": r"\bgenomic language model|\bDNA language model|\bDNABERT|\bNucleotide Transformer|\bEnformer|\bBorzoi|\bAlphaGenome|\bEvo ?2?\b|\bHyenaDNA|\bgLMs?\b",
    "단백질 LM": r"\bprotein language model|\bESM-?[12]?\b|\bAlphaMissense|\bPLMs?\b",
    "단일세포 FM": r"\bsingle-cell foundation model|\bscGPT\b|\bGeneformer\b|\bscFM|\bscFoundation|\bNicheformer",
    # 대상·주제 신호
    "변이 해석": r"\bvariant effect|\bpathogenicity\b|\bClinVar\b|\bVUS\b|\bmissense variant|\bvariant (?:interpretation|classification|prioriti)",
    "약물유전체": r"\bpharmacogenom|\bpharmacogenet|\bCPIC\b|\bstar allele|\bdiplotype\b|\bCYP2D6|\bdrug response",
    "약동학·용량": r"\bpharmacokinetic|\bdosing\b|\bdose (?:optimi|selection)|\btherapeutic drug monitoring|\bPBPK\b",
    "인과추론·MR": r"\bmendelian randomi|\bcausal (?:inference|effect|infer)|\binstrumental variable|\bcolocali",
    "설계·생성": r"\bdesign(?:ed|ing)? (?:of )?(?:novel |synthetic |new )|\bgenerative design|\bde novo design|\bsequence design|\bgenerate(?:d)? (?:sequence|protein|enhancer)",
    "큐레이션·추출": r"\bcuration\b|\bcurator|\bextract(?:ion|ing)? (?:of )?(?:data|information|facts|entities)|\bknowledgebase\b|\bannotat(?:e|ing|ion) (?:of )?(?:literature|reports|notes)",
    "해석가능성": r"\binterpretab|\bexplainab|\battention (?:head|map)|\bsparse autoencoder|\bSAEs?\b|\bmechanistic interpret|\bprobing\b",
    "안전·오남용": r"\bbiosecurity\b|\bdual-use\b|\bmisuse\b|\bsafety(?:-centric)?\b|\bguardrail|\bprompt injection",
    "임상 적용": r"\bclinical (?:implementation|deployment|workflow|decision|utility)|\bEHR\b|\belectronic health record|\breal-world (?:evidence|data)",
}


def norm(t):
    return re.sub(r"[^a-z0-9]", "", t.lower())


def main(p):
    rows = list(csv.DictReader(open(p), delimiter="\t"))
    best = {}
    for r in rows:
        k = norm(r["title"])
        if k and (k not in best or (best[k]["source"] == "PPR" and r["source"] != "PPR")):
            best[k] = r
    uniq = [r for r in best.values() if r["year"] in ("2023", "2024", "2025", "2026")]
    years = ["2023", "2024", "2025", "2026"]
    byy = {y: [r for r in uniq if r["year"] == y] for y in years}
    print(f"중복 제거 후 {len(uniq)}편 (2023~2026)")
    print("연도별 편수: " + ", ".join(f"{y} {len(byy[y])}" for y in years))
    ppr = sum(r["source"] == "PPR" for r in uniq)
    print(f"프리프린트 {ppr} ({100*ppr/len(uniq):.0f}%)\n")
    hdr = f"{'신호':16s}" + "".join(f"{y:>9s}" for y in years) + f"{'전체':>11s}"
    print(hdr)
    print("-" * len(hdr))
    for name, pat in SIG.items():
        rx = re.compile(pat, re.I)
        cells = []
        for y in years:
            s = byy[y]
            k = sum(bool(rx.search(r["title"] + " " + r["abstract"])) for r in s)
            cells.append(f"{100*k/len(s):8.1f}%" if s else "       -")
        k = sum(bool(rx.search(r["title"] + " " + r["abstract"])) for r in uniq)
        print(f"{name:16s}" + "".join(cells) + f"{k:6d} {100*k/len(uniq):4.1f}%")
    # 학술지 집중도
    print("\n게재 논문이 많은 학술지 상위 15곳")
    med = [r for r in uniq if r["source"] != "PPR"]
    for j, c in collections.Counter(r["journal"] for r in med).most_common(15):
        print(f"{c:5d}  {j[:70]}")
    print("\n프리프린트 서버")
    for j, c in collections.Counter(r["journal"] for r in uniq if r["source"] == "PPR").most_common(8):
        print(f"{c:5d}  {j[:70]}")


if __name__ == "__main__":
    main(sys.argv[1])
