"""자료목록.tsv를 만들고, 각 줄의 핵심 값이 내려받은 원문(data/)에 실제로 있는지 대조한다. 사용: python3 자료목록만들기.py
근거 = [(원문 파일, 그 안에 있어야 할 글자열)]. 하나라도 없으면 저장하지 않고 멈춘다. 모르는 칸은 (모름)."""
import re, html, pathlib, sys, gzip, json, sqlite3, collections
H = pathlib.Path(__file__).resolve().parent
K = '이름 묶음 만든곳 연도 원문 언어 규모 한줄의단위 열 빈도 근거문장 용어체계 만든방식 정확도 이용허락 얻는법 마지막갱신 링크 연날 확인수준'.split()
A, G, S = '초록.txt', 'pmc.xml', 'kaers_signal.txt'
ON = '../../../data/onsides/'
ONC = ON + 'onsides-086f75ff1a014c4b3d13cfbe34d7e7cf0b191cd4/'
R = []
def r(이름, 묶음, 근거, **k): R.append((dict(이름=이름, 묶음=묶음, 연날='2027-01-02', **k), 근거))

# ---- a. 국내 허가사항
r('의약품 제품 허가정보 API', 'a', [('../../../api_samples/mfds-api-samples.md', '이상반응')],
  만든곳='식품의약품안전처', 원문='국내 허가사항', 언어='한국어', 한줄의단위='제품', 열='제품명, 주의사항 문서(NB_DOC_DATA) 등',
  빈도='따로 정리 안 됨(글 속에만)', 근거문장='y(원문 전체)', 용어체계='없음', 만든방식='허가 문서를 문단 단위 XML로 제공',
  얻는법='공공데이터포털 API', 링크='https://www.data.go.kr/data/15095677/openapi.do', 확인수준='실제 데이터')
r('의약품개요정보(e약은요) API', 'a', [('eyak.txt', '일반의약품 중 공급실적이 있는'), ('eyak.txt', 'seQesitm'), ('eyak.txt', '이용허락범위 제한 없음'), ('eyak.txt', '2025-09-19')],
  만든곳='식품의약품안전처', 원문='일반의약품 중 공급실적이 있는 제품의 개요', 언어='한국어', 한줄의단위='제품',
  열='업체명, 제품명, 품목기준코드, 효능, 사용법, 주의사항, 상호작용, 부작용(seQesitm), 보관법', 이용허락='이용허락범위 제한 없음',
  얻는법='공공데이터포털 API', 마지막갱신='실시간(설명 쪽 수정 2025-09-19)', 링크='https://www.data.go.kr/data/15075057/openapi.do', 확인수준='소개 쪽')
r('의약품안전사용서비스(DUR) 품목정보 API', 'a', [('dur.txt', '병용금기, 특정연령대 금기, 임부 금기'), ('dur.txt', '이용허락범위 제한 없음'), ('dur.txt', '2025-09-16')],
  만든곳='식품의약품안전처', 언어='한국어', 열='병용금기·연령 금기·임부 금기·용량주의 등. 이상반응 목록은 설명에 없음', 빈도='해당 없음',
  이용허락='이용허락범위 제한 없음', 얻는법='공공데이터포털 API', 마지막갱신='실시간(설명 쪽 수정 2025-09-16)',
  링크='https://www.data.go.kr/data/15059486/openapi.do', 확인수준='소개 쪽')
r('병용금기약물 AI 학습용 자료', 'a', [('ddi.txt', '병용금기 정보를 생성형 AI'), ('ddi.txt', '2026-12-10'), ('ddi.txt', '제 1유형')],
  만든곳='한국의약품안전관리원', 원문='DUR 병용금기 정보', 언어='한국어', 열='병용금기 설명 글과 부가 정보(JSON). 이상반응 목록 아님', 빈도='해당 없음', 이용허락='공공누리 1유형',
  얻는법='공공데이터포털 파일', 마지막갱신='2026-12-10', 링크='https://www.data.go.kr/data/15161282/fileData.do', 확인수준='소개 쪽')
r('LLM 허가사항 자동 대조 사업', 'a', [('../검색/dp4000.html', 'LLM')],
  만든곳='한국의약품안전관리원', 연도='2025년부터 3개년 계획', 원문='국내·외 허가사항과 부작용 보고', 만든방식='LLM(계획)', 얻는법='공개된 자료를 찾지 못함',
  링크='https://m.dailypharm.com/user/news/4000', 확인수준='기사')
r('국내·미국 소아 허가사항 비교(Song)', 'a', [(A, 'top 50 commonly prescribed drugs')],
  만든곳='Song 등', 연도='2020', 원문='국내 허가사항과 FDA 라벨', 언어='한국어·영어', 규모='자주 처방하는 약 50개',
  열='적응증, 허가 연령, 제형, 안전성', 얻는법='논문', 링크='https://pubmed.ncbi.nlm.nih.gov/31544241', 확인수준='초록')
