"""CEPAM APA 표와 CPIC 활성값 표를 대립유전자 키로 합친다.

입력: work/data/cepam_table2_raw.tsv (Europe PMC 전문에서 추출)
      work/data/cpic_cyp2d6_allele.tsv (CPIC API)
출력: work/data/activity_tables.tsv

CEPAM Table 2의 두 추정 열:
  apa_limited  = "Considering limited genotyping"      (주 추정치)
  apa_nolimit  = "Not considering limited genotyping"  (괄호 안은 RSE %)
※ 두 번째 열은 '편향보정'이 아니다. 제한적 유전형 판정을 고려하지 않은 추정이다.
"""
import csv,re,sys

def parse_est(s):
    """'64.2 [60.4–68.3]' 또는 '69.8 [65.9–74.6] (8.85)' 또는 '100' 또는 '0'"""
    s=(s or "").strip()
    if not s: return (None,None,None,None)
    m=re.match(r'^([\d.]+)\s*(?:\[([\d.]+)[–-]([\d.]+)\])?\s*(?:\(([\d.]+)\))?$',s)
    if not m: return (None,None,None,None)
    return (m.group(1),m.group(2),m.group(3),m.group(4))

rows=list(csv.reader(open('work/data/cepam_table2_raw.tsv'),delimiter='\t'))
cepam={}; av_cur=None
for r in rows[2:]:
    r=[c.strip() for c in r]
    if not r or not any(r): continue
    # 범주 활성값이 첫 칸에 오는 행과, 대립유전자가 첫 칸인 행이 섞여 있다
    if re.match(r'^(1|0\.5|0\.25|0|xN)\b', r[0]):
        av_cur=r[0]; cells=r[1:]
    else:
        cells=r
    if not cells or not cells[0].startswith(('*','CNV')): continue
    allele=re.sub(r'\s*[a-g](\s*,\s*[a-g])*$','',cells[0]).strip()   # 각주 문자 제거
    n=cells[1].replace(',','') if len(cells)>1 else ''
    freq=cells[2] if len(cells)>2 else ''
    a=parse_est(cells[3] if len(cells)>3 else '')
    b=parse_est(cells[4] if len(cells)>4 else '')
    cepam[allele]=dict(cpic_av_from_cepam=av_cur,n=n,freq_pct=freq,
        apa_limited=a[0],apa_limited_lo=a[1],apa_limited_hi=a[2],
        apa_nolimit=b[0],apa_nolimit_lo=b[1],apa_nolimit_hi=b[2],apa_nolimit_rse=b[3])

cpic={}
for r in csv.DictReader(open('work/data/cpic_cyp2d6_allele.tsv'),delimiter='\t'):
    cpic[r['name'].strip()]=r

cols=["allele","in_cepam","in_cpic","cepam_av_category","cpic_activityvalue",
      "cpic_clinicalfunctionalstatus","cepam_n","cepam_freq_pct",
      "apa_limited","apa_limited_lo","apa_limited_hi",
      "apa_nolimit","apa_nolimit_lo","apa_nolimit_hi","apa_nolimit_rse",
      "apa_minus_av_pct"]
alleles=sorted(set(cepam)|set(cpic), key=lambda a:(not a.startswith('*'), a))
with open('work/data/activity_tables.tsv','w',newline='') as f:
    w=csv.writer(f,delimiter='\t'); w.writerow(cols)
    for a in alleles:
        c=cepam.get(a,{}); p=cpic.get(a,{})
        av=p.get('activityvalue')
        diff=''
        try:
            if c.get('apa_limited') and av not in (None,'','n/a'):
                diff=f"{float(c['apa_limited'])-float(av)*100:.1f}"
        except ValueError: pass
        w.writerow([a, "Y" if a in cepam else "", "Y" if a in cpic else "",
            c.get('cpic_av_from_cepam',''), av or '', p.get('clinicalfunctionalstatus',''),
            c.get('n',''), c.get('freq_pct',''),
            c.get('apa_limited',''),c.get('apa_limited_lo',''),c.get('apa_limited_hi',''),
            c.get('apa_nolimit',''),c.get('apa_nolimit_lo',''),c.get('apa_nolimit_hi',''),
            c.get('apa_nolimit_rse',''), diff])
print(f"CEPAM {len(cepam)}개 / CPIC {len(cpic)}개 / 합집합 {len(alleles)}개")
print("둘 다 있는 것:",len(set(cepam)&set(cpic)))
print("CEPAM에만:",sorted(set(cepam)-set(cpic)))
