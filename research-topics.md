# 연구해볼 만한 주제 (2026-12-05 기준)

단독 후보 11개와 조합 질문 9개를 6배치에 걸쳐 공격한 결과. 과정은 [research-candidates.md](research-candidates.md),
[resources/lit-sweep/combos/attacks.md](resources/lit-sweep/combos/attacks.md)에 있다.

## 살아남은 것

| # | 주제 | 하는 일 | n | 비용 | 성격 | 치명적 약점 |
|---|---|---|---|---|---|---|
| **1** | **CYP2D6 활성체계 심판** | CPIC 범주형 활성값(AV) 대 CEPAM 연속 활성(APA)을 PK-DB 실측 노출로 대조 | **연구 13개** | $0 | 탐색적 사례분석 | n이 13개. 기질·용량·병용약 통제 불가 |
| **2** | **PK 문헌의 유전형 보고 재사용성** | 476행·85연구를 유전자별 보고 형식으로 분류, 활성 계산 가능 비율 측정 | 연구 85개 / 11,059명 | $0 | 자원·메타연구 | 결론이 "낮다"로 수렴할 게 거의 확실 |
| **3** | **PEAK 디지타이즈 검증** | PEAK를 PK-DB 수록 약물에 새로 돌려 사람 큐레이션과 대조 | 물질 81종 (output 300+) | $0 | 도구 검증 | 디지타이저 벤치마크 장르가 이미 포화 |
| **4** | **RAG 치명 오류 독립 재현** | AgenticGenomics의 "RAG가 치명 등급 오류를 늘린다"만 떼어 재현 | 사례 110개 × 모델 | **$27** | 단일 주장 재현 | 기여가 서신 규모 |
| **5** | **모델 세대 교체 검증** | 같은 저장소를 최신 모델 패널로 재실행 | 평가 13,199건 | **$55** | 재현 | "재현했다"의 정의 미해결 (저자 재실행도 0/3,959 동일) |

**셋 중 어느 것도 "발견"이 아니다.** 탐색적 분석, 자원 기술, 도구·주장 재현이다.

## 조건부·보류

| # | 주제 | 막힌 곳 |
|---|---|---|
| 6 | 호출기 불일치가 유전형별 PK 결론을 바꾸는가 | 직접 공격 안 함. 1번과 같은 n 제약을 물려받을 가능성 |
| 7 | CPCA 역가 분류의 분산이 TD50 출처에서 오는가 | CPDB는 열림(HTTP 200), **Lhasa는 상용**. 한쪽만으론 분산 분해 불가 |
| 8 | 이배체 벤치마크(HG002)로 호출기 재평가 | **n=1 시료** |
| 9 | 강건성 삼중 점검 (노출정의·음성대조·E-value) | MIMIC CITI 교육 필요(무료), 중환자의학이 전공 아님 |

## 폐기 (사유 한 줄)

| 주제 | 사유 |
|---|---|
| star allele 벤치마크 (UGT1A1) | 배제 이유(indel 정규화)가 원 논문에 이미 적혀 있음 |
| PBPK 재현성 감사 | PBPK 7,541건 중 코드 공개 **4.1%** |
| NDSRI 기관 간 불일치 | Medicines for Europe 보고서에 차이 표가 이미 있고, 스냅샷이 됨 |
| CPCA 정확도 검증 | 니트로사민 30종 검증 논문이 이미 있음 |
| ICH M7 (Q)SAR 벤치마크 | Derek·Sarah·Leadscope 전부 상용 |
| TDM 엔진 오지정 비교 | mapbayr 대 NONMEM **98% 동일** → 무결과. 오지정 축은 2026 논문이 선점 |
| CLSI/EUCAST 재분류 | GitHub 저장소가 BV-BRC로 이미 수행·투고 |
| HPRC 어셈블리 정답지 | All of Us가 HPRC∩1KGP 40시료로 이미 수행(95% 일치) |
| 표현형 번역표 교체 | CPIC·DPWG가 2020년 공동 합의로 통일 |
| 기저값 보정 인과틀 응용 | 2019 npj Genom Med + 2025 IJE가 이미 답함 |
| FAERS 복제 감사 | 4개 DB 중복 **0.1%** 연구가 이미 존재, 개별 논문이 JADER 자체 검증 |
| PBPK 외부검증 (PK-DB×OSP) | 순환 — OSP 모델이 PK-DB가 큐레이션하는 문헌으로 개발됨 |
| 사전등록 강건성 감사 | 조합이 아니라 방법. 생존 질문에 씌우는 포장 |

## 1번을 하려면 다음에 할 일

**13개 연구를 직접 열어 기질·용량·측정값이 비교 가능한지 센다.**
비교 가능한 것이 5개 아래면 1번도 폐기한다. 데이터는
[resources/lit-sweep/round2/pkdb_genotype_rows.tsv](resources/lit-sweep/round2/pkdb_genotype_rows.tsv)에 있다.

## 쓸 수 있는 자원 (실측)

- 열림: Europe PMC(전문 XML), PubMed/PMC, Crossref, bioRxiv·medRxiv API, **PK-DB**, openFDA(FAERS 포함), CPIC·ClinPGx, gnomAD, ChEMBL, KEGG, BV-BRC, MSigDB, Zenodo, OSP 저장소
- 키 필요: **PharmVar**(신규 제한), OpenAlex, Semantic Scholar, clue.io, Scopus
- 폐지: **GWAS Catalog REST API**
- 막힘: bioRxiv 전문, Wiley, Springer (전부 403/303)
- 심사: MIMIC-IV·eICU(무료+CITI), All of Us, UK Biobank, KoGES, HIRA(유료)

전체: [resources/lit-sweep/round1/db_access_2026-12-05.md](resources/lit-sweep/round1/db_access_2026-12-05.md)