r('종합 의약품정보집 개발 보고서', 'a', [], 연도='2013', 언어='한국어', 얻는법='원문을 못 엶(robots.txt가 막음)',
  링크='https://scienceon.kisti.re.kr/srch/selectPORSrchReport.do?cn=TRKO201300028824', 확인수준='검색 요약만')
# ---- b. 국내 부작용 보고
r('KAERS-BERT 말뭉치', 'b', [(A, 'manually annotated 3723 ADE narratives'), (A, 'total of 86,750 entities'), (A, '83.81'), (G, 'strictly prohibits any public sharing')],
  만든곳='Kim 등', 연도='2023', 원문='부작용 보고 서술문(허가사항 아님)', 언어='한국어(영어 섞임)', 규모='서술문 3,723건, 표시 86,750개',
  한줄의단위='서술문 속 단어 표시', 열='단어 21종, 표지 6종, 관계 49종', 빈도='해당 없음', 근거문장='y', 만든방식='사람',
  정확도='단어 찾기 F1 83.81%', 이용허락='공개 금지(안전관리원 규정)', 얻는법='받을 수 없음', 링크='https://pubmed.ncbi.nlm.nih.gov/37330415', 확인수준='논문 본문')
r('의약품부작용보고원시자료(KAERS DB) 이용지침서', 'b', [('kids_raw.txt', '20260529'), ('kids_raw.txt', '제 4유형'), ('kids_raw.txt', '2026-09-28'), ('kids_raw.txt', '신청·제공 절차')],
  만든곳='한국의약품안전관리원', 연도='2026', 원문='부작용 보고(허가사항 아님)', 언어='한국어', 열='(모름) 지침서 PDF를 열지 않음', 빈도='해당 없음',
  이용허락='지침서는 공공누리 4유형', 얻는법='원시자료는 신청해야 함', 마지막갱신='2026-09-28', 링크='https://www.data.go.kr/data/15167358/fileData.do', 확인수준='소개 쪽')
r('연도별 증상별 이상사례 보고현황', 'b', [('kids_year.txt', '20251231'), ('kids_year.txt', 'WHO-ART 우선순위용어'), ('kids_year.txt', '2026-08-28'), ('kids_year.txt', '제 2유형')],
  만든곳='한국의약품안전관리원', 연도='2019~2025', 원문='부작용 보고 집계', 언어='한국어', 규모='10줄', 한줄의단위='한 줄에 연도마다 증상 하나와 건수',
  열='연도별증상, 연도별보고건수. 약 이름 없음', 빈도='보고 건수', 근거문장='n', 용어체계='WHO-ART', 만든방식='집계', 이용허락='공공누리 2유형',
  얻는법='로그인 없이 CSV', 마지막갱신='2026-08-28', 링크='https://www.data.go.kr/data/15089543/fileData.do', 확인수준='소개 쪽')
r('플루오로퀴놀론 KAERS 신호 연구', 'b', [(S, 'label-positive and -negative AEs')],
  연도='2023', 원문='부작용 보고(2013~2017)와 허가사항 대조', 규모='성분 5개', 한줄의단위='약-이상사례 쌍', 열='허가사항에 있음/없음 표시',
  얻는법='공개 여부 (모름)', 링크='https://pubmed.ncbi.nlm.nih.gov/36794497', 확인수준='초록')
r('세팔로스포린 KAERS 신호 연구', 'b', [(S, '163,800 cephalosporin-AE'), (S, 'United States, United Kingdom, Japan, and South Korea')],
  연도='2021', 원문='부작용 보고(2009~2018)와 4개국 허가사항 대조', 규모='약-이상사례 163,800건 분석', 한줄의단위='신호',
  열='신호 지표, 미국·영국·일본·한국 허가사항과 대조한 결과', 얻는법='논문(표 형태는 (모름))', 링크='https://pubmed.ncbi.nlm.nih.gov/34063258', 확인수준='초록')
# ---- c. 외국 라벨
r('SIDER 4', 'c', [('onsides_abs.txt', '1430 drugs, 5880 ADRs'), (G, '39% of drug–ADR pairs'), (G, '(version 16.1)'), ('amia_up.txt', 'not been updated since 2015')],
  만든곳='Kuhn 등(EMBL)', 연도='2016', 원문='첨부문서', 언어='영어', 규모='약 1,430개, 이상반응 5,880개, 쌍 140,064개', 한줄의단위='약-이상반응 쌍',
  열='약 번호(CID), UMLS 번호, 용어 단계(LLT/PT), 이상반응 이름. 빈도는 따로 둔 표', 빈도='쌍의 39%에 있음. 그중 19%는 위약 빈도와 비교 가능',
  근거문장='n(출처 문서 이름만)', 용어체계='MedDRA 16.1', 만든방식='컴퓨터(사전 대조)', 이용허락='(모름) 사이트를 robots.txt가 막음', 얻는법='사이트에서 내려받기',
  마지막갱신='2015', 링크='https://pubmed.ncbi.nlm.nih.gov/26481350', 확인수준='논문 본문')
