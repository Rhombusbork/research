"""조합을 기계적으로 생성하고 자동 1차 탈락 기준을 건다.

자동으로 걸 수 있는 것만 자동으로 건다. 나머지는 사람(또는 다음 배치)이 공격한다.

자동 탈락 규칙 (전부 이미 검증된 사실에서 나온다):
 K1 정답지 없음      : 독립 비교 기준을 가진 항목이 하나도 없다
 K2 대상 없음        : 재현·확장할 대상이 하나도 없다
 K3 순환             : 정답지와 평가대상이 같은 출처를 쓴다
 K4 접근 불가        : 통제 접근 항목이 있고 공개 대체가 없다
 K5 전공 미달        : 적합도 합이 기준 미달
 K6 n=1             : 유일한 정답지가 단일 시료다 (사례연구로만 성립)
 K7 무결과 위험      : 구성원이 '이미 일치한다고 밝혀진' 도구뿐이다
 K8 분야 불일치      : 서로 다른 도메인이 섞여 연결 논리가 없다
"""
import csv, itertools, sys

rows=list(csv.DictReader(open('inventory.tsv'),delimiter='\t'))
I={r['id']:r for r in rows}

TRUTH_ROLES={'정답지'}
TARGET_ROLES={'재현','확장'}
TOOL_ROLES={'도구'}

# 순환 쌍: (정답지, 평가대상) 이 같은 뿌리를 쓰면 ⑥ 위반
CIRCULAR={('A2','A3'),('A3','A2'),('A2','A4'),('A4','A2')}  # 전부 HPRC/GeT-RM 계열 교차
SAME_ROOT={'A2':'getrm','A3':'hprc_short','A4':'hprc','G1':'t2t','B2':'human_curation','B5':'osp','F1':'line','F2':'figure'}

# 이미 "일치한다"고 밝혀진 것 (무결과 위험)
NULL_RISK={'B4','B5'}

DOMAIN_LINK={  # 도메인이 달라도 연결 논리가 있는 쌍
 ('pkpd','method'),('method','pkpd'),('pgx','method'),('method','pgx'),
 ('chem','method'),('method','chem'),('pgx','pkpd'),('pkpd','pgx'),
 ('causal','pv'),('pv','causal'),('llm','pgx'),('pgx','llm'),('llm','chem'),('chem','llm'),
 ('causal','method'),('method','causal'),('pv','method'),('method','pv'),
 ('chem','pgx'),('pgx','chem'),('llm','pkpd'),('pkpd','llm'),('causal','pkpd'),('pkpd','causal'),
 ('llm','method'),('method','llm'),('pv','pgx'),('pgx','pv'),('pv','pkpd'),('pkpd','pv'),
}

def attack(combo):
    items=[I[c] for c in combo]
    roles={i['role'] for i in items}
    doms={i['domain'] for i in items}
    kills=[]
    if not (roles & TRUTH_ROLES) and not (roles & TOOL_ROLES):
        kills.append('K1 정답지·도구 없음')
    if not (roles & TARGET_ROLES):
        kills.append('K2 재현·확장 대상 없음')
    for a,b in itertools.permutations(combo,2):
        if (a,b) in CIRCULAR: kills.append(f'K3 순환 {a}~{b}')
    if any(i['data']=='controlled' for i in items):
        kills.append('K4 통제접근 포함')
    if sum(int(i['fit']) for i in items) < 2*len(items):
        kills.append('K5 전공 적합도 미달')
    truths=[i for i in items if i['role']=='정답지']
    if truths and all('n=1' in (t['occupied_note'] or '') for t in truths):
        kills.append('K6 정답지 n=1')
    if all(i['id'] in NULL_RISK or i['role']=='도구' for i in items):
        kills.append('K7 무결과 위험')
    if len(doms)>1:
        ok=all((a,b) in DOMAIN_LINK or a==b for a,b in itertools.permutations(doms,2))
        if not ok: kills.append('K8 분야 불일치')
    return kills

def label(combo): return '+'.join(combo)

if __name__=='__main__':
    ids=[r['id'] for r in rows]
    combos=list(itertools.combinations(ids,2))+list(itertools.combinations(ids,3))
    scored=[]
    for c in combos:
        k=attack(c)
        fit=sum(int(I[x]['fit']) for x in c)/len(c)
        scored.append((len(k),-fit,label(c),';'.join(k) or '-',len(c)))
    scored.sort()
    print('\t'.join(['rank','combo','size','n_kill','avg_fit','kills']))
    for n,(nk,nf,lb,ks,sz) in enumerate(scored[:100],1):
        print('\t'.join([str(n),lb,str(sz),str(nk),f'{-nf:.2f}',ks]))
    surv=[s for s in scored if s[0]==0]
    print(f'# 전체 조합 {len(combos)}, 자동탈락 0건 통과 {len(surv)}', file=sys.stderr)
