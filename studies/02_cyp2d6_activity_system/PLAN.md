# 주제 02. CYP2D6 활성체계 심판 — 실행 계획

토대 논문과 배경: [../../topics/01_cyp2d6_activity_system.md](../../topics/01_cyp2d6_activity_system.md)
브랜치: `study/cyp2d6-activity` · 비용: $0 · 조건 통과 6/8 (③⑦ 실패)

## 질문

PK-DB에서 CYP2D6 디플로타입과 실측 노출이 함께 있는 연구에서,
CPIC 범주형 활성값(AV)과 CEPAM 연속 활성백분율(APA)로 계산한 표현형이 관찰 노출과 얼마나 맞는가.

## 세션 분할

각 세션은 한 번에 끝나는 단위다. 세션이 끝나면 커밋하고 [RESUME.md](RESUME.md)의 진행 표를 갱신한다.

---

### S1. 생사 판정 — 13개 연구의 비교 가능성 (반나절)

**목표.** 같은 기질·같은 지표로 묶이는 연구가 몇 개인지 센다.

입력: [pkdb_genotype_rows.tsv](../../resources/lit-sweep/round2/pkdb_genotype_rows.tsv)의 `cyp2d6 genotype` 행 85개 / 연구 13개

할 일:
1. 13개 `study_sid`를 추출한다
2. 각 연구를 PK-DB API로 조회해 **기질 약물, 용량, 투여경로, 측정 지표**를 뽑는다
   - `https://pk-db.com/api/v1/studies/?format=json&page_size=1&page=N` 로 study 단위 조회
   - ※ **`pkdata/outputs`는 모든 필터에서 count=0이다** (2026-12-06 실측). CONTEXT.md 참조.
     기질·용량은 `studies/<sid>/`의 `substances`와 `pkdata/interventions`에서 받는다
3. `work/results/s1_13studies.tsv`에 정리: study_sid, 기질, 용량, 지표, 군 수, 디플로타입 목록
4. 같은 기질로 묶이는 연구 수를 센다

**완료 기준.** 13개 전부의 기질·지표가 표에 채워졌다.

**죽는 조건.** 같은 기질로 묶이는 연구가 **5개 미만**이면 이 주제를 폐기하고
[../../research-topics.md](../../research-topics.md)에 사유를 적는다.

5. **추가 과제:** `resources/pkdb-dump/` zip의 `frontend/` 코드에서 웹 UI가 outputs를 받는
   실제 API 호출을 찾는다. **S4의 전제이므로 S1에서 미리 진단한다.**
   찾으면 `work/results/s1_outputs_route.md`에 문법과 예시 응답을 적는다

**산출물.** `work/results/s1_13studies.tsv` · `work/results/s1_verdict.md` (판정 한 줄 + 근거)
· `work/results/s1_outputs_route.md`

---

### S2. 활성표 디지털화 (반나절)

**목표.** 두 활성체계를 기계 판독 표로 만든다.

할 일:
1. CEPAM APA 표를 TSV로 옮긴다. 출처: Klima et al. 2026, PMC13755603
   - Europe PMC 전문으로 받는다: `https://www.ebi.ac.uk/europepmc/webservices/rest/PMC13755603/fullTextXML`
   - 열: allele, n, freq_pct, apa, apa_ci_low, apa_ci_high, apa_bc, apa_bc_ci_low, apa_bc_ci_high, rse
   - 이미 확인된 값(검증용): *9 52.1 [44.2–60.9] / *10 23.2 [18.8–28.2] / *41 16.2 [13.0–19.4] / *17 29.4 / *29 29.1 / *7 16.2 / *3·*4·*5·*6 = 0
2. CPIC AV 표를 받는다. 출처: `pharmgkb.org/page/cyp2d6RefMaterials` 또는 CPIC API
3. 두 표를 대립유전자 키로 합친다. **한쪽에만 있는 대립유전자를 따로 표시한다**
4. **복제수 처리 규칙을 명시적으로 코드에 쓴다**: AV는 복제당 ×2, APA는 **첫 복제의 68%**

**완료 기준.** `work/data/activity_tables.tsv`가 두 체계의 값을 나란히 담고, 위 검증값과 일치한다.

**산출물.** `work/data/activity_tables.tsv` · `work/scripts/build_tables.py`

---

### S3. 두 체계 적용과 재분류율 (하루)

**목표.** S1에서 살아남은 연구의 디플로타입에 두 체계를 적용한다.