r('OnSIDES v3.1.1', 'c·d', [(ONC+'README.md', '| Adverse Reactions | 0.942 |'), (ONC+'LICENSE-DATA', 'CC BY 4.0'), ('pmc_onsides.xml', 'machine translated using GPT-4')],
  만든곳='Tatonetti Lab', 연도='2025', 원문='미국·영국·유럽·일본 라벨', 언어='영어·일본어', 규모='ON_N', 한줄의단위='라벨 한 항목 속 이상반응 하나',
  열='라벨 번호, 항목(이상반응·박스경고·경고), MedDRA 번호, 찾은 방법, 모형 점수. 약 이름은 RxNorm 표로 연결', 빈도='n', 근거문장='n', 용어체계='MedDRA',
  만든방식='컴퓨터(용어 대조 뒤 PubMedBERT). 일본은 표를 일본어 MedDRA로 대조하고, 글은 GPT-4로 영역한 뒤 같은 모형',
  정확도='이상반응 항목 F1 0.942(사람이 표시한 FDA 라벨 200개 중 시험 몫, v3.2.1 README), 논문은 0.90. 일본어 정확도는 (모름)', 이용허락='CC BY 4.0', 얻는법='GitHub 내려받기(로컬에 있음)',
  마지막갱신='2026-04-22', 링크='https://github.com/tatonetti-lab/onsides', 확인수준='실제 데이터')
r('OnSIDES 일본 라벨 정답', 'd', [(ON+'release/annotations/README.md', '200 randomly sampled labels for each of the UK, EU, Japan'), (ON+'release/annotations/README.md', 'not been validated by a medical professional')],
  만든곳='Tatonetti Lab', 연도='2025', 원문='일본 첨부문서', 언어='일본어', 규모='JP_N', 한줄의단위='항목 글 하나와 그 안의 이상반응 목록',
  열='label_id, section_name, section_text, adverse_events(일본어 용어, MedDRA 번호)', 빈도='n(원문 표 속에는 있음)', 근거문장='y(항목 원문 전체)', 용어체계='MedDRA',
  만든방식='사람이 검토(의료인 검증은 안 받았다고 밝힘)', 이용허락='CC BY 4.0', 얻는법='로컬에 있음', 마지막갱신='2026-04-22',
  링크='https://github.com/tatonetti-lab/onsides', 확인수준='실제 데이터')
r('TAC 2017 ADR / SPL-ADR-200db', 'c', [(A, '5,098 distinct ADRs'), (G, 'doubly annotated')],
  만든곳='미국 국립의학도서관·FDA', 연도='2018', 원문='미국 라벨', 언어='영어', 규모='라벨 200개, 이상반응 5,098개', 한줄의단위='글 속에서 표시한 말 하나',
  열='글 위치, 종류(이상반응·중증도·약 계열·부정·동물·요인), 관계, MedDRA 번호', 빈도='n', 근거문장='y(원문과 글자 위치)', 용어체계='MedDRA·UMLS',
  만든방식='사람(항목마다 두 명)', 정확도='사람이 만든 정답 자료', 이용허락='(모름) 논문은 CC BY 4.0', 얻는법='로컬에 있음',
  링크='https://pubmed.ncbi.nlm.nih.gov/29381145', 확인수준='실제 데이터')
r('PVLens', 'c', [('pvlens.txt', 'distributes *only source code'), ('pvlens.pdf.txt', '97 drug labels'), ('pvlens.pdf.txt', '89.9%')],
  만든곳='GSK(Painter 등)', 연도='2025', 원문='미국 라벨', 언어='영어', 열='적응증·이상반응·박스경고, MedDRA·SNOMED CT·RxNorm·ATC', 용어체계='MedDRA 등',
  만든방식='컴퓨터, 사람이 웹 화면에서 검토', 정확도='이상반응 F1 89.9%(라벨 97개)', 이용허락='코드 GPL-3.0', 얻는법='GitHub. 코드만 있고 데이터는 없음',
  마지막갱신='2026-03-12', 링크='https://github.com/GSK-Global-Safety/pvlens', 확인수준='소개 쪽·논문')
