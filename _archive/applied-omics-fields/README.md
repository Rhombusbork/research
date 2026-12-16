# 소프트웨어 × 실제 생물 측정 자료 — 좁은 계열 후보

2026-12-16. 정밀종양학과 같은 계열(소프트웨어 도구를 시퀀싱·질량분석·영상 같은 실제 측정 자료에 적용하는 분야)만 본다.
`field-scoring-plan.md`의 넓은 30분야 채점(F01~F30)과는 별개다 — 그 목록은 다시 채점하지 않았다. 겹치는 곳만 "넓은 표" 칸에 적었다.

| 파일 | 내용 |
|---|---|
| `README.md` (이 파일) | 후보 목록과 뽑은 경로 |
| `fields-table.md` | 다섯 칸(①~⑤)을 칸별 표로. 합산 점수 없음 |
| `pm_hits.tsv` | 사례·자원 논문의 PubMed 서지 확인 결과(PMID, 1저자, 학술지, 연도, 제목, 초록 속 숫자) |
| `sat_counts.tsv` | 포화 신호 — 분야별 "같은 틀" 검색식의 PubMed 연도별 건수 |
| `scripts/pmq.py`, `scripts/queries.tsv` | 서지 확인 스크립트·검색식 (`python3 scripts/pmq.py scripts/queries.tsv pm_hits.tsv`, 이어받기 가능) |
| `scripts/counts.py`, `scripts/sat.tsv` | 연도별 건수 (`python3 scripts/counts.py scripts/sat.tsv sat_counts.tsv 2015 2020 2025`) |

심층 평가(§10 9단계)는 사용자가 고른 분야마다 `resources/<분야>/`에 따로 만든다.

## 1. 외부 열거 세 개

| 기호 | 목록 | 받은 날·방법 | 크기 |
|---|---|---|---|
| **G** | Galaxy Training Network 주제 | 2026-12-16, `training.galaxyproject.org/training-material/api/topics.json` | 36주제 |
| **N** | nf-core 파이프라인 | 2026-12-16, `nf-co.re/pipelines.json` | 166개(보관 제외) |
| **R1** | 교수님 리뷰 1 — 정밀종양학 생물정보 도구 (`bioinformatics/01_…`) | 정리본의 13개 절 | — |
| **R2** | 교수님 리뷰 2 — 바이오뱅크 시대 유전 연구 (`bioinformatics/02_…`) | 정리본의 6개 절 | — |

## 2. 거른 규칙

1. 세 목록의 항목을 **응용 분야**(무엇을 재서 어떤 사람·질병 질문에 쓰나)로 묶었다. 측정 처리 단계만 있는 항목(품질관리, 역다중화, 형식 변환, 참조 구축 등 N의 `demultiplex`·`bamtofastq`·`references`)은 뺐다.
2. **사람·질병과 이어지지 않는 것은 뺐다**: G의 기후·생태·식물·재료과학·디지털 인문학·합성생물, N의 `rangeland`·`meerpipe`·`troughgraph`·`spinningjenny`, 고DNA(`eager`·`coproid`), 비인간 유전체 조립·계통(`bacass`·`genomeassembler`·`phyloplace` …).
3. 정밀종양학(G 없음, N `sarek`·`oncoanalyser`·`tumourevo`, R1 전체)은 **비교 기준(A00)** 으로 표에 함께 둔다.
4. 이미 사용자가 진행 중인 약물유전 자체(star allele 호출)는 후보에서 뺐다 — `studies-status.md`에 있다.

## 3. 후보 12개 + 비교 기준

| # | 분야 | G | N | R | 넓은 표와 겹침 |
|---|---|---|---|---|---|
| A00 | **정밀종양학 (비교 기준)** | — | sarek, oncoanalyser, tumourevo, rnafusion, variantprioritization | R1 전체 | — |
| A01 | 희귀질환 유전체 진단 (엑솜·전장 유전체로 원인 변이 찾기) | variant-analysis | raredisease, longraredisease, drop, rarevariantburden | R2 §5 | — |
| A02 | 단일세포 전사체 (질환 조직의 세포별 발현) | single-cell | scrnaseq, scdownstream, scnanoseq, hadge | R1 §3 | F25 일부 |
| A03 | 공간 오믹스·디지털 병리 (조직 사진·위치 있는 발현) | imaging, ai4life | spatialvi, sopa, spatialaxe, mcmicro, histopathology | R1 §9·전망 | — |
| A04 | 임상 단백체 (질량분석 + 혈장 단백질 패널·pQTL) | proteomics | diaproteomics, mspepid, proteogenomicsdb | R1 §4, R2 §4 | F26 일부 |
| A05 | 임상 대사체 (질량분석·NMR) | metabolomics | metaboigniter | R1 §6, R2 §4 | F30 일부 |
| A06 | 사람 미생물군 (장내 메타유전체) | microbiome | taxprofiler, mag, ampliseq, funcprofiler, daamicrobiome | R2 §4 | — |
| A07 | 병원체 유전체·항미생물제 내성 | covid19, one-health, variant-analysis | viralrecon, funcscan, tbanalyzer, pathogensurveillance, plasmodiumdrugres | — | — |
| A08 | 후성유전체 (DNA 메틸화·노화 시계) | epigenetics | methylseq, methylarray, methylong | R1 §5 | — |
| A09 | 면역유전체 (HLA·T/B세포 수용체·면역펩타이드) | — | hlatyping, airrflow, mhcquant, epitopeprediction | — | — |
| A10 | 바이오뱅크 유전 역학 (GWAS·PRS·멘델 무작위화) | variant-analysis, statistics | gwas, gwasgeneassocationtesting, phaseimpute | R2 전체 | F29 일부 |
| A11 | 벌크 전사체 질환 재분석 (암 밖, GEO 등) | transcriptomics | rnaseq, differentialabundance | R1 §3·§8 | F25 일부 |
| A12 | 약물 섭동·약물 반응 자료 (세포주 약물 스크리닝·발현 섭동·재창출) | — | drugresponseeval, diseasemodulediscovery | R1 §8·§11 | — |

12개 — 요청 범위 10±3 안.
