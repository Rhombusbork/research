# 선정 기록 (재현용)

`paper-100-plan.md` §4의 규칙으로 100편을 확정한 과정. **검색식·날짜·시드·순번을 그대로 남긴다.**
한 편이라도 규칙 밖에서 들어오면 여기에 사유를 적는다. 버린 편은 `excluded.tsv`.

| 묶음 | 검색식 / 열거 경로 | 실행일 | 모집단 수 | 선정 수 | 비고 |
|---|---|---|---|---|---|
| C1 | PubMed `("reaction yield" OR "reaction performance" OR retrosynthe*) AND (benchmark OR "random features" OR baseline OR "data leakage" OR "scaffold split")`, pdat 2018–2026, sort=relevance(Best Match) 상위 20 | 2026-12-16 | 114 | 10 | 사전 점수 `bin/select.py`, 후보 원자료 `raw/C1.json`, 선정·탈락 전부 `selection.tsv`. 계획이 중심으로 기대한 Comment·반박문 계열은 이 검색식 상위 20에 들어오지 않았다 |
| A | researchparasite.com 첫 화면 'Award Recipients'(사본 `raw/A_researchparasite_home_20261216.html`) → 2017~2024 × Junior·Sustained 16명(Mid-career 부문은 사이트에 없음, 2025 수상자 명단은 페이지에 없음). 최근 연도부터, 같은 해는 Junior 먼저 → 2020~2024 10명. 사이트가 논문을 지목한 것은 2017·2018뿐이라 10명 모두 'PubMed 저자 검색(수상 ±2년) → Crossref 피인용 최다 2차 분석 논문' 규칙 적용 | 2026-12-16 | 16 | 10 | 아래 A 판정 기록 |
| B | 챌린지 8종 각각 PubMed 제목 검색(`"CASP16"[ti] AND assessment`, `"CAGI"[ti]…`, `CAPRI[ti] AND …`, `CAFA[ti] AND function prediction`, `(SAMPL9 OR SAMPL10 OR euroSAMPL OR SAMPL8)[ti]`, `CACHE[ti] AND challenge`, `DREAM[ti] AND challenge AND (crowdsourc* OR community)`, `"blind test" AND "crystal structure prediction"`) 출판일 역순 → 최신 라운드 공식 논문. 제3자 재평가: Europe PMC 3회(`raw/B_third.json`·`B_third2.json`·`B_third3.json`) 피인용순 | 2026-12-16 | 8 챌린지 + 후보 37·11·1 | 10 | 아래 B 판정 기록 |
| C2 | PubMed `CASMI[tiab] OR "critical assessment of small molecule identification"[tiab]`(46건, 출판일 역순) + `(MassBank[ti] OR GNPS[ti] OR "spectral library"[ti]) AND (evaluat*[ti] OR benchmark*[ti] OR quality[ti] OR error*[ti] OR assess*[ti] OR curation[ti])`(25건) + MassBank/GNPS 보조 검색 1회 → 20편 수작업 풀(`raw/C2.json`) → `bin/select.py` 상위 10 | 2026-12-16 | 20 | 10 | 아래 C2 판정 기록 |
| C5 | PubMed ① `("Open Reaction Database" OR USPTO) AND reaction*`(79건) Best Match 상위 10 + ② `reproducib*[tiab] AND ("experimental procedure*"[tiab] OR "reaction conditions"[tiab] OR "synthetic procedure*"[tiab]) AND (organic[tiab] OR "chemical reaction*"[tiab]) AND (report*[tiab] OR data*[tiab])`(20건) 상위 10, pdat 2019–2026 → `raw/C5.json` 20편 → 상위 10 | 2026-12-16 | 79+20 | 10 | 아래 C5 판정 기록 |
| D | Europe PMC `TITLE_ABS:("reference genome" OR "genome build" OR "annotation version" OR "database version" OR "GRCh38" OR "hg19" OR "Ensembl release" OR "ClinVar" OR "gene annotation" OR "annotation database") AND TITLE:("version" OR "versions" OR "release" OR "releases" OR "build" OR "update" OR "over time" OR "reclassification") AND TITLE_ABS:(discordan* OR "changed" OR "change" OR reclassif* OR "impact")`, 2018–2026, 학술논문, 피인용순 상위 20(`raw/D.json`) → 사전 점수 → 같은 자원 2편 상한 | 2026-12-16 | 38 | 10 | 아래 D 판정 기록 |
| E | Europe PMC `TITLE_ABS:("secondary analysis of publicly available" OR "we reanalyzed" OR "we re-analyzed" OR "reanalysis of")` AND 자료원 조건(GEO/SRA/PRIDE·ProteomeXchange/IPD/그 외=앞 넷 모두 NOT), 2020–2026, 학술논문, 자료원마다 피인용순 6편(`raw/E_*.json`) → 사전 점수 상위 3 = 15 | 2026-12-16 | GEO 80·SRA 12·PRIDE 24·IPD 33·기타 5,206 | 15 | 아래 E 판정 기록 |
| F | `research-pitfalls.md` 각주 1차 문헌 전수(PubMed 색인분 14편) + Europe PMC `TITLE_ABS:"reproducibility" AND TITLE_ABS:("failed to replicate" OR "retraction")` 학술논문 피인용순 6편(108건 중) → 20편(`raw/F.json`) → 상위 10 | 2026-12-16 | 14+108 | 10 | 아래 F 판정 기록 |
| G | PubMed `"Nucleic acids research"[ta] AND 54[vi] AND D1[ip]` → 187건에서 정정 3건 제외 184편(PMID 오름차순) → `random.Random(20261216).sample(pop,20)`(`raw/G.json`) → 사전 점수 상위 10 | 2026-12-16 | 184 | 10 | 계획의 182편(신규 84·갱신 86)과 2편 차이: PubMed 색인 기준이라 서문·해설 일부가 섞였을 수 있다. S2 수동 보정 없음(전부 기존 자료 집적형으로 판정) |
| I | PubMed, 분야 8개 × 고정 검색식 2개(재분석형·판본형), pdat 2018–2026, Best Match → 검색식마다 **PMC 전문이 있는 앞 2편**(`bin/bundle_i.py`, `raw/I.json`, 분야별 `raw/I_<분야>.json`) → 분야 풀 3~4편에 사전 점수 상위 2 = 16 → 최저점·최古·시드 순으로 1편 버려 15 | 2026-12-17 | 분야·검색식별 건수는 `raw/I.json` (예: 지구-재분석 1,772, 천문-판본 2) | 15 | 아래 I 판정 기록 |
| H | PubMed(Europe PMC 503) `"pubmed pmc open access"[filter] AND journal article[pt] NOT (review·체계적 문헌고찰·메타분석·사설·편지·논평·뉴스·정정·철회·증례·지침·프리프린트)[pt]`, pdat 2023-01-01–2026-12-16 → 시드 `20261216`로 월(건수 가중) → 일(건수 가중) → 그날 안 균등 순번(pub_date 정렬) 20편(`bin/bundle_h.py`, `raw/H.json`) → PMC JATS `article-type=research-article`인 앞 10편 | 2026-12-17 | 2,497,090 | 10 | 아래 H 판정 기록. 사전 점수 없음 |
| R | 선별 묶음 10개(A·B·C1·C2·C5·D·E·F·G·I)의 탈락군(N)을 묶음마다 시드 `20261216`로 섞어 **PMC 전문이 있는 첫 편**(`bin/bundle_r.py`) | 2026-12-17 | 탈락군 7~13 | 10 | 아래 R 판정 기록 |