r('PVLens→SIDER 형식 표', 'c', [('amia2026.txt', 'meddra_all_se.tsv.gz'), ('amia_up.txt', 'meddra_freq.tsv')],
  만든곳='McDonald·Painter', 연도='2026', 원문='미국 라벨(출처 칸에 EMA 문서 이름도 있음)', 언어='영어', 규모='SE_N', 한줄의단위='약-이상반응 쌍',
  열='약 번호 둘, UMLS 번호 둘, 용어 단계, 이상반응 이름', 빈도='n(SIDER 빈도 표는 갱신 안 함)', 근거문장='n(출처 문서 이름만)', 용어체계='MedDRA', 만든방식='컴퓨터',
  이용허락='GPL-3.0(저장소 표시)', 얻는법='GitHub 내려받기', 마지막갱신='2026-03-12', 링크='https://github.com/jlpainter/AMIA2026', 확인수준='실제 데이터')
r('ADE Eval', 'c', [(A, '13 teams submitted 23 runs'), (A, 'coding F1-measure was 0.79'), (G, 'more than 60,000 mention annotations'), (G, 'techtransfer@fda.hhs.gov')],
  만든곳='MITRE·FDA', 연도='2021', 원문='미국 라벨', 언어='영어', 규모='표시 60,000개 넘음', 한줄의단위='글 속에서 표시한 말 하나', 열='표시한 말, MedDRA 번호',
  근거문장='y', 용어체계='MedDRA', 만든방식='사람', 정확도='참가팀 최고 F1: 용어 번호 0.79, 말 찾기 0.89', 얻는법='FDA에 요청해야 함',
  링크='https://pubmed.ncbi.nlm.nih.gov/33006728', 확인수준='논문 본문')
r('ADReCS', 'c', [(A, '134,022 drug-ADR pairs'), (G, '50 490 (or 38%)'), (G, '80% were derived from DailyMed'), (G, 'Login is required')],
  만든곳='샤먼대', 연도='2015', 원문='미국 라벨 약 80%, SIDER2 16%, 기타', 언어='영어', 규모='약 1,355개, 쌍 134,022개, 용어 6,544개', 한줄의단위='약-이상반응 쌍',
  열='약, 이상반응 번호(네 단계 분류), 빈도', 빈도='쌍의 38%에 있음(정확한 값 또는 범위)', 용어체계='자체 네 단계 분류', 이용허락='(모름) 논문은 CC BY-NC',
  얻는법='로그인 필요. 이번에는 사이트가 응답하지 않음', 링크='https://pubmed.ncbi.nlm.nih.gov/25361966', 확인수준='논문 본문')
r('CT-ADE-PT', 'c', [('ctade_hf.txt', "15'640"), ('ctade_hf.txt', "2'497"), ('ctade_hf.txt', 'license: mit'), ('ctade.txt', 'MedDRA_25_0_English')],
  만든곳='Yazdani 등', 연도='2025', 원문='임상시험 결과(라벨 아님)', 언어='영어', 규모='15,640건, 약 2,497개', 열='MedDRA PT 단계의 이상사례', 빈도='빈도 파일이 따로 있음(내용은 (모름))',
  용어체계='MedDRA 25.0', 만든방식='컴퓨터', 이용허락='MIT', 얻는법='Hugging Face 내려받기', 마지막갱신='2025-03-13', 링크='https://github.com/ds4dh/CT-ADE', 확인수준='소개 쪽')
r('MetaADEDB 2.0', 'c', [(A, '744 709 drug-ADE associations'), (A, '8498 drugs')],
  연도='2021', 원문='부작용 보고(미국·캐나다)와 기존 자료 셋', 언어='영어', 규모='약 8,498개, 쌍 744,709개', 한줄의단위='약-이상사례 쌍', 만든방식='여러 자료를 합침',
  얻는법='웹사이트(무료라고 함)', 링크='https://pubmed.ncbi.nlm.nih.gov/33306787', 확인수준='초록')
r('SIDEKICK', 'c', [('sidekick.txt', 'over 50,000 labels'), ('sidekick.txt', 'cc-by-4.0')],
  만든곳='Ashhad·Mashkova·Hoehndorf', 연도='2025', 원문='미국 라벨', 언어='영어', 규모='라벨 50,000개 넘음', 한줄의단위='약-용어 관계(RDF)', 열='적응증·금기·이상반응',
  용어체계='HPO·MONDO·RxNorm', 만든방식='LLM', 이용허락='CC BY 4.0', 얻는법='Zenodo(160MB)', 마지막갱신='2025-12-01', 링크='https://zenodo.org/records/17779317', 확인수준='소개 쪽')
r('LLM 라벨 추출 비교(Gisladottir)', 'c', [(A, 'specifically GPT-4, are able to match or exceed')],
  만든곳='Gisladottir 등', 연도='2026', 원문='미국 라벨', 언어='영어', 만든방식='LLM 비교(새 자료가 아니라 방법 연구)', 정확도='GPT-4가 따로 학습하지 않고 이전 최고 모형과 같거나 나음',
  얻는법='논문', 링크='https://pubmed.ncbi.nlm.nih.gov/40892374', 확인수준='초록')
