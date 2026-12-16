"""PubMed yearly counts: lines key<TAB>query; prints counts for years given in argv[3:]."""
import urllib.request, urllib.error, urllib.parse, json, time, sys
B="https://eutils.ncbi.nlm.nih.gov/entrez/eutils/esearch.fcgi?db=pubmed&retmode=json&rettype=count&term="
ys=sys.argv[3:]; out=open(sys.argv[2],"w"); out.write("key\t"+"\t".join(ys)+"\tquery\n")
for l in open(sys.argv[1]):
    if not l.strip() or l.startswith("#"): continue
    k,q=l.rstrip("\n").split("\t"); c=[]
    for y in ys:
        for t in range(6):
            time.sleep(0.6*(t+1))
            try: c.append(json.loads(urllib.request.urlopen(urllib.request.Request(B+urllib.parse.quote(f"({q}) AND {y}[dp]"),headers={"User-Agent":"lit-check/1.0"}),timeout=30).read())["esearchresult"]["count"]); break
            except urllib.error.HTTPError as e:
                if e.code!=429: raise
    out.write(k+"\t"+"\t".join(c)+"\t"+q+"\n")