## 고정 난수 시드

- G(NAR 2026 Database Issue 무작위 10): seed `20261216`
- H(Europe PMC 무작위 10): seed `20261216`

## 공통 절차 (2026-12-16 기본값, 계획에 없던 것을 정함)

- **20편을 고르는 순서**: 계획에 정렬 기준이 없는 묶음은 PubMed Best Match 상위 20(재현 가능한 고정 순서).
- **사전 점수 S1~S5 판정**: 초록·메타데이터만 보고 `bin/select.py`의 정규식으로 기계 판정(R2·R3: 저자·소속은 읽지 않는다). S2는 기본 1, 초록에 실험·설비 단계가 보이면 0으로 수동 지정하고 여기 적는다. S5 = PMC 전문 존재.
- 수동 보정: C1 16위(36774523) S1=0 — 독점 사내 자료.
- **탈락군**은 `selection.tsv`의 `selected=N`. `excluded.tsv`는 전문 접근 실패로 대체된 편만.
- **네트워크(2026-12-16)**: researchparasite.com·www.ebi.ac.uk·academic.oup.com을 환경 허용 목록에 추가했고 사용자가 접근을 승인했다.

## A 판정 기록 (2026-12-16)

- **"2차 분석 논문" 정의(기본값)**: 원자료를 그 논문이 만들지 않은 분석·통합 논문. 리뷰·관점문·소프트웨어 논문·벤치마크 대회 보고는 제외. 공공 자료를 통합한 DB 논문은 포함.
- 동명이인: PubMed 저자명 검색 결과에서 분야가 다른 논문은 제외(검색식·원결과 `raw/A.json`, `raw/A2.json`). 저자명 노출은 이 묶음의 규칙상 불가피하다(R3 예외로 기록).
- 판정: Turco 2024J → 37235661 · Naithani 2024S → 34791415(65인 DB 논문; 리뷰 2편 제외) · Skinnider 2023J → 34584091 · Ballester 2023S → 34850907(JASPAR 2022, DB 정의상 포함) · Pilgrim 2022J → 33764469 · Eren 2022S → 33323122(anvi'o 소프트웨어 논문·리뷰 2편 제외) · Nieto 2021J → 32457147 · Paps 2021S → 31956023(리뷰 34637740 제외) · Raman 2020J → 30104565(1차 자료 논문들 제외) · Harris 2020S → 35545679(Mutationathon 35018888은 방법 리뷰+대회라 제외).
- 탈락군(R 되살림용): 2017~2019 수상자 6명. `selection.tsv`에 N으로 남김.

## B 판정 기록 (2026-12-16)

- **최신 라운드에 공식 논문이 여럿이면** 그 챌린지의 대표 부문 1편: CASP16 → 단백질 단량체 평가(40820259), CSP 7차 → 구조 생성 편(39405196, 순위화 편은 탈락군). CAGI는 라운드별 공식 논문 대신 2024 종합 공식 논문(38389099)이 최신.
- **프리프린트 허용**: CAFA5(42094442)·SEA-AD DREAM(42465286)은 최신 라운드 공식 보고가 아직 bioRxiv뿐이라 그대로 둔다.
- DREAM은 단일 챌린지가 아니라 시리즈라 '최신 라운드' = 출판일이 가장 최근인 DREAM 챌린지 주최 측 보고.
- **제3자 판정**: 제목·초록으로 1차 거른 뒤 저자 명단을 확인했다(R3 예외, A와 같은 사유). 참가자 자기 보고·주최 측 공식 보고는 제외.
- 조건을 만족한 제3자 재평가는 **1편뿐**(Gillis·Pavlidis 2013, CAFA1 독립 분석). 남는 1편은 같은 후보군의 다음 피인용 순번인 Score_set(25179222, 2014)으로 채웠다 — **저자가 CAPRI 주최 측이라 '제3자' 조건을 어긴 대체**다. 독립성이 결론에 쓰일 때는 이 편을 빼고 본다.

## C2 판정 기록 (2026-12-16)

- **풀 구성(기본값)**: CASMI 공식 결과 논문 3(2012·2013·2016; 2017·2022 공식 논문은 PubMed에서 못 찾음) + 제3자 재평가 3(EPA 5년 되짚기 32585902, 도구 비교 29086039, 라이브러리 조각 주석 분광 검증 38355930) + 스펙트럼 라이브러리 평가 6 → 12편. 20을 채우려고 **CASMI 자료로 성능을 보고한 최신 방법 논문 8편**(출판일 역순)을 넣었다. 계획의 모집단 정의(공식·재평가·라이브러리 평가)보다 넓다.
- 동명 약어(CASMI 척추관절염 지표, 줄기세포 CASMI) 제외. 리뷰 29748461 제외.
- S2 수동 0: 6위 38355930(적외선 분광 실험), 12위 42390619(54인 스펙트럼 측정·기탁).
- 결과: 방법 논문 6편이 상위에 들어왔다 — **사전 점수가 코드·수치 보고가 많은 방법 논문을 끌어올린다**는 관찰(선별 편향 후보, §4-1 대조군으로 잴 것).

## C5 판정 기록 (2026-12-16)

- 계획의 검색식 ②(`"reproducib*" AND (synthesis OR …)`)를 그대로 돌리면 4,964건이고 상위가 나노입자·MRI 프로토콜이었다(`raw/C5b.json` 이전판). **화학 반응 맥락 조건을 붙여 좁혔다**(위 검색식). 좁힌 뒤에도 상위 다수가 습식 실험 논문이다.
- ①의 2위 '면역조절 NK 세포'(38583553)는 주제 무관으로 빼고 11위로 채웠다.
- S2 수동 0: 3·10·11·13·14·15·16·17·18·20위(합성·장비·측정이 결과 앞에 있음).
- 37724339(RPBP)는 C1 풀에서 탈락(N)했던 편이 여기서 선정됐다 — 묶음 간 중복 선정은 아니다.
- 선정 10편 중 '보고 완전성'을 직접 재는 논문은 0~1편(ORD 자원 논문 정도)이고 반응 예측 방법 논문이 다수다 — 검색식이 계획 의도(절차 보고 완전성)를 잘 잡지 못한다는 사실로 기록.

## D 판정 기록 (2026-12-16)

- **계획의 고정 검색식이 작동하지 않았다**: Europe PMC 전문 검색은 11,557건(본문 어딘가의 단어 일치, 상위가 QIIME2·ACE2 등 무관), 제목·초록 제한은 7건(전부 무관). 판본 맥락어(참조 유전체·빌드·ClinVar·주석 DB)와 제목의 판본어를 요구하도록 바꿨다(위 검색식). 'guideline' 계열은 임상 지침 갱신 문서가 상위를 덮어 뺐다.
- S2 수동 0: 7위 34621505(유전체 조립 = 시퀀싱), 13위 31916644(실험 검증 포함).
- **같은 자원 상한**: ClinVar 기반 4편 중 사전 점수 순 앞 2편(39085881·33761318)만 남기고 32665702·31752965는 탈락. 39085881·33761318은 같은 RENOVO 계열 — 한 연구실 2편 상한 안.
- 39669626은 스코핑 리뷰지만 D 규칙이 리뷰를 빼지 않아 둔다.

## E 판정 기록 (2026-12-16)

- 계획 검색식의 `A OR B OR C AND (…)` 우선순위가 모호해 **재분석 문구 전체 AND 자료원**으로 읽었다. PubMed 대신 피인용 정렬이 되는 Europe PMC(제목·초록 범위)를 썼다.
- 자료원마다 2배수(6편) → 사전 점수 상위 3 (R5).
- 풀에서 뺀 것: GEO 32587299(인도 강수량 — 'GEO' 단어 우연 일치), IPD 36797070(IPD 메타분석 입문 해설 — 재분석 아님). 각 풀은 5편이 됐다.
- S2 수동 0: GEO 37215989(세포·동물 실험 포함), SRA 42595979(자기 배양·시퀀싱 자료 기술 논문).
- 관찰: GEO 상위 피인용은 '허브 유전자 찾기'형 생물정보 논문, 기타(자료원 미명시)는 기후·대기와 사망률 연결 논문이 상위다.

## F 판정 기록 (2026-12-16)

- 각주 문헌 16편 중 PubMed 미색인 2편(Roberts 2021 Nat Mach Intell, Scheel 2021 AMPPS — 후자는 PsyArXiv판만 Europe PMC에 있음)은 풀에서 뺐다. 처음 Scheel을 저자 검색으로 찾다 엉뚱한 논문(34566854, 혈전 투과성)이 잡혀 지웠다.
- 각주가 14편이라 10을 넘지만, R5(2배수)를 지키려고 보충 검색 상위 6편을 더해 20을 만들었다. 보충 6편은 대부분 주제 밖(eQTL·병리 판독·수술·센서)이다.
- S2 수동 0: Errington 2021 재현 실험(34874005), COAG·EU-PACT 임상시험 2편, eQTL 기능 실험, 병리 판독, 체내 실험(철회 논문 31465825), 수술, 센서.
- **철회 논문 31465825(나노입자 체내 실험)가 동점 최근 연도 규칙으로 선정됐다.** 규칙대로 둔다. Ziemann 2016(27552985)은 같은 점수의 이전 연도라 탈락하고 후속편 Abeysooriya 2021(34329294)이 선정됐다.

## I 판정 기록 (2026-12-17)

- **PubMed를 썼다**: Europe PMC 검색이 2026-12-16 21:4x UTC(한국 12-17 06시대)에 503(서비스 일시 중단)이었고, 이 환경에서 열리는 전문은 PMC뿐이다(출판사·arXiv 호스트는 프록시가 막는다). 그래서 **검색식마다 PMC 전문이 있는 앞 2편**을 취했다 — 계획의 '전문 막히면 다음 순번' 규칙을 열거 단계에서 미리 적용한 것이다. 건너뛴 편은 `raw/I.json`의 `skipped`.
- 검색식(고정): 재분석형 `("reanalysis" OR "re-analysis" OR "secondary analysis" OR "publicly available data" OR "open data")[tiab]`, 판본형 `("data version*" OR "dataset version*" OR "database version*" OR "data revision*" OR "revised data" OR "data vintage*" OR "new version" OR "previous version*" OR "updated version" OR "data release*")[tiab] AND (discrepan* OR changed OR differ* OR inconsisten*)[tiab]`. 분야어는 `bin/bundle_i.py`.
- 첫 시도(판본형에 `release[ti]`·`revision*[ti]`, 교통에 `transit[ti]`, 천문에 `galax*`)는 약물 방출·Galaxy 워크플로 같은 단어 우연 일치가 상위를 덮어 분야어·판본어를 좁혔다. 좁힌 뒤에는 **수동 제외 없이** 규칙 결과를 그대로 썼다.
- **관찰(사실)**: PubMed로는 분야 밖 논문이 거의 잡히지 않는다. 스포츠·교통·법 풀의 상당수가 의학 논문(스포츠의학, 외상성 뇌손상, 소아 펜타닐)이고, 천문·계량경제·법·고고는 풀이 3편뿐이다. 이 묶음은 '분야 밖'보다 '의생명 색인 안의 주변부'에 가깝다 — 예측 12를 판정할 때 이 한계를 함께 적는다.
- 16→15: 사전 점수 최저(2점) 중 최古(2021), 동년은 시드 `20261216` → I-arch 34960494(교통사고 중증도 ML 벤치마크, 고고 분야어 우연 일치)를 버렸다.

## 전문 없는 선정 편 대체 (2026-12-17)

- 이 환경에서 열리는 전문은 PMC뿐이다(출판사·arXiv·bioRxiv 호스트는 프록시가 막는다, 2026-12-16 확인). PubMed→PMC 링크(elink)로 다시 확인해 **선정 편 중 PMC 전문이 없는 11편**을 계획 §4-2 규칙('전문이 막히면 같은 규칙의 다음 순번')대로 바꿨다. 버린 편과 사유는 `excluded.tsv`.
- 사전 점수 묶음(C1·C2·C5·E)은 `bin/replace.py`가 `select.py`와 같은 정렬(점수↓·연도↓·시드)을 다시 만들고 PMC 있는 편만 남긴다: C1 1편, C2 3편, C5 2편, E-GEO·E-IPD 각 1편.
- A: Paps 2021S 31956023 → 같은 규칙(수상 ±2년 2차 분석, Crossref 피인용) 다음 35048381(피인용 45; 다음 34239520은 32).
- B: euroSAMPL1 40891233 → 같은 챌린지 계열의 다음 최신 공식 논문 38444308(SAMPL9 host-guest). Score_set 25179222 → 같은 후보군 다음 피인용 27802573(HADDOCK, CASP-CAPRI 1차) — **이 편도 참가자 자기 보고라 제3자 조건을 어긴다.** B의 '제3자 2편'은 실제로 1편(23630983)뿐이다.
- **관찰(사실)**: C2의 대체로 CASMI 공식 논문 2편(24958137·26819882)과 제3자 검증 38355930이 들어오고 2025–26 방법 논문 3편이 빠졌다. C5에서는 ORD 자원 논문(34727496)이 빠지고 습식 합성 논문 2편이 들어왔다. 전문 접근 제약이 묶음 구성을 바꾼다.

## H 판정 기록 (2026-12-17)

- Europe PMC가 503이라 PubMed로 같은 모집단(2023–2026, 오픈액세스, 연구논문)을 만들었다. 연구논문 판정은 PubMed 출판 유형(제외 목록)으로 1차, PMC JATS `article-type=research-article`로 2차(기계 판정). 6번 41404268(brief-report, 진로 에세이)이 빠지고 11번이 들어왔다. 10번 43130246(박동기 후 동정맥루)은 증례 이미지에 가깝지만 JATS 유형이 research-article이라 규칙대로 둔다.
- 표본 추출은 월·일 건수 가중 후 일 안 균등이라 **논문 단위로 균등**하다(esearch가 9,999번째 이후를 주지 않아 날짜로 쪼갰다).

## R 판정 기록 (2026-12-17)

- A의 탈락군은 PMID가 미확정이었다(2017~2019 수상자). 뽑힌 편만 A 규칙으로 확정했다: 2017 Junior Yu → 사이트가 지목한 연구(TCGA 병리 영상 재분석) 27527408. 2018 Junior Ben-David(28991255)는 첫 시도에서 뽑혔다가 시드 절차를 'PMC 있는 첫 편'으로 바꾸며 다시 뽑아 빠졌다.
- 건너뛴 편(PMC 없음): A 31956023 · B 40891233·21993855 · C1 31825611 · C2 10197350·41273802·42308958 · C5 37724339 · E 38861092.
- R 5번 33476007(19F MRI 기초 개념)은 C5 검색식이 잡은 주제 밖 편이다 — 되살림군에 주제 밖이 섞이는 것도 선별의 효과로 본다.

## 읽기 순서 (2026-12-17)

- 130편 확정 후 `order.tsv`에 P001~P130을 매겼다. **묶음 순서로 읽지 않고 시드 `20261216`로 섞었다** — 읽는 동안 판정 기준이 흘러도 묶음 간 비교(특히 H·R 대 선별군)에 체계적으로 실리지 않게 하려는 기본값이다.