r('ODAE', 'c', [(A, '224 neuropathy-inducing drugs'), (G, 'manual curation of related FDA package insert')],
  연도='2019', 원문='미국 첨부문서', 언어='영어', 규모='약 224개', 한줄의단위='약·이상사례·나이·질환 관계', 열='약, 기전, 이상사례, 환자 나이, 치료 질환', 용어체계='OAE',
  만든방식='사람', 이용허락='(모름) 저장소에 표시 없음', 얻는법='GitHub 내려받기', 마지막갱신='2019-01-12', 링크='https://github.com/ODAE-ontology/ODAE', 확인수준='논문 본문')
# ---- d. 그 밖의 언어
r('FarmaTox', 'd', [('farmatox.txt', '1,934 annotated triplets from 26 SmPCs'), ('../farmatox/README.md', '14,629 marketed SmPCs share 9,843 distinct trees'), ('../farmatox/README.md', 'twenty Pharmacy and Pulmonology residents'),
  ('../farmatox/README.md', 'inter-annotator agreement could not be computed'),
  ('../farmatox/llama-3.3-70b-fp8__C__semantico.json', '"Precision": 0.732, "Recall": 0.7275, "F1": 0.7298'), ('../farmatox/llama-3.3-70b-fp8__C__semantico.json', '"F1": 0.8709')],
  만든곳='Ros·Villamañán 등', 연도='2026', 원문='스페인 허가사항(SmPC) 4.8항', 언어='스페인어',
  규모='사람이 단 정답 1,934줄(문서 26개), 컴퓨터가 뽑은 것 563,970줄(문서 14,629개에서 겹치는 글을 뺀 9,843개)', 한줄의단위='이상반응 하나(기관계·빈도와 한 묶음)',
  열='허가번호, 약 이름, 성분, 이상반응, 빈도, 기관계. 컴퓨터가 뽑은 쪽에는 빈도·기관계를 어디서 얻었는지도 있음', 빈도='y(빈도 구간. 원문에 없으면 「빈도 없음」)',
  근거문장='n', 용어체계='기관계 이름만. MedDRA 번호 없음', 만든방식='정답은 전공의 20명, 전체는 Llama 3.3 70B',
  정확도='정답 문서 26개에서 이상반응 F1 0.871, 이상반응+기관계+빈도가 모두 맞는 F1 0.730. 문서마다 한 명만 표시해 일치도는 없음', 이용허락='CC BY 4.0', 얻는법='Zenodo 내려받기',
  마지막갱신='2026-12-13', 링크='https://doi.org/10.5281/zenodo.25165131', 확인수준='실제 데이터')
r('유럽 허가사항 시점별 자료(EU Union Register)', 'd', [('eu2026.txt', '125,026 drug-AE associations'), ('../eu/readme.md', '95.1% AE extraction accuracy'), ('../eu/readme.md', '73.5% exact matches'), ('../eu/readme.md', '36 variables'), ('../eu/readme.md', '95.7% MedDRA')],
  만든곳='Kefala·Painter·Bukhari·Sessa', 연도='2026', 원문='유럽 중앙허가 SmPC 4.8항(과거 판 포함)', 언어='영어', 규모='전체 1,513제품·쌍 125,026개, 공개 표 1,479제품·쌍 110,823개',
  한줄의단위='제품-이상반응 쌍', 열='36개: 제품, 뽑은 말, 라벨에 오른 날짜, MedDRA PT~SOC, ATC, 원문 링크 등', 빈도='n', 근거문장='n(원문 PDF 링크는 있음)', 용어체계='MedDRA 28',
  만든방식='DeepSeek V3, 최신 판은 두 사람이 대조', 정확도='추출 정확도 95.1%(최신 SmPC 대조, 저자 보고). MedDRA 연결 95.7%(정확히 일치 73.5%)', 이용허락='(모름) 저장소에 표시 없음',
  얻는법='GitHub 내려받기(엑셀 19.5MB)', 마지막갱신='2026-10-29', 링크='https://github.com/mauriziosessaku/UnionRegister_SmPCs_Database', 확인수준='실제 데이터')
r('영국 eMC SmPC 추출(Shen·Spruit)', 'd', [('applsci.txt', '32,797 common adverse drug reactions for 647 common medicines'), ('applsci.txt', '0.99 and 0.934'), ('applsci.txt', 'manual review of 37')],
  만든곳='Shen·Spruit', 연도='2021', 원문='영국 eMC에 실린 SmPC 4.8항', 언어='영어', 규모='약 647개, 이상반응 32,797개', 한줄의단위='약(공개 파일 기준)',
  열='주소, 갱신일, ATC, 4.8항 글. 뽑은 이상반응이 어느 파일에 있는지 (모름)', 근거문장='y(4.8항 글)', 용어체계='MedDRA PT 연결은 안 함', 만든방식='컴퓨터',
  정확도='재현율 0.99, 정밀도 0.934(약 37개 사람이 확인)', 이용허락='코드 MIT', 얻는법='GitHub 내려받기', 마지막갱신='2021-03-13', 링크='https://github.com/ianshan0915/ade-extraction', 확인수준='실제 데이터')
