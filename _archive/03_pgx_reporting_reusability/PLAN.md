# 주제 03. PK 문헌의 유전형 보고 재사용성 — 실행 계획

토대 논문과 배경: [../../topics/02_pgx_reporting_reusability.md](../../topics/02_pgx_reporting_reusability.md)
브랜치: `study/pgx-reporting` · 비용: $0 · 조건 통과 6/8

## 질문

큐레이션된 약동학 문헌에서 유전형·표현형 보고의 **형식 분포**는 어떻게 되는가.
그중 몇 %가 (a) 활성 계산 가능, (b) 범주만 있어 불가, (c) 결측으로 명시된 상태인가.
그 비율이 유전자별·연도별·저널별로 다른가.

**이 주제의 강점:** 1차 자료 476행이 **이미 수집돼 있다.**
**이 주제의 약점:** 결론이 "재사용성이 낮다"로 수렴할 것이 거의 확실하다 [추론].

## 세션 분할

---

### S1. 생사 판정 — 큐레이터가 형식을 바꾸는가 (반나절)

**가장 심각한 위험을 먼저 제거한다.** PK-DB 큐레이터가 원 논문의 범주를 디플로타입으로,
또는 그 반대로 변환한다면 **측정 대상이 문헌이 아니라 큐레이터가 된다.**

할 일:
1. PK-DB 큐레이션 문서를 찾는다 (`pk-db.com` 문서, GitHub 저장소, Grzegorzewski 2021 NAR 본문의 Methods)
   - 전문: `https://www.ebi.ac.uk/europepmc/webservices/rest/PMC7779054/fullTextXML`
2. **검증 표본 10건**을 고른다: 디플로타입이 있는 연구 5건 + 범주만 있는 연구 5건
3. 각 원 논문(PMID)의 초록·본문에서 유전형 보고 방식을 직접 확인한다.
   오픈액세스가 아니면 초록만으로 판단하고 그 사실을 기록한다
4. PK-DB 기록과 원 논문 기록이 **일치하는지** 표로 비교한다

**완료 기준.** 10건의 대조표가 있고, 불일치 건수가 보고됐다.

**죽는 조건.** 10건 중 **3건 이상**에서 PK-DB가 원 논문과 다른 형식으로 기록했으면
주제를 "큐레이션 충실도 평가"로 바꾸거나 폐기한다.

**산출물.** `work/results/s1_curation_fidelity.tsv` · `work/results/s1_verdict.md`

---

### S2. 분류 체계 확정 (반나절)

**결과를 보기 전에 규칙을 고정한다.**

할 일:
1. 476행을 세 등급으로 분류하는 규칙을 문서로 쓴다
   - **(a) 활성 계산 가능**: star allele 디플로타입이 명시 (`*1/*10` 등)
   - **(b) 범주만**: em/pm/um/im, metabolic phenotype 등
   - **(c) 결측 명시**: `*-not-reported` 계열
   - **(d) 기타**: variant 수준, 분류 불가
2. 경계 사례 처리를 미리 정한다: `wildtype gene`, `gene duplication` 은 어디로 가는가
3. `*-not-reported` 어휘가 실제로 쓰인 행을 센다. **현재 집계에 안 잡혔으므로 0일 가능성**
4. 규칙을 `work/scripts/classify.py`에 코드로 박고, 손으로 바꾸지 않는다

**완료 기준.** 분류 규칙 문서와 코드가 있고, 476행 전부에 등급이 붙었다.

**산출물.** `work/results/s2_classification_rules.md` · `work/data/classified_rows.tsv`

---

### S3. 분모 확정 (하루)

**분자만 세면 의미가 없다.** 유전형이 없는 연구까지 포함한 분모가 필요하다.

할 일:
1. PK-DB 전체 **803 studies** 중 유전형이 있는 것이 85개 → **10.6%**. 이 수치를 확정한다
2. **기질-유전자 매핑**을 만든다. CPIC 가이드라인에서 유전자-약물 쌍을 받는다
   - `https://api.cpicpgx.org/v1/` (키 불필요)
3. 핵심 수치를 계산한다: **CYP2D6 기질 연구 중 몇 %가 CYP2D6 유전형을 보고했는가**
   - 같은 계산을 CYP2C19·CYP2C9·SLCO1B1에 대해 반복
4. 물질 통계([pkdb_substances_2026-12-05.tsv](../../resources/lit-sweep/combos/pkdb_substances_2026-12-05.tsv))로
   각 기질의 연구 수를 센다

