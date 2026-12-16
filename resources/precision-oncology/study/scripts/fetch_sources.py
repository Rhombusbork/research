"""개념별 원문 발췌: PMC 전문에서 개념 키워드가 많이 걸린 문단을 뽑아 sources/<개념>.md 로 저장한다.
원문은 저작권 때문에 커밋하지 않는다(.gitignore). 실행: python3 -I fetch_sources.py [개념번호...]"""
import urllib.request, time, re, sys, pathlib, xml.etree.ElementTree as ET
HERE=pathlib.Path(__file__).resolve().parent; OUT=HERE.parent/"sources"; OUT.mkdir(exist_ok=True)
B="https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&tool=studyprep&id="
C={
 "00_stats-basics":[("4877414",r"p value|confidence interval|null hypothesis|effect size|misinterpret|power")],
 "01_public-data":[("6066282",r"overall survival|progression-free interval|disease-specific|disease-free|follow-up|clinical data|recommend|endpoint")],
 "02_survival":[("6066282",r"kaplan|log-?rank|\bcox\b|hazard|censor"),("6365097",r"kaplan|log-?rank|\bcox\b|hazard ratio|overall survival|tmb|percentile")],
 "03_tests-fdr":[("5982584",r"wilcoxon|mann|kruskal|benjamini|false discovery|fdr|adjusted p")],
 "04_logistic-penalized":[("11962634",r"logistic regression|regulariz|l1|lasso|cross-?validation|\bauc\b|feature|calibrat")],
 "06_deconvolution":[("5688663",r"deconvolution|enrichment score|spillover|cell types|ssgsea|signature"),("4739640",r"deconvolution|support vector|signature matrix|mixture")],
 "05_gene-sets":[("6487502",r"gene set|gsea|ssgsea|enrichment|signature"),("5982584",r"gene set|ssgsea|signature|module")],
 "07_cell-lines":[("13447014",r"depmap|gdsc|prism|ic50|\bauc\b|cell lines?|drug response|viability"),("6026173",r"crispr|shrna|cell lines?|depmap|synthetic lethal|screen")],
 "08_tree-ml":[("9363980",r"random forest|decision tree|feature importance|training|test set|cross-?validation|\bauc\b")],
}
cache={}
def fetch(i):
    f=OUT/f"PMC{i}.xml"
    if not f.exists():
        for k in range(3):
            try:
                time.sleep(0.4+k); f.write_bytes(urllib.request.urlopen(urllib.request.Request(B+i,headers={"User-Agent":"studyprep/1.0"}),timeout=60).read()); break
            except Exception:
                if k==2: raise
    return ET.parse(f).getroot()
def paras(root):
    title=(root.findtext(".//article-title") or "").strip()
    out=[]
    def walk(n,path):
        for ch in n:
            if ch.tag=="sec":
                walk(ch,path+[(ch.findtext("title") or "").strip()])
            elif ch.tag=="p":
                t=" ".join("".join(ch.itertext()).split())
                if len(t)>120: out.append((" > ".join(p for p in path if p),t))
    for part in root.iter("body"): walk(part,[])
    return title,out
want=sys.argv[1:] or list(C)
for key in C:
    if not any(key.startswith(w) for w in want): continue
    lines=[f"# 원문 발췌 — {key}\n\n자동 발췌(키워드 적중 순). 정련 때 이 문단을 그대로 보여 준다. 커밋 금지.\n"]
    print(f"\n######## {key}")
    for pmc,rx in C[key]:
        title,ps=paras(fetch(pmc))
        scored=sorted(((len(re.findall(rx,t,re.I)),k,s,t) for k,(s,t) in enumerate(ps)),reverse=True)[:4]
        lines.append(f"\n## PMC{pmc} — {title}\n")
        print(f"== PMC{pmc} | {title[:90]}")
        for hits,k,s,t in scored:
            if hits==0: continue
            lines.append(f"\n### [{s or '본문'}] 문단 {k}  (적중 {hits})\n\n> {t}\n")
            print(f"-- [{s[:60]}] p{k} hits={hits}: {t[:520]}")
    (OUT/f"{key}.md").write_text("".join(lines),encoding="utf-8")