r('PROTECT ADR DB', 'd', [('protect.txt', 'contains information up to 30 June 2012')],
  만든곳='EMA PROTECT', 원문='유럽 중앙허가 SmPC 4.8항', 언어='영어', 용어체계='MedDRA', 얻는법='(모름) 파일을 아직 찾지 못함', 마지막갱신='2012-06-30까지의 내용(소개 쪽 기준)',
  링크='https://www.ema.europa.eu/en/news/protect-project-pharmacovigilance-achieves-key-objectives', 확인수준='소개 쪽')
r('이상반응 7가지 특성 자료(Kusch)', 'd', [(A, '393 ADRs'), (A, '95.5%'), (A, '(72.8%)'), (A, '(20.6%)')],
  만든곳='Kusch 등', 연도='2020', 원문='SmPC', 규모='성분 10개, 이상반응 393개', 한줄의단위='이상반응 하나', 열='빈도, 기관계, 중대성, 환자가 알아챌 수 있는지, 시작 시점, 지속 기간, 대처법',
  빈도='y(72.8%를 맞게 연결). 20.6%는 원문에 분명한 빈도가 없음', 용어체계='MedDRA', 만든방식='컴퓨터 추출 뒤 검토', 정확도='추출 F1 95.5%(SmPC 10개)', 얻는법='공개 여부 (모름)',
  링크='https://pubmed.ncbi.nlm.nih.gov/31704490', 확인수준='초록')
r('SmPC 글·표 추출 비교(Lamy)', 'd', [(A, 'evaluate them on 10 SPCs')],
  만든곳='Lamy 등', 연도='2016', 원문='SmPC', 규모='SmPC 10개', 빈도='y(추출 대상)', 만든방식='컴퓨터(방법 연구)', 정확도='글보다 표에서 잘 뽑힘(값은 (모름))', 얻는법='논문',
  링크='https://pubmed.ncbi.nlm.nih.gov/27577400', 확인수준='초록')
r('Bikt', 'd', [(A, 'five major table formats'), (A, 'Manual checks for correctness for all content')],
  만든곳='스웨덴(기관은 (모름))', 연도='2022', 원문='SmPC 이상반응 표', 만든방식='반자동, 내용 전부 사람이 확인', 얻는법='공개 여부 (모름)', 마지막갱신='정기 갱신한다고 함',
  링크='https://pubmed.ncbi.nlm.nih.gov/35612120', 확인수준='초록')
r('DART', 'd', [('dart.txt', '16,029'), ('dart.txt', 'Creative Commons Attribution 4.0')],
  만든곳='나폴리 페데리코 2세 대학', 연도='2025', 원문='이탈리아 허가사항(RCP)', 언어='이탈리아어', 규모='약 16,029개', 한줄의단위='약', 열='표준 항목별 글과 요약, 급여 등급, 치료 분류, 허가번호',
  빈도='따로 정리 안 됨', 만든방식='컴퓨터로 항목을 나누고 LLM이 요약', 이용허락='CC BY 4.0', 얻는법='Hugging Face에서 승인받아야 함', 마지막갱신='2026-05-25',
  링크='https://github.com/PRAISELab-PicusLab/DART', 확인수준='소개 쪽·논문')
r('중국 퀴놀론 첨부문서 온톨로지', 'd', [(A, '165 package inserts'), (A, '2879 classes and 15,711 semantic relations'), (G, '(WHOART) is reused')],
  만든곳='중국의학과학원 의학정보연구소', 연도='2020', 원문='중국 첨부문서', 언어='중국어', 규모='첨부문서 165개, 관계 15,711개', 한줄의단위='약-이상반응 관계',
  열='이상반응, 발생 빈도, 중증도, 영향받는 집단 등(아홉 항목)', 빈도='y', 용어체계='WHO-ART 기반 자체 분류', 만든방식='컴퓨터 추출 뒤 사람 검토', 얻는법='공개 여부 (모름)',
  링크='https://pubmed.ncbi.nlm.nih.gov/32706718', 확인수준='논문 본문')
r('중국 심혈관약 첨부문서 온톨로지(OCVDAE)', 'd', [(A, '194 CVDs'), (A, '736 AEs'), (G, 'All Chinese AE names were also manually translated'), ('ocv.txt', 'ocvdae-merged.owl')],
  만든곳='Wang 등', 연도='2017', 원문='중국 첨부문서', 언어='중국어를 영어로 옮김', 규모='약 194개, 이상반응 736개', 한줄의단위='약-이상사례 관계', 열='약(중국어·영어), 기전, 이상사례(중국어·영어)',
  용어체계='OAE', 만든방식='사람이 모으고 번역하고 용어를 연결', 얻는법='GitHub 내려받기', 링크='https://github.com/OCVDAE/OCVDAE', 확인수준='논문 본문')