할 일:
1. 디플로타입 문자열을 파싱한다 (`*1/*10`, `*10/*10`, `*1xN` 등). **파싱 실패를 버리지 말고 센다**
2. 각 군에 AV 합과 APA 합(또는 평균)을 계산한다
3. CPIC 표현형 범주(PM/IM/NM/UM)로 변환한다. 기준: 합의안 초고속 >2.25
4. APA 쪽은 **범주 변환 규칙이 없다.** 그래서 두 가지로 보고한다:
   - (a) 연속값 그대로
   - (b) AV 범주 경계를 백분율로 환산해 적용 — **환산 규칙을 먼저 문서에 고정한다**
5. 두 체계가 다른 범주를 주는 군의 비율을 센다

**완료 기준.** 군별 AV·APA·범주가 한 표에 있고, 파싱 실패 수가 보고됐다.

**산출물.** `work/results/s3_assignments.tsv` · `work/results/s3_reclassification.md`

---

### S4. 실측 노출 대조 (이틀)

**목표.** 활성(AV·APA)과 관찰 노출의 관계를 비교한다.

할 일:
1. 각 군의 노출을 PK-DB에서 받는다. `pkdata/outputs`를 study 단위로 조회
2. **기질별로 분리한다.** 통합 추정은 하지 않는다 (기질 의존성이 Caudle 2020의 명시된 한계)
3. 지표: 활성과 노출의 순위상관(Spearman), 그리고 설명분산
4. 군 수가 적으므로 **점 추정에 CI를 반드시 붙인다.** 유의성 검정은 하지 않는다
5. 그림: 기질별로 활성(x) 대 노출(y), AV와 APA를 두 패널로

**완료 기준.** 기질별 비교 표와 그림이 있고, n이 각 패널에 표시됐다.

**산출물.** `work/results/s4_exposure.tsv` · `work/results/figs/` · `work/results/s4_findings.md`

---

### S5. 인구집단 축 (하루)

**목표.** AV→APA 전환 시 재분류율이 집단별로 다른지 계산한다.

할 일:
1. Gaedigk 2017 (PMC5292679) 또는 CPIC 표현형 빈도표에서 집단별 대립유전자 빈도를 받는다
2. 집단별로 **가상 디플로타입 분포**를 만든다 (빈도 곱, Hardy-Weinberg 가정 명시)
3. 두 체계로 표현형을 할당하고 재분류율을 집단별로 계산한다
4. ***10과 *17의 기여를 분리한다.** 주의: *10은 두 체계가 거의 일치(23.2% 대 0.25).
   차이는 ***41(16.2% 대 0.25)**과 ***9(52% 대 0.25)**에서 온다
5. 한계를 명시한다: 개인수준 데이터가 아니라 빈도 기반 추정이다

**완료 기준.** 집단별 재분류율 표와, 대립유전자별 기여 분해가 있다.

**산출물.** `work/results/s5_population.tsv` · `work/results/s5_findings.md`

---

### S6. 쓰기 (이틀)

할 일:
1. **n=13의 한계를 결론이 아니라 설계 절에 쓴다**
2. Gaedigk 2008이 미뤄둔 "다른 기질과 추가 인종집단에서의 전향적 평가"를 서론의 축으로 쓴다
3. 결과가 "차이 없음"이어도 보고한다
4. 데이터·코드를 Zenodo에 올린다

**산출물.** `work/results/draft.md`

---

## 쓸 자원

| 자원 | 위치·주소 |
|---|---|
| PK-DB 유전형 전량 | [pkdb_genotype_rows.tsv](../../resources/lit-sweep/round2/pkdb_genotype_rows.tsv) |
| PK-DB 물질 통계 | [pkdb_substances_2026-12-05.tsv](../../resources/lit-sweep/combos/pkdb_substances_2026-12-05.tsv) |
| PK-DB API | `https://pk-db.com/api/v1/` (키 불필요) |
| CEPAM 논문 전문 | `https://www.ebi.ac.uk/europepmc/webservices/rest/PMC13755603/fullTextXML` |
| CPIC·ClinPGx API | `https://api.cpicpgx.org/v1/` · `https://api.clinpgx.org/v1/` (키 불필요) |
| 접근성 실측표 | [db_access_2026-12-05.md](../../resources/lit-sweep/round1/db_access_2026-12-05.md) |

**주의:** PharmVar API는 2026-12 기준 키를 요구한다(HTTP 401). 대립유전자 정의가 필요하면 CPIC·ClinPGx로 대체한다.

## 미해결

- PK-DB `pkdata/outputs`를 study 단위로 꺼내는 쿼리 문법 [모름] ← S1에서 확인
- 13개 연구가 같은 기질을 쓰는지 [모름] ← S1이 답한다
- APA의 범주 변환 규칙 [모름] ← 없으므로 S3에서 직접 정한다
