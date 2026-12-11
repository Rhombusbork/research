# 교차 감사 — 답지감사의 도구를 연구 02의 유전자에 돌린 결과

2026-12-11. 두 연구(`studies/02_cyp2d6_activity_system`, `studies/00_debates/.../2026-12-11_mave-vep-benchmark`)를
대조하다가, 한쪽의 측정 도구가 다른 쪽의 전제를 검사할 수 있음을 발견해 실행했다.

## 스크립트와 실행 명령

```bash
cd /home/neojun6007/research
.venv/bin/python studies/02_cyp2d6_activity_system/work/scripts/cyp2d6_findings_audit.py
.venv/bin/python studies/02_cyp2d6_activity_system/work/scripts/circularity_check.py
```
출력: `cyp2d6_findings_audit_out.txt`, `circularity_out.txt`.

위 두 스크립트의 데이터 출처는 CPIC 공개 REST API(`api.cpicpgx.org/v1/allele`)와 NCBI E-utilities, 둘 다 인증 불필요.

§2 재측정(같은 날 추가). 워크트리 분리 뒤라 **워크트리 루트**에서 실행한다(출력 경로가 상대경로):
```bash
cd /home/neojun6007/research/.worktrees/cyp2d6-activity-system
/home/neojun6007/research/.venv/bin/python studies/02_cyp2d6_activity_system/work/scripts/circularity_pmid_exact.py \
  > studies/02_cyp2d6_activity_system/work/results/2026-12-11_cross_audit/circularity_pmid_exact_out.txt
```
출력: `circularity_pmid_exact_out.txt`, PK-DB 원 메타데이터 `pkdb_study_meta.json`.
데이터 출처는 PK-DB `/api/v1/studies/?name=`(`reference.pmid`)와 CPIC REST API. E-utilities는 쓰지 않는다.

## 1. CPIC CYP2D6 활성값 97개는 무엇으로 매겨졌는가

연구 02는 CPIC 활성값을 "전문가 합의"로만 기술하고 그 합의의 근거는 세지 않았다. 세어 보면:

| 항목 | CYP2D6 (이번 측정) | 비교: 답지감사의 5개 유전자 |
|---|---|---|
| 활성값 보유 = 등급 확정 | 97 / 208 | CYP2C9 36 · G6PD 181 |
| `strength` = Limited | **68 (70%)** | CYP2C9 77% · G6PD 97% · TPMT 65% |
| `findings` 공백 | 11 / 97 | 0 |
| **in vitro 전용** | **16 (16%)** | **CYP2C9 50%**(수동 확정) · TPMT 42% |
| **변이효과 예측기 인용** | **2 (2%)** | **TPMT 100% · NUDT15 100%** |
| `findings` 길이 중위 | **531자** | **G6PD 77자** |
| 인용 PMID 종류 | **95** | G6PD는 1편(PMID 22293322)이 131개를 덮음 |

예측기 인용 2건(`*143`·`*129`)은 *"premature stop codon **predicted** to yield truncated protein"*이라
변이효과 예측기 투표가 아니다. 문자열 매칭의 위양성이다. **실질 0%로 본다** [추론].

**판정.** 답지감사가 찾은 세 결함 중 CYP2D6은 둘을 면한다 — 예측기 오염(TPMT·NUDT15)과
단일 문헌 전재(G6PD). 남는 것은 `strength` Limited 70% 하나다.
근거 다양성(PMID 95종)과 서술 분량(531자)은 다섯 유전자 중 가장 크다.

가장 많이 인용된 세 문헌은 전부 **재조합 효소 in vitro 특성분석**이다:
PMID 24647041(35개, N-데스메틸타목시펜 4-수산화, 49종), 30366777(33개, 프리마퀸 5-수산화, 50종),
18784265(17개, 17종).

## 2. 연구 02의 "순환논리 배제"(해설판 §8.4)를 반대편에서 재검

연구 02는 **도전자(CEPAM)** 쪽만 검사했다 — 타목시펜에서 도출됐고 PK-DB에 타목시펜이 없으므로
순환이 없다. **현직(CPIC)** 쪽은 검사하지 않았다.

PK-DB CYP2D6 유전형 행에 등장하는 대립유전자 16종 중 12종이 CPIC에 매칭된다
(`*1x`·`*2x`·`*1xN`·`*2xN` 4종은 복제수 표기라 미매칭).
그 12종의 `findings` 본문을 보면:

| 대립유전자 | av | strength | findings가 인용한 기질 |
|---|---|---|---|
| `*35` | 1.0 | Moderate | **덱스트로메토르판** (PMID 9241659, 21833166, 12766015) |
| `*29` | 0.5 | Moderate | **덱스트로메토르판·메토프롤롤** (PMID 11823760), 데브리소퀸(11470994). 같은 논문의 코데인 결과는 "표본이 작아" 전문가가 **기각** |
| `*9` | 0.25 | Moderate | 데브리소퀸 |
| `*5`, `*3` | 0.0 | Definitive/Limited | 스파르테인 |

**덱스트로메토르판·메토프롤롤은 PK-DB가 연구 02에 공급하는 기질이다**
(해설판 §8.3: 덱스트로메토르판 7연구 / 메토프롤롤 3 / 코데인 3). 코데인은 `*29`의 기각된 반대 증거에만 나온다
[근거: `circularity_pmid_exact_out.txt`의 findings 원문].

같은 **논문**인지는 확정하지 못했다. PK-DB 연구 13편의 이름(`Gaedigk2013` 등)을 PubMed로
PMID 해소했더니 교집합이 1건(PMID 23394389) 나왔으나, 확인해 보니 제1저자가 Montané Jaime이고
Gaedigk는 공저자인 **매칭 위양성**이었다. 더구나 그 논문이 근거인 대립유전자는 `*100`·`*101`로
PK-DB 집합에 없다. **저자명+연도 해소는 신뢰할 수 없다** → 교집합 **[모름]**.

**재측정 (남은 작업 #1, 완료).** PK-DB `/studies/` 메타데이터의 `reference.pmid`에서 13편 전부의
PMID를 직접 받았다(13/13, 추정 없음). CPIC citations와의 교집합은 두 분모 모두 **0건**이다
[근거: `circularity_pmid_exact_out.txt`].

| CPIC 분모 | 행 | 고유 PMID | PK-DB 13편과 교집합 |
|---|---|---|---|
| 활성값 보유 (= §1의 97개, 연구 02가 쓰는 집합) | 97 | 95 | 0 |
| 대립유전자 전체 | 208 | 99 | 0 |

위양성이던 Gaedigk2013의 실제 PMID는 24151800이다.
→ **직접 인용 수준의 순환은 없다.** 13편 중 어느 것도 CPIC 활성값이 직접 인용한 근거 문헌이 아니다.
간접 인용(CPIC가 인용한 논문이 PK-DB 13편을 인용하는 경우)은 세지 않았다 [모름] — 남은 작업 #4.

**정정 (반영함).** 해설판 §8.4의 "순환논리가 없다"는 도전자에 대해서만 참이었다.
현직에 대해서는 "직접 인용한 논문은 겹치지 않으나, `*35`(덱스트로메토르판)·`*29`(덱스트로메토르판·메토프롤롤)는
**같은 기질·같은 측정 종류**의 증거로 매겨졌다"가 현재 근거가 지지하는 서술이다 [근거: 위 두 표].
PK-DB에서 두 대립유전자가 나오는 연구는 Dorado2017 한 편이다(검토 과정에서 확인).

## 3. 남은 작업

| # | 할 일 | 이것이 바꾸는 것 |
|---|---|---|
| ~~1~~ | ~~PK-DB 13편 PMID 직접 수집, 교집합 재측정~~ | **완료: 0건**(직접 인용 수준) |
| 2 | CYP2D6 97개 `findings`를 수동 판독(CYP2C9 26개와 같은 방식) | in vitro 전용 16%의 검증 |
| 3 | 답지감사 축 A에 CYP2D6을 여섯 번째 유전자로 편입 | 감사에 **결함 없는 대조군**이 생긴다 |
| 4 | CPIC 인용 논문의 참고문헌(PubMed elink `pubmed_pubmed_refs`)에서 PK-DB 13편을 세기 | 간접 인용 수준 순환 [모름] 해소. 참고문헌 목록이 PubMed에 없는 논문이 있어 하한값만 나온다 |
| 5 | S4에서 `*35`·`*29` 보유 군(Dorado2017)을 빼고 재분석 | 기질 수준 겹침이 CPIC에 유리한 편향을 만드는지 |