r('SGML2SQL', 'd', [('sgml2sql.txt', 'sgml_rawdata'), ('sgml2sql.txt', 'アカウントを作り')],
  만든곳='YUKI-ENT(개인)', 연도='2025~2026', 원문='일본 첨부문서(PMDA SGML/XML)', 언어='일본어', 열='원문 표, 상호작용 표 등. 이상반응 전용 표는 설명에서 못 찾음', 만든방식='코드(일부 LLM)',
  이용허락='(모름) 저장소에 표시 없음', 얻는법='코드만 공개. 원문은 PMDA 계정 필요', 마지막갱신='2026-12-05', 링크='https://github.com/YUKI-ENT/SGML2SQL', 확인수준='소개 쪽')
r('일본 데이터인덱스 부작용 DB', 'd', [], 만든곳='데이터인덱스(민간)', 원문='일본 첨부문서', 언어='일본어', 얻는법='상품. 소개 PDF를 못 받음',
  링크='https://www.data-index.co.jp/dicsys/wp-content/uploads/2022/04/db_fuku.pdf', 확인수준='검색 요약만')
r('첨부문서 정보 추출 시제품(교토대)', 'd', [('kyoto.txt', 'SGML'), ('kyoto.txt', '0.80')],
  만든곳='교토대', 연도='2020', 원문='일본 첨부문서 PDF', 언어='일본어', 만든방식='컴퓨터. SGML에서 정답을 자동으로 만들어 학습', 정확도='글자 단위 F값 0.80과 0.61(두 조건)', 얻는법='논문',
  링크='https://www.anlp.jp/proceedings/annual_meeting/2020/pdf_dir/G4-5.pdf', 확인수준='논문 일부')
r('일본 후생노동과학연구 보고서', 'd', [], 연도='2018', 원문='일본 첨부문서', 언어='일본어', 얻는법='PDF를 못 받음(시간 초과)',
  링크='https://mhlw-grants.niph.go.jp/system/files/2018/181013/201803016A_upload/201803016A0009.pdf', 확인수준='검색 요약만')
r('EU 제품정보 문장 말뭉치', 'd', [('snd.txt', '783 K sentences'), ('snd.txt', '1258 medicinal products were initially included, of which 5 were subsequently excluded')],
  만든곳='웁살라대(Westman)', 연도='2022', 원문='유럽 중앙허가 SmPC·환자용 설명서', 언어='영어', 규모='제품 1,253개, 문장 약 783,000개', 한줄의단위='문장', 열='문장 글(이상반응 표시는 없음)', 빈도='n',
  근거문장='y', 용어체계='없음', 만든방식='컴퓨터로 문장을 나눔', 얻는법='로그인 없이 CSV(194MB)', 마지막갱신='2022-05-03 추출', 링크='https://snd.se/en/catalogue/dataset/2022-157-1/1', 확인수준='소개 쪽')
r('John Snow Labs 이상반응 표', 'd', [('jsl.txt', 'PT codes, System Organ Class (SOC) codes')],
  만든곳='John Snow Labs', 원문='유럽 SmPC', 언어='영어', 열='제품, 성분, MedDRA PT·SOC 번호', 용어체계='MedDRA', 이용허락='자체 약관', 얻는법='약관 동의 필요',
  링크='https://johnsnowlabs.com/marketplace/adverse-reaction-with-preferred-term-and-system-organ-class-codes', 확인수준='소개 쪽')
r('TCM-NER', 'd', [], 원문='중약 설명서', 언어='중국어', 링크='https://tianchi.aliyun.com/dataset/86819', 확인수준='검색 요약만')

# ---- 인용 추적(인용추적.py)에서 더한 것
C = 'cite.txt'
r('AskFDALabel', 'c', [(C, '0.911 for AE annotation'), (C, 'All data used in this study can be found in the electronic supplementary material')],
  만든곳='미국 FDA(Wu 등)', 연도='2025', 원문='미국 라벨', 언어='영어', 만든방식='LLM이 라벨을 찾아 읽고 답함(방법 연구)',
  정확도='이상반응 표시 F1 0.911(시험 자료 이름은 초록에 없음)', 얻는법='논문 부록에 연구에 쓴 자료가 있다고 함', 링크='https://pubmed.ncbi.nlm.nih.gov/39979771', 확인수준='초록')