**완료 기준.** 유전자별 (보고한 연구 / 해당 기질 연구) 비율 표가 있다.

**산출물.** `work/data/substrate_gene_map.tsv` · `work/results/s3_denominators.tsv`

---

### S4. 층별 분석 (하루)

할 일:
1. **연도별**: 보고 형식이 개선되고 있는가. PK-DB의 reference 날짜를 쓴다
2. **저널별**: 특정 저널에서 디플로타입 보고율이 높은가
3. **유전자별**: CYP2D6은 범주가 디플로타입의 2.4배(137대85행, 31대13연구)인데 다른 유전자도 그런가
4. 각 층에 n을 붙인다. **층이 얇으면 비율을 쓰지 않고 분수를 그대로 쓴다**

**완료 기준.** 세 층별 표가 있고 모든 셀에 분자/분모가 표시됐다.

**산출물.** `work/results/s4_strata.tsv` · `work/results/figs/`

---

### S5. 선례와 나란히 놓기 (반나절)

**이 주제의 설득력은 PBPK 선례와 같은 형식으로 보고할 때 생긴다.**

할 일:
1. Thompson et al. (via Brief Bioinform 2024, PMC11533111)의 수치를 인용 틀로 쓴다:
   PBPK 모델 7,541건 중 **전체 방정식 31%**, **코드 공개 4.1%(68건)**
2. 한 표에 넣는다: "모델은 코드가 없고(4.1%), 데이터는 유전형이 범주다(?%)"
3. Silva et al. 2022 (PMC10293961)의 재현 실패 사례를 **왜 형식이 중요한가**의 근거로 인용
   (부프레노르핀 모델 재현 실패, 정맥 청소율을 보고값의 70%로 예측)

**완료 기준.** 선례와 이 연구의 수치가 같은 형식으로 한 표에 있다.

**산출물.** `work/results/s5_comparison.md`

---

### S6. 산출물 공개 (하루)

**이 주제의 실질적 기여는 논문이 아니라 분류된 데이터셋이다** [추론].

할 일:
1. 분류된 476행을 정리해 Zenodo에 올린다. 라이선스 CC BY 또는 CC0
2. 수집 스크립트를 함께 올린다 ([pkdb_count.py](../../resources/lit-sweep/scripts/pkdb_count.py) 포함)
3. **보고 체크리스트**를 제안한다: 약동학 논문이 유전형을 어떻게 적어야 재사용 가능한가
4. 짧은 데이터 노트 형식으로 쓴다. 가설 검정 논문으로 포장하지 않는다

**산출물.** `work/results/dataset/` · `work/results/checklist.md` · `work/results/draft.md`

---

## 쓸 자원

| 자원 | 위치·주소 |
|---|---|
| **유전형 전량 476행 (1차 자료)** | [pkdb_genotype_rows.tsv](../../resources/lit-sweep/round2/pkdb_genotype_rows.tsv) |
| 수집 스크립트 | [pkdb_count.py](../../resources/lit-sweep/scripts/pkdb_count.py) |
| PK-DB 물질 통계 800종 | [pkdb_substances_2026-12-05.tsv](../../resources/lit-sweep/combos/pkdb_substances_2026-12-05.tsv) |
| PK-DB API | `https://pk-db.com/api/v1/` |
| PK-DB 논문 전문 | `https://www.ebi.ac.uk/europepmc/webservices/rest/PMC7779054/fullTextXML` |
| CPIC API (유전자-약물 쌍) | `https://api.cpicpgx.org/v1/` |

## 이미 확정된 수치 (다시 세지 않는다)

- `pkdata/groups` 평면 행 **20,727개** 전량 집계 완료
- 유전형·표현형 **476행 / 고유 연구 85개 / group_count 합 11,059명**
- cyp2d6 phenotype 137행·31연구 · cyp2d6 genotype 85행·13연구 · SLCO1B1 61행·11연구 ·
  cyp2c9 50행·14연구 · cyp2c19 genotype 12행·5연구 / phenotype 16행·7연구
- PK-DB 전체: studies 803 · groups 2,418 · individuals 17,242 · 물질 800종 · output 132,170

## 미해결

- **PK-DB 큐레이터가 보고 형식을 변환하는가** [모름] ← S1이 답한다. 이 주제의 생사
- `*-not-reported` 어휘의 실제 사용률 [모름]
- PK-DB reference에 저널명·연도가 들어 있는지 [모름] ← S4의 전제
