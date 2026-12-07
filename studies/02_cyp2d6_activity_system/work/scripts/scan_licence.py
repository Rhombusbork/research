"""803개 연구의 licence 분포를 센다. 증분 저장."""
import json,urllib.request,time,sys,os
OUT="work/data/study_licence.tsv"
def g(u):
    for i in range(3):
        try:
            r=urllib.request.Request(u,headers={"User-Agent":"research-script","Accept":"application/json"})
            return json.loads(urllib.request.urlopen(r,timeout=60).read().decode('utf-8','replace'))
        except Exception: time.sleep(1.5)
    return None
new=not os.path.exists(OUT)
f=open(OUT,"a",buffering=1)
if new: f.write("sid\tname\tlicence\taccess\toutput_count\ttimecourse_count\tgroup_count\n")
n=0
for p in range(1,30):
    d=g(f"https://pk-db.com/api/v1/studies/?format=json&page_size=100&page={p}")
    if not d: print(f"# p{p} fail",file=sys.stderr,flush=True); continue
    dat=(d.get("data") or {}).get("data") or []
    if not dat: break
    for s in dat:
        n+=1
        f.write("\t".join(str(s.get(k)) for k in ("sid","name","licence","access","output_count","timecourse_count","group_count"))+"\n")
    print(f"# p{p} n={n}",file=sys.stderr,flush=True)
    if p>=(d.get("last_page") or 0): break
    time.sleep(0.1)
f.close()
