import json,re,sys
d=json.load(open(sys.argv[1])); n=int(sys.argv[2])
for i,r in enumerate(d['recs'][:n],1):
    ab=r['abstract']
    s3=int(bool(re.search(r'github|open[- ]source|code (is|are) (freely |publicly )?available|available at http|zenodo',ab,re.I)))
    s4=int(bool(re.search(r'\d+(\.\d+)?\s?%|\b(AUC|R2|R\^2|accuracy|RMSE|MAE)\b[^.]{0,40}\d',ab)))
    s5=int(bool(r['pmcid']))
    s1=int(bool(re.search(r'USPTO|Open Reaction Database|\bORD\b|publicly available|public (data|database)|GEO|SRA|PRIDE|Reaxys|PubChem|Zenodo|figshare|benchmark data',ab,re.I)))
    print(i,r['pmid'],r['year'],r['pmcid'] or '-',f"S1{s1} S3{s3} S4{s4} S5{s5}",r['title'][:90])
