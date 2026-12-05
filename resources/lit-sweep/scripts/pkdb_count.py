"""PK-DB 평면 그룹 행에서 유전형·표현형 행을 센다. 증분 저장.

교훈: 끝에 한 번 출력하면 시간 초과 때 전부 잃는다. 페이지마다 바로 쓴다.
사용: python3 -I pkdb_count.py <out.tsv> [시작페이지]
"""
import json,urllib.request,time,sys,os
OUT=sys.argv[1]; START=int(sys.argv[2]) if len(sys.argv)>2 else 1
PS=200
KEY=("genotype","phenotype","activity-score","variant")
def g(u,t=3):
    for i in range(t):
        try:
            r=urllib.request.Request(u,headers={"User-Agent":"lit-sweep","Accept":"application/json"})
            return json.loads(urllib.request.urlopen(r,timeout=70).read().decode('utf-8','replace'))
        except Exception: time.sleep(2.0)
    return None
new = not os.path.exists(OUT)
f=open(OUT,"a",buffering=1)          # 행 버퍼링
if new: f.write("page\tstudy_sid\tstudy_name\tgroup_pk\tgroup_count\tmeasurement_type\tchoice\tvalue\n")
tot=0
for p in range(START, 200):
    d=g(f"https://pk-db.com/api/v1/pkdata/groups/?format=json&page_size={PS}&page={p}")
    if d is None:
        print(f"# p{p} 실패, 건너뜀", file=sys.stderr, flush=True); continue
    dat=(d.get("data") or {}).get("data") or []
    if not dat: print(f"# p{p} 비어 종료", file=sys.stderr, flush=True); break
    hit=0
    for r in dat:
        m=r.get("measurement_type") or ""
        if any(k in m.lower() for k in KEY):
            hit+=1; tot+=1
            f.write("\t".join(str(x) for x in [p, r.get("study_sid"), (r.get("study_name") or "")[:40],
                r.get("group_pk"), r.get("group_count"), m, r.get("choice"), r.get("value")])+"\n")
    print(f"# p{p} rows={len(dat)} hit={hit} total={tot}", file=sys.stderr, flush=True)
    last=d.get("last_page") or 0
    if p>=last: break
    time.sleep(0.1)
f.close()
print(f"# 완료 total_hit={tot}", file=sys.stderr, flush=True)