r('LabelComp', 'c', [(C, '87 drug labeling PDF pairs'), (C, 'from 0.795 to 0.936'), (C, 'https://github.com/seldas/labelComp/')],
  만든곳='미국 FDA(Neyarapally 등)', 연도='2024', 원문='미국 라벨(옛 판과 새 판)', 언어='영어', 규모='라벨 PDF 87쌍(검증용)', 만든방식='컴퓨터(BERT). 두 판을 비교해 달라진 이상반응을 찾음',
  정확도='F1 0.795~0.936, 재현율 0.997 이상(87쌍)', 얻는법='GitHub에 코드', 링크='https://pubmed.ncbi.nlm.nih.gov/39085589', 확인수준='초록')
r('미국 라벨 구역별 이상반응 연구(Wu)', 'c', [(C, '1164 single-ingredient drugs'), (C, '3819 out of 21,920'), (C, 'Oracle Text search')],
  만든곳='미국 FDA(Wu 등)', 연도='2019', 원문='미국 라벨', 언어='영어', 규모='단일 성분 약 1,164개, 이상반응 용어 3,819개', 열='라벨 구역(박스경고·경고·이상반응)별 MedDRA 용어',
  용어체계='MedDRA', 만든방식='컴퓨터(용어 검색)', 얻는법='공개 여부 (모름)', 링크='https://pubmed.ncbi.nlm.nih.gov/30871458', 확인수준='초록')
r('면역항암제 이상반응표(Wang·Xu)', 'c', [(C, 'manually extracted and standardized irAEs'), (C, 'six FDA-approved ICIs'), (C, 'A total of 893 irAEs')],
  만든곳='케이스웨스턴리저브대(Wang·Xu)', 연도='2019', 원문='미국 라벨', 언어='영어', 규모='약 6개, 면역 관련 이상반응 893개', 만든방식='사람', 얻는법='공개 여부 (모름)',
  링크='https://pubmed.ncbi.nlm.nih.gov/30976759', 확인수준='초록')
r('한국어 SNS 부작용 글 분류(Lee)', 'b', [(C, 'from 2005 to 2020 were collected from NAVER'), (C, '85% and 80% accuracy')],
  만든곳='Lee 등', 연도='2024', 원문='네이버 블로그·카페·질문 글(허가사항 아님)', 언어='한국어', 한줄의단위='글', 빈도='해당 없음', 만든방식='사람이 표시한 글로 컴퓨터를 학습',
  정확도='부작용 글 분류 정확도 85%(케토프로펜), 80%(아세클로페낙)', 얻는법='공개 여부 (모름)', 링크='https://pubmed.ncbi.nlm.nih.gov/39565685', 확인수준='초록')
# ---- 검사
def N(x): return re.sub(r'\s+', ' ', html.unescape(re.sub(r'</?[a-zA-Z][^>]*>', ' ', x)).replace('**', '').replace('–', '-')).strip()
def squeeze(x): return N(x).replace(' ', '')
cache, bad, n = {}, [], 0
for d, ev in R:
    for f, s in ev:
        n += 1
        p = H/'data/원문'/f
        if not p.exists(): bad.append((d['이름'], f, '파일 없음')); continue
        if f not in cache: cache[f] = squeeze(p.read_text(errors='replace'))
        if squeeze(s) not in cache[f]: bad.append((d['이름'], f, s))
# 실제 데이터에서 센 값을 채운다
j = json.loads((H/'../data/onsides/release/annotations/jp-annot.json').read_text())
se = [l.split('\t') for l in gzip.open(H/'data/pvsider/se.tsv.gz', 'rt')]
c = sqlite3.connect(f'file:{(H/"../data/onsides/onsides.db").resolve()}?mode=ro', uri=True)
q = lambda t: c.execute('select count(*) from '+t).fetchone()[0]
src = dict(c.execute('select source,count(*) from product_label group by 1'))
val = {'JP_N': f'라벨 {len({x["label_id"] for x in j})}개, 항목 글 {len(j)}개',
       'SE_N': f'{len(se):,}줄, 약 번호 {len({x[0] for x in se}):,}개',
       'ON_N': f'라벨 {q("product_label"):,}개(미국 {src["US"]:,}·영국 {src["UK"]:,}·일본 {src["JP"]:,}·유럽 {src["EU"]:,}), {q("product_adverse_effect"):,}줄'}
names = [d['이름'] for d, _ in R]; assert len(names) == len(set(names))
for d, _ in R:
    assert not set(d)-set(K), set(d)-set(K)
    d['규모'] = val.get(d.get('규모'), d.get('규모', '(모름)'))
print(f'자료 {len(R)}개, 대조 {n}건, 어긋남 {len(bad)}건')
for b in bad: print('  ', b)
print('원문을 못 연 줄:', [d['이름'] for d, e in R if not e]); print(val)
if bad: sys.exit(1)
(H/'자료목록.tsv').write_text('\t'.join(K)+'\n'+''.join('\t'.join(d.get(k, '(모름)') for k in K)+'\n' for d, _ in R))
print(collections.Counter(d['확인수준'] for d, _ in R))
