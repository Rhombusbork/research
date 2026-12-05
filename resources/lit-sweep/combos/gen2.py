"""2차: 데이터 흐름이 이어지는 조합만 만든다.

핵심 추가 기준 K9: 조합은 'A의 출력이 B의 입력'인 사슬로 연결돼야 한다.
연결되지 않으면 조합이 아니라 나열이다.
"""
import csv, itertools, sys

rows=list(csv.DictReader(open('inventory.tsv'),delimiter='\t'))
I={r['id']:r for r in rows}

# 호환 간선: (출처, 수신) = 출처의 산출물을 수신이 입력으로 받는다. 방향 무관하게 '비교'도 포함.
EDGES = {
 # 약동학 파이프라인
 ('B1','B2'):'같은 논문 곡선을 LLM추출 대 사람큐레이션으로 대조',
 ('B1','B3'):'추출한 곡선점을 PDE 모델에 적합',
 ('B1','B4'):'추출한 농도를 베이지안 추정에 투입',
 ('B2','B3'):'큐레이션 곡선을 PDE 모델에 적합',
 ('B2','B4'):'큐레이션 농도를 베이지안 추정에 투입',
 ('B2','B5'):'큐레이션 관찰값으로 PBPK 모델 외부검증',
 ('B3','B5'):'PDE 재구현과 OSP 모델 대조',
 ('B4','B5'):'베이지안 추정과 OSP 모델 대조',
 ('B1','F1'):'약동학 곡선에서 디지타이저 벤치마크 비교',
 ('B1','F2'):'그림-원자료 연결 벤치마크를 약동학으로 전이',
 ('B2','F2'):'큐레이션 데이터를 그림-원자료 정답지로 사용',
 # PGx 해석 레이어
 ('G2','A1'):'새 활성체계를 스킬 번역 레이어로 교체',
 ('G3','A1'):'맥락 다층틀을 스킬에 반영',
 ('G4','A1'):'표현형전환을 스킬 입력에 반영',
 ('G2','A2'):'활성체계 교체가 표현형 일치율을 바꾸는지',
 ('G4','A2'):'표현형전환이 표현형 일치율을 바꾸는지',
 ('G3','G2'):'맥락틀과 활성체계의 권고 차이',
 # PGx 정답지
 ('G1','A2'):'이배체 벤치마크를 정답지로 호출기 재평가',
 ('G1','A4'):'이배체 벤치마크로 어셈블리 호출기 검증',
 ('A4','A2'):'어셈블리 호출을 숏리드 호출기 정답지로',
 ('G1','G2'):'이배체 참조에서 활성 추정의 입력 완전성',
 # PGx x 약동학
 ('A2','B2'):'유전형별 PK 연구에서 호출기 불일치가 PK 결론을 바꾸는지',
 ('G2','B2'):'활성 백분율이 실측 PK 노출과 맞는지',
 ('G4','B2'):'표현형전환이 실측 PK 노출로 보이는지',
 ('A1','B2'):'스킬 권고와 실측 PK 노출의 일치',
 # 화학
 ('G5','E2'):'데이터출처 이질성 분석을 니트로사민 역가로 전이',
 ('G5','G6'):'출처 이질성 대 프롬프트 최적화의 기여 비교',
 ('G5','G10'):'출처 이질성 분석을 GHS 라벨 예측으로 전이',
 ('G6','E2'):'LLM 프롬프트 최적화를 니트로사민 분류에 적용',
 ('E1','B3'):'IVIVC 데이터셋을 PDE 모델로 재적합',
 ('E1','B2'):'IVIVC 체내 데이터를 큐레이션 PK와 대조',
 # 약물감시·인과
 ('D2','D1'):'openFDA 원자료로 교차DB 재현 재계산',
 ('D1','G8'):'비재현 신호에 E-value 강건성 적용',
 ('C1','G7'):'노출정의 민감도를 다중DB 목표시험에 적용',
 ('C1','G8'):'노출정의 변형별 E-value 변화',
 ('G7','G8'):'다중DB 일치와 E-value의 관계',
 ('D1','C1'):'약물감시 신호를 목표시험으로 재검',
 ('G8','F3'):'E-value 메타회귀를 사전등록 장르로',
 # 방법론 전이
 ('F3','A2'):'사전등록 강건성 검증을 호출기 벤치마크에 적용',
 ('F3','B1'):'사전등록 강건성 검증을 PK 추출에 적용',
 ('F3','G5'):'사전등록으로 출처 이질성 재검',
 ('F1','F2'):'디지타이저 벤치마크 두 틀의 일치',
 # LLM
 ('G9','A1'):'LLM 약물과제 벤치마크와 스킬 실행 아키텍처 대조',
 ('G9','G6'):'LLM 신약과제와 QSAR 프롬프트 최적화',
 ('G9','B1'):'LLM 벤치마크를 PK 추출 과제로 확장',
 ('A1','G5'):'스킬 실행 아키텍처를 화학 예측으로 전이',
 ('A1','G6'):'스킬 실행 대 프롬프트 최적화',
 ('A1','E2'):'스킬 실행을 니트로사민 분류 규칙으로',
}
UND={}
for (a,b),v in EDGES.items():
    UND[(a,b)]=v; UND.setdefault((b,a),v)

TRUTH={'정답지'}; TARGET={'재현','확장'}; TOOLR={'도구'}
NULL_RISK={'B4','B5'}

def connected(c):
    """조합이 호환 간선으로 연결된 하나의 사슬인가"""
    if len(c)==1: return True
    seen={c[0]}; frontier=[c[0]]
    while frontier:
        x=frontier.pop()
        for y in c:
            if y not in seen and (x,y) in UND:
                seen.add(y); frontier.append(y)
    return len(seen)==len(c)

def attack(c):
    items=[I[x] for x in c]; roles={i['role'] for i in items}; k=[]
    if not connected(c): k.append('K9 연결 끊김')
    if not (roles & TRUTH) and not (roles & TOOLR): k.append('K1 정답지·도구 없음')
    if not (roles & TARGET) and not (roles & TRUTH): k.append('K2 대상 없음')
    if any(i['data']=='controlled' for i in items): k.append('K4 통제접근')
    if sum(int(i['fit']) for i in items) < 2*len(items): k.append('K5 적합도 미달')
    tr=[i for i in items if i['role']=='정답지']
    if tr and all('n=1' in (i['occupied_note'] or '') for i in tr): k.append('K6 정답지 n=1')
    if all(x in NULL_RISK or I[x]['role']=='도구' for x in c): k.append('K7 무결과 위험')
    return k

if __name__=='__main__':
    ids=[r['id'] for r in rows]
    combos=list(itertools.combinations(ids,2))+list(itertools.combinations(ids,3))
    out=[]
    for c in combos:
        k=attack(c)
        fit=sum(int(I[x]['fit']) for x in c)/len(c)
        cost=sum(float(I[x]['cost']) for x in c)
        why=' / '.join(sorted({UND[(a,b)] for a,b in itertools.combinations(c,2) if (a,b) in UND}))
        out.append((len(k), -fit, cost, '+'.join(c), len(c), ';'.join(k) or '-', why))
    out.sort()
    print('\t'.join(['rank','combo','size','n_kill','avg_fit','cost_usd','kills','logic']))
    for n,(nk,nf,co,lb,sz,ks,why) in enumerate(out[:100],1):
        print('\t'.join([str(n),lb,str(sz),str(nk),f'{-nf:.2f}',f'{co:.2f}',ks,why]))
    print(f'# 전체 {len(combos)} / 연결+무탈락 {sum(1 for o in out if o[0]==0)}', file=sys.stderr)
