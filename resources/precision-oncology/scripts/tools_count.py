import urllib.request, time, re, xml.etree.ElementTree as ET, collections
B="https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&tool=litcheck&id="
ids="6066282 5982584 7933824 9363980 9310669 5688663 10029756 11962634 13447014 8514339 7423299 7610412 10397370 9007176 9147702 6365097 11655358 4852857 6487502 6026173 4856474 5592794 8460828 11110954 11525176 11310399 12816908 4739640".split()
tools={"R survival/Cox":r"\bcox\b|coxph|proportional hazards","Kaplan-Meier":r"kaplan","log-rank":r"log-?rank","logistic regression":r"logistic regression","glmnet/Lasso/Elastic net":r"glmnet|lasso|elastic.?net","random forest":r"random forest","XGBoost/boosting":r"xgboost|gradient boost","scikit-learn":r"scikit|sklearn","PyTorch/TensorFlow/Keras":r"pytorch|tensorflow|keras","GSEA/ssGSEA/GSVA":r"\bgsea\b|ssgsea|\bgsva\b","MSigDB":r"msigdb","KEGG":r"\bkegg\b","Reactome":r"reactome","Gene Ontology":r"gene ontology","CIBERSORT":r"cibersort","xCell":r"xcell","TIMER":r"\btimer\b","ESTIMATE":r"\bestimate\b score|estimate algorithm|\(estimate\)","DESeq2":r"deseq2","edgeR":r"edger","limma":r"\blimma\b","Seurat":r"seurat","Scanpy":r"scanpy","STAR aligner":r"\bstar aligner|star \(v|star v2|\bstar\b alignment","RSEM":r"\brsem\b","Salmon/kallisto":r"\bsalmon\b|kallisto","featureCounts/HTSeq":r"featurecounts|htseq","GATK/MuTect":r"\bgatk\b|mutect","VEP/ANNOVAR/snpEff":r"\bvep\b|variant effect predictor|annovar|snpeff","maftools/MAF":r"maftools|mutation annotation format","cBioPortal":r"cbioportal","TCGA/GDC":r"\btcga\b|cancer genome atlas","TCGAbiolinks":r"tcgabiolinks","DepMap/CCLE":r"depmap|\bccle\b","GDSC":r"\bgdsc\b","OncoKB":r"oncokb","Fisher exact":r"fisher'?s exact","Wilcoxon/Mann-Whitney":r"wilcoxon|mann.?whitney","Benjamini-Hochberg/FDR":r"benjamini|false discovery rate","R (language)":r"\bin r\b|r package|r software|bioconductor","Python":r"\bpython\b"}
cnt=collections.Counter(); n=0
for i in ids:
    time.sleep(0.4)
    try: x=urllib.request.urlopen(urllib.request.Request(B+i,headers={"User-Agent":"lit-check/1.0"}),timeout=40).read()
    except Exception: continue
    body=" ".join(ET.fromstring(x).itertext()).lower()
    if len(body)<5000: continue
    n+=1
    for k,p in tools.items():
        if re.search(p,body): cnt[k]+=1
print("papers with full text:",n)
for k,v in cnt.most_common(): print(f"{v:2d} {k}")
for k in tools:
    if k not in cnt: print(" 0",k)
