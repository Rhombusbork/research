# 면역 선천오류 유전자의 병원성 미스센스 잔기는 같은 구조 영역·같은 노출도 배경에 비해서도 결합면에 농축된다

원고 초안 v0.1 · 2026-12-15 · 형식: 짧은 보고(brief report)
저자·소속: 미정(지도 연구자 확보 뒤 정한다) · 투고처: 미정 · 영문화: 투고처를 정한 뒤 한다

> 이 초안의 수치는 모두 저장소 결과 폴더에서 옮겼다. 각 수치의 출처 파일은 맨 끝 "수치 출처" 표에 있다.
> 대괄호 숫자는 참고문헌 번호다. 참고문헌은 2026-12-15 Crossref에서 저자·연도·권·쪽을 대조했다.

---

## 초록

**배경.** 단백질 결합면에 병원성 미스센스 변이가 많다는 보고는 여럿 있다 [1–3]. 그러나 기존 비교의 배경은 구조가 없는 부위까지 포함하거나 용매 노출도를 맞추지 않았다. 결합면 잔기는 대부분 표면에 있으므로, 노출도를 맞추지 않은 비교는 "결합면 효과"와 "표면 효과"를 섞는다. 단백질 사이 구조 템플릿 수를 맞추면 농축이 사라졌다는 보고도 있다 [4].

**방법.** IUIS 2024 분류 [5]의 면역 선천오류(IEI) 유전자에서 ClinVar [6] 병원성(P/LP) 미스센스 잔기를 모았다. 분석 범위는 각 유전자의 실험 구조(X선·전자현미경, ≤ 4.0 Å)에 좌표가 있는 잔기로 제한했다. 결합면은 생물학적 조립체 1에서 다른 단백질 사슬이나 핵산과 중원자 거리 4.5 Å 이내인 잔기로 정의했다. 층을 유전자 × 노출도(AlphaFold 단량체 RSA 0.25 기준 [7])로 나누고 Cochran–Mantel–Haenszel 공통 OR을 구했다 [8, 9]. 가설·정의·판정 기준은 자료를 받기 전에 문서로 고정했고, 1차 검정은 한 번만 돌렸다.

**결과.** 367유전자의 145,195잔기(병원성 2,654) 중 결합면 잔기에서 병원성 비율이 더 높았다. 공통 OR은 1.391(95% CI 1.223–1.582, 유전자 군집 부트스트랩 1.158–1.626, CMH p = 4.6 × 10⁻⁷)이었다. 사전에 정한 민감도 분석 다섯 종(접촉 문턱 두 값 포함 여섯 판)에서 모두 CI 하한이 1보다 컸다. 구조 커버리지를 층에 더하자 1.424(1.244–1.631)였고, 실험 구조로 노출도를 다시 계산하자 1.384(1.216–1.574)였다. 효과는 노출 잔기에 몰렸다(노출 층 1.710, 묻힘 층 1.122). 양성만 있는 잔기는 결합면에서 오히려 적었고(0.738), gnomAD 집단 미스센스도 같은 방향이었다(0.869, 0.840–0.899). 효과의 크기는 작았다. 기여 층 안 병원성 비율은 결합면 3.74%, 비결합면 2.77%였고, 부트스트랩 2,000회 중 OR이 ACMG 베이즈 틀의 supporting 한 단계(2.08) [10]에 이른 경우는 없었다. 유전자별 OR은 44유전자 중 27개에서 1보다 컸고 17개에서 작았다.

**결론.** IEI 유전자에서 병원성 미스센스 잔기의 결합면 농축은 구조 영역과 노출도를 맞춘 뒤에도 남는다. 다만 패널 수준의 작은 경향이며, 결합면 위치만으로 변이 하나의 해석 근거를 세울 크기는 아니다.

---

## 1. 서론

미스센스 변이가 단백질 결합면에 몰린다는 관찰은 구조 기반 변이 해석의 출발점 가운데 하나다. 인간 질환 변이 전체를 본 연구는 결합면 농축을 OR 1.23 [2]에서 1.61 [1]까지 보고했다. 그러나 이 값들의 배경에는 두 가지가 섞여 있다. 하나는 위치다. 구조가 풀린 영역은 대개 접힌 도메인이고, 질환 변이는 무질서 영역보다 접힌 도메인에 많다. 다른 하나는 노출도다. 결합면 잔기는 정의상 표면에 있고, 표면 잔기와 내부 잔기는 병원성 비율이 다르다 [1]. Gress 등 [4]은 단백질마다 구조 템플릿 수를 맞춘 대조를 쓰자 결합면 농축이 유의하지 않았다고 보고했다.

우리는 1단계 예비 분석에서 이 문제를 직접 겪었다. RAG1 병원성 잔기 47개 중 45개(95.7%)가 복합체 구조로 해석 가능한 자리에 있었지만, 같은 실험 구조 영역 안의 무작위 잔기도 79.7%가 같은 기준을 채웠다. 배경 대비 이항검정 p = 0.0032는 다중검정 보정 뒤 0.17이 됐다. 그래서 이 연구는 질문을 좁혔다. 같은 유전자의 같은 구조 영역 안에서, 노출도가 같은 잔기끼리 비교해도 병원성 잔기가 결합면에 더 많은가.

IEI는 이 질문을 시험하기에 맞는 유전자 묶음이다. IUIS가 유전자 목록과 기능 범주를 정기적으로 갱신하고 [5], 수용체·신호 복합체·DNA 재조합 효소처럼 결합면이 기능의 중심인 단백질이 많다. IEI 유전자 패널을 구조로 다룬 선행 연구는 예측 도구 [11, 12]나 도메인 구간 수준의 분석이었고, 같은 영역·노출도를 맞춘 결합면 검정은 찾지 못했다(검색 방법은 2.6절).

## 2. 방법

### 2.1 사전 고정

가설(H1), 결합면·구조 영역·노출도의 정의, 통계 방법, 판정표를 ClinVar와 구조 자료를 받기 전에 설계 문서로 고정했다. 1차 검정은 한 번만 돌렸고 결과를 본 뒤 정의를 바꾸지 않았다. 결과를 본 뒤 추가한 분석은 모두 "사후"로 표시했다.

### 2.2 유전자와 변이

IUIS 2024 유전형 분류 [5]에서 HGNC 기호가 확정되고 UniProt 정준 항목이 하나인 465유전자를 썼다. ClinVar `variant_summary.txt.gz`(Last-Modified 2026-12-09, SHA-256 기록)에서 GRCh38 단일 염기 변이 중 단일 유전자 레코드이고 단백질 변화가 미스센스인 것을 골랐다. 참조 아미노산이 UniProt 정준 서열의 해당 위치와 다른 레코드는 버렸다. 레코드를 잔기 단위로 접어, P/LP 레코드가 하나라도 있는 잔기를 병원성 잔기($Y=1$), B/LB 레코드만 있는 잔기를 양성만 잔기(음성 대조)로 정했다.

### 2.3 구조, 결합면, 구조 영역

RCSB PDB에서 IEI UniProt이 들어 있는 항목 7,538개를 조회했고, X선·전자현미경이면서 해상도 ≤ 4.0 Å인 항목만 남겼다. 유전자 엔티티는 UniProt이 정확히 그 유전자 하나이고 길이 ≥ 30 aa인 인간 사슬로 제한했다. 결합 상대는 다른 UniProt 하나로 된 단백질 엔티티(≥ 30 aa) 또는 핵산이다. 조립체 1에서 상대와 결합면이 200 Å² 이상인 항목을 (유전자, 상대) 쌍마다 해상도 순으로 10개까지 골라 3,310항목(376유전자)을 받았다.

결합면 잔기($I=1$)는 조립체 1에서 상대 사슬 중원자와 4.5 Å 이내인 유전자 사슬 잔기다(biotite [13]). 같은 UniProt의 다른 사슬(동종 결합면)은 1차 정의에서 빼고 민감도로 돌렸다. 잔기 번호는 SIFTS [14]로 UniProt에 맞췄다. 구조 영역 $R$은 받은 항목 어디에든 좌표가 있는 잔기다.

### 2.4 노출도

AlphaFold DB [7] 단량체 모델에서 FreeSASA [15]로 상대 용매 접근 면적(RSA)을 구해 0.25 이상을 노출($B=1$)로 정했다. 모델 서열이 UniProt 정준 서열과 95% 미만으로 일치하는 유전자(ERCC6L2, NBEAL2, CHD7)는 결과를 보기 전에 뺐다. 2,700 aa를 넘어 단일 모델이 없는 9유전자도 빠졌다(4.3절). 세 자료(ClinVar 참조 아미노산, 구조 영역, AF 모델)의 아미노산 불일치는 0개였다.

### 2.5 통계

잔기 $r \in R$에 대해 층 $s$ = 유전자 × $B$로 나눈 2×2 표에서 공통 OR을 구했다.

$$\widehat{OR}_{MH} = \frac{\sum_s a_s d_s / n_s}{\sum_s b_s c_s / n_s}$$

$a_s, b_s$는 결합면의 병원성·비병원성 잔기 수, $c_s, d_s$는 비결합면의 같은 수다. 95% CI는 Robins–Breslow–Greenland 방법 [9], 층 이질성은 Breslow–Day 검정으로 보았다. 유전자 안 상관을 반영하려고 유전자를 단위로 2,000회 재표집한 부트스트랩 CI를 함께 보고했다(씨앗 20261213). 사전 판정 기준은 "OR > 1, 95% CI 하한 > 1"이었다. 무작위 절편 로지스틱 모형도 계획했지만 두 판 모두 최적화가 수렴하지 않아 CI를 쓰지 않았고, 점추정(1.393, 1.399)만 CMH와 비교했다.

사전에 정한 민감도 분석은 접촉 문턱 4.0·5.0 Å(S-a), ClinVar 리뷰 별 ≥ 2(S-b), 유전자 하나씩 제외(S-c), 동종 결합면 포함(S-d), IEI 맥락 병원성 레코드만(S-f)이다. IEI 맥락은 레코드의 표현형 OMIM 번호가 그 유전자의 IUIS 행과 같거나, 표현형 이름이 면역 관련 정규식에 맞는 경우로 정했다.

### 2.6 선행 연구 검색

Undermind 깊은검색 3건(2026-12-13)으로 "같은 구조 영역 안에서 노출도를 맞춘 결합면–병원성 비교"와 "IEI 패널 수준 구조 분석"을 찾았다. 검토 문헌은 각각 44건, 29건이었다. 가장 가까운 네 편(Jänes 2024 [16] 등)은 원문을 받아 비교 방식을 확인했다. 같은 비교를 한 연구는 찾지 못했다. 찾지 못했다는 뜻이며 없다는 증명은 아니다.

## 3. 결과

### 3.1 분석 모집단

구조 영역 155,785잔기(376유전자) 중 AF RSA가 있는 145,195잔기(367유전자)가 분석에 들어갔다. 병원성 잔기는 2,654개(231유전자)로, ClinVar에서 모은 병원성 잔기 3,769개의 70.4%다. 결합면 잔기는 노출 비율이 0.740으로 비결합면(0.485)보다 높았다. 노출도로 층화하지 않으면 이 차이가 그대로 교란이 된다.

### 3.2 주 검정

병원성 잔기는 결합면에 농축됐다(표 1, 그림 1). 공통 OR 1.391(95% CI 1.223–1.582, CMH p = 4.6 × 10⁻⁷, 기여 층 282개)이고, 유전자 군집 부트스트랩 CI는 1.158–1.626이었다(OR ≤ 1은 2,000회 중 1회). 신호는 노출 층에서 왔다. 노출 층만 보면 1.710(1.427–2.049), 묻힘 층만 보면 1.122(0.931–1.352)였다.

**표 1.** 주 검정과 사전 민감도 분석. CI는 RBG 95% CI.

| 분석 | OR_MH | 95% CI | 비고 |
|---|---|---|---|
| H1 (층 = 유전자 × 노출도) | 1.391 | 1.223–1.582 | a/b/c/d = 453/11,669/1,652/58,024 |
| S-a 접촉 문턱 4.0 Å | 1.458 | 1.277–1.665 | |
| S-a 접촉 문턱 5.0 Å | 1.357 | 1.197–1.538 | |
| S-b 리뷰 별 ≥ 2 | 1.641 | 1.348–1.997 | |
| S-c 유전자 하나씩 제외 (367회) | 1.363–1.428 | | CI가 1을 포함한 경우 0회 |
| S-d 동종 결합면 포함 | 1.402 | 1.250–1.572 | |
| S-f IEI 맥락 병원성만 | 1.260 | 1.057–1.502 | 가장 약함, p = 0.0098 |

S-b에서 OR이 커진 점은 순환성(ACMG PM1 기준이 결합면 근처 변이의 병원성 판정에 쓰였을 가능성)이 농축을 만들었다는 설명과 반대 방향이다. 다만 별 ≥ 2 판정에도 PM1이 쓰일 수 있어 순환성을 배제하지는 못한다.

### 3.3 교란 후보에 대한 확인 (사후)

구조 커버리지. Gress 등 [4]이 지적한 템플릿 수 차이는 이 자료에도 있었다. 결합면 잔기가 관측된 항목 수의 중앙값은 7개, 비결합면은 5개였다. 유전자마다 잔기별 관측 항목 수를 3분위로 나눠 층에 더하자 OR은 1.424(1.244–1.631)로 커졌다. Breslow–Day p는 8.9 × 10⁻⁶에서 0.074로 올라갔다. 층 사이 이질성의 상당 부분이 잔기별 구조 커버리지 차이였다는 뜻으로 읽는다.

결합면 정의의 잡음. 결합면 잔기의 37.3%는 항목 하나에서만 결합면으로 잡혔다. 두 항목 이상에서 잡힌 잔기만 결합면으로 세도 OR은 1.408(1.207–1.643)이었다.

노출도 추정. AF 단량체 RSA는 복합체 안에서 묻히는 잔기를 노출로 센다. 실험 구조의 사슬 단독 RSA로 노출도를 다시 정해도 H1은 1.384(1.216–1.574)였고, 노출 층에 한정된 효과(노출/묻힘 OR 비)도 1.416(1.092–1.836, 부트스트랩 1.039–1.948)으로 남았다.

분자 내 결합면. Hijikata 등 [17]은 기능 획득 변이가 외부 단백질 결합면보다 같은 사슬 안 도메인–도메인 결합면에 더 몰린다고 보고했다. 우리 정의는 상대 사슬을 요구하므로 이 결합면을 배경에 넣는다. UniProt 도메인 사이 접촉(4,927잔기, 75유전자)을 따로 계산해 배경에서 빼면 H1은 1.413(1.242–1.609), 결합면에 넣으면 1.381(1.233–1.545)이었다. 1차 결합면 밖에서 도메인 결합면 자체의 농축은 1.303(1.052–1.614)이었으나 유전자 부트스트랩 CI(0.870–1.657)가 1을 포함해 사전 기준을 채우지 못했다.

### 3.4 음성 대조와 집단 변이

사전 판정표는 음성 대조(양성만 잔기)의 OR이 1 근처이기를 기대했다. 관측값은 0.738(0.654–0.834)로 반대 방향이었다. 설계가 경계한 편향(결합면에 ClinVar 주석 자체가 몰리는 것)이었다면 음성 대조도 1보다 커야 한다. 실제로 "ClinVar 기록 있음"을 결과 변수로 두면 OR은 0.977(0.893–1.068, p = 0.62)로 중립이었다. 기록이 있는 잔기 안에서 병원성은 결합면 쪽으로, 양성은 반대쪽으로 갈린 셈이다(병원성 대 양성만 OR 1.835, 부트스트랩 1.350–2.447).

양성 잔기가 결합면에서 적은 이유가 구조적 제약인지, 결합면 변이를 양성으로 판정해 제출하는 일이 드문 확인 편향인지는 ClinVar만으로 가릴 수 없다. 그래서 임상 분류와 무관한 gnomAD v4.1 엑솜 미스센스 [18](PASS, 240,553개)를 같은 모집단·같은 층에 놓았다. 집단 미스센스도 결합면에서 적었다. 대립유전자 수 ≥ 1에서 0.869(0.840–0.899, 부트스트랩 0.832–0.908), 빈도 ≥ 10⁻⁵에서 0.879, 빈도 ≥ 10⁻⁴에서 0.784였다. 결합면 잔기가 집단에서 변이를 덜 견딘다는 제약 설명과 맞는다. 염기 수준 돌연변이율과 시퀀싱 커버리지는 따로 보정하지 않았다.

### 3.5 효과 크기와 유전자 간 차이 (사후)

기여 층 282개 안에서 병원성 잔기 비율은 결합면 3.74%, 비결합면 2.77%였고 Mantel–Haenszel 위험차는 0.89%p였다. ACMG/AMP 기준을 베이즈 틀로 옮긴 Tavtigian 등 [10]에서 supporting 한 단계의 오즈는 $O_{PSu} = 2.08$이다. H1의 부트스트랩 2,000회 중 OR이 2.08 이상인 경우는 0회였다. 병원성 대 양성만 비교에서는 19.8%였다.

병원성 잔기가 10개 이상이고 결합면·비결합면 잔기가 모두 있는 44유전자에서 유전자별 OR은 27개가 1보다 컸고 17개가 작았다(중앙값 1.307, 사분위 0.717–2.509). 결합면∧병원성 453잔기 중 48.6%가 상위 10유전자에서 나왔고, 앞선 셋(ACTB 60, PSEN1 41, TP53 37)은 IEI 맥락 병원성 레코드가 거의 없는 유전자다. S-f가 가장 약했던 것과 같은 그림이다.

### 3.6 탐색 분석

기능 방향(GLOF 데이터셋 [19]으로 표기)별로 보면 GOF 1.704(1.029–2.822, 104잔기), LOF 1.332(0.955–1.859)였다. CI가 크게 겹쳐 두 방향의 차이는 말할 수 없다. GOF 결합면 농축은 Hijikata 등 [17]이 이미 보고했으므로 재현으로 본다. IUIS 범주별 OR은 0.818(세포·체액 면역결핍)부터 2.108(보체 결핍)까지 퍼졌다. 범주별 결과는 다중검정 보정을 하지 않았다.

## 4. 고찰

### 4.1 기존 수치와의 관계

기존 보고의 결합면 OR은 Gao 등 1.23 [2], Livesey와 Marsh 1.61 [1]이고, Wong 등은 결합면 중심부에서 2.3–3.0을 보고했다 [3]. 세 연구 모두 배경을 같은 영역·같은 노출도로 맞추지 않았다. 우리 값 1.391은 그 사이에 있다. Livesey와 Marsh의 비교는 병원성 대 gnomAD 변이이므로, 결과 변수가 가까운 것은 우리의 병원성 대 양성만 비교(1.835)다. 노출도를 맞춘 뒤에도 농축이 남는다는 점, 그리고 그 농축이 노출 잔기에 몰린다는 점이 이 연구가 더하는 사실이다.

Gress 등 [4]의 음성 결과와 우리 결과는 보정 축이 다르다. 그들은 단백질 사이 템플릿 수를 맞췄고, 우리는 유전자 안에서 비교하므로 유전자 단위 템플릿 수는 층이 이미 흡수한다. 유전자 안의 커버리지 차이를 추가로 층화해도 OR은 줄지 않았다(1.424). 두 결과는 같은 질문에 대한 다른 보정이라 서로 반박하지 않는다. 다만 그들이 보정 뒤 효과 크기를 숫자로 보고하지 않아 직접 비교는 할 수 없다.

### 4.2 변이 해석에 쓸 수 있는가

쓸 수 없다고 본다. 결합면 위치가 병원성 오즈를 높이는 정도는 ACMG 베이즈 틀의 가장 약한 근거 단계에도 못 미쳤다(부트스트랩 0/2,000). 유전자별 방향도 27 대 17로 갈렸다. 이 결과가 뒷받침하는 문장은 "IEI 패널 수준에서 병원성 잔기가 결합면에 조금 더 많다"까지다. 특정 유전자에서 결합면 위치를 PM1류 근거로 쓰려면 그 유전자에서 따로 보정된 수치가 필요하다. 병원성 대 양성만 비교에서는 supporting 수준을 배제하지 못했으므로(19.8%), 변이 해석에 더 가까운 질문은 이쪽이다. 이 비교는 사후에 세운 것이라 별도 검증이 필요하다.

### 4.3 한계

- 순환성. ClinVar P/LP 판정에 PM1이 쓰였을 수 있다. S-b에서 OR이 커진 것은 반대 방향 증거지만 배제는 아니다.
- 알려지지 않은 결합면. 실험 구조가 없는 복합체의 결합면은 비결합면으로 분류된다. 이 오분류는 OR을 1 쪽으로 끌어당긴다.
- 빠진 유전자. 2,700 aa를 넘어 AF DB 단일 모델이 없는 9유전자(ATM, BRCA2, ERCC6L2, FAT4, KMT2A, KMT2D, LRBA, PRKDC, RANBP2; 구조 영역 10,590잔기)가 빠졌다. 조각 모델로 되살리는 사후 분석(S10)은 현재 KMT2D 한 유전자(527잔기, 병원성 38)만 복원했고, 그 판에서 H1은 1.395(1.228–1.584, 부트스트랩 1.170–1.639)였다. 나머지 8유전자는 자료 서버 접속 문제로 아직 넣지 못했다.
- IEI 특이성. IEI 맥락 레코드만 쓰면 효과가 가장 약하고(1.260), 기여가 큰 유전자 일부는 IEI 밖의 질환 레코드로 결과에 들어왔다. 이 결과는 "IUIS 유전자의 병원성 변이"에 대한 것이지 IEI 표현형 특이적 결론이 아니다.
- 기능 방향 표기. GLOF는 GOF/LOF 두 범주만 있어 우성음성 변이를 분리하지 못한다. Gerasimavicius 등 [20]은 결합면 농축이 우성음성에서 가장 뚜렷하다고 보고했다.
- 확인 모형. 혼합 효과 로지스틱 모형이 수렴하지 않았다. CI는 CMH와 유전자 부트스트랩에 기댄다.

## 5. 결론

IUIS 2024 IEI 유전자 367개에서, 같은 구조 영역 안의 노출도가 같은 잔기와 비교해도 ClinVar 병원성 미스센스 잔기는 단백질·핵산 결합면에 농축됐다(OR 1.391). 이 결과는 접촉 문턱, 리뷰 수준, 단일 유전자 제외, 구조 커버리지, 실험 구조 노출도에서 유지됐다. 효과는 노출 잔기에 몰렸고, 양성 변이와 집단 변이는 같은 결합면에서 적었다. 크기는 변이 하나의 해석을 바꿀 수준이 아니며 유전자마다 방향이 갈렸다.

---

## 자료와 코드

모든 분석은 저장소 `study/iei-structure-variant` 브랜치의 `iei-structure-variant/scripts/`로 다시 돌릴 수 있다(공개 여부 미정). 원자료(ClinVar 일괄 파일, mmCIF, SIFTS, AF 모델)는 용량 때문에 저장소에 넣지 않았고, 받는 주소·날짜·SHA-256을 각 결과 폴더 README에 적었다.

## 그림

**그림 1.** 주 검정, 사전 민감도, 사후 분석, 대조의 공통 OR(로그 눈금). 네모는 RBG 95% CI, 빈 원은 유전자 군집 부트스트랩 95% CI다. 점선은 ACMG supporting 한 단계의 오즈 2.08 [10]. 파일: `results/2026-12-15_manuscript/fig1_forest.png`, 스크립트 `scripts/fig1_forest.py`.

## 수치 출처

| 원고 위치 | 파일 |
|---|---|
| 3.1, 3.2, 표 1, 3.4 음성 대조 | `results/2026-12-13_s5-primary/README.md` |
| 3.3 커버리지·결합면 잡음, 3.4 R1, 3.5 | `results/2026-12-13_s5-primary/s7_close_log.txt`, `s7_review_checks.json` |
| 3.3 실험 구조 RSA | `results/2026-12-13_s8-experimental-rsa/README.md` |
| 3.3 분자 내 결합면 | `results/2026-12-14_s11-intramolecular/README.md` |
| 3.4 gnomAD | `results/2026-12-14_s9-gnomad/README.md` |
| 4.3 빠진 유전자 (S10) | `results/2026-12-14_s10-long-proteins/s10_run_log.txt` |
| 2.6 선행 연구 검색 | `results/2026-12-13_undermind-search/README.md`, `results/2026-12-13_prior-art-fulltext/README.md` |
| 2.3 구조 선택 | `results/2026-12-13_s2-complex-selection/README.md` |

## 참고문헌

1. Livesey BJ, Marsh JA. The properties of human disease mutations at protein interfaces. PLoS Comput Biol. 2022;18(2):e1009858. doi:10.1371/journal.pcbi.1009858
2. Gao M, Zhou H, Skolnick J. Insights into disease-associated mutations in the human proteome through protein structural analysis. Structure. 2015;23(7):1362-1369. doi:10.1016/j.str.2015.03.028
3. Wong ETC, So V, Guron M, et al. Protein–protein interactions mediated by intrinsically disordered protein regions are enriched in missense mutations. Biomolecules. 2020;10(8):1097. doi:10.3390/biom10081097
4. Gress A, Ramensky V, Kalinina OV. Spatial distribution of disease-associated variants in three-dimensional structures of protein complexes. Oncogenesis. 2017;6(9):e380. doi:10.1038/oncsis.2017.79
5. Poli MC, Aksentijevich I, Bousfiha AA, et al. Human inborn errors of immunity: 2024 update on the classification from the International Union of Immunological Societies Expert Committee. J Hum Immun. 2025;1(1):e20250003. doi:10.70962/jhi.20250003
6. Landrum MJ, Lee JM, Benson M, et al. ClinVar: improving access to variant interpretations and supporting evidence. Nucleic Acids Res. 2018;46(D1):D1062-D1067. doi:10.1093/nar/gkx1153
7. Varadi M, Bertoni D, Magana P, et al. AlphaFold Protein Structure Database in 2024: providing structure coverage for over 214 million protein sequences. Nucleic Acids Res. 2024;52(D1):D368-D375. doi:10.1093/nar/gkad1011
8. Mantel N, Haenszel W. Statistical aspects of the analysis of data from retrospective studies of disease. J Natl Cancer Inst. 1959;22(4):719-748. doi:10.1093/jnci/22.4.719
9. Robins J, Breslow N, Greenland S. Estimators of the Mantel-Haenszel variance consistent in both sparse data and large-strata limiting models. Biometrics. 1986;42(2):311-323. doi:10.2307/2531052
10. Tavtigian SV, Greenblatt MS, Harrison SM, et al. Modeling the ACMG/AMP variant classification guidelines as a Bayesian classification framework. Genet Med. 2018;20(9):1054-1060. doi:10.1038/gim.2017.210
11. Fang M, Su Z, Abolhassani H, et al. VIPPID: a gene-specific single nucleotide variant pathogenicity prediction tool for primary immunodeficiency diseases. Brief Bioinform. 2022;23(5):bbac176. doi:10.1093/bib/bbac176
12. Bülbül A, Timucin E, Timuçin AC, et al. Var3PPred: variant prediction based on 3-D structure and sequence analyses of protein-protein interactions on autoinflammatory diseases. PeerJ. 2024;12:e17297. doi:10.7717/peerj.17297
13. Kunzmann P, Hamacher K. Biotite: a unifying open source computational biology framework in Python. BMC Bioinformatics. 2018;19(1):346. doi:10.1186/s12859-018-2367-z
14. Dana JM, Gutmanas A, Tyagi N, et al. SIFTS: updated Structure Integration with Function, Taxonomy and Sequences resource allows 40-fold increase in coverage of structure-based annotations for proteins. Nucleic Acids Res. 2019;47(D1):D482-D489. doi:10.1093/nar/gky1114
15. Mitternacht S. FreeSASA: an open source C library for solvent accessible surface area calculations. F1000Res. 2016;5:189. doi:10.12688/f1000research.7931.1
16. Jänes J, Müller M, Selvaraj S, et al. Predicted mechanistic impacts of human protein missense variants. bioRxiv. 2024. doi:10.1101/2024.05.29.596373 (프리프린트)
17. Hijikata A, Tsuji T, Shionyu M, et al. Decoding disease-causing mechanisms of missense mutations from supramolecular structures. Sci Rep. 2017;7(1):8541. doi:10.1038/s41598-017-08902-1
18. Chen S, Francioli LC, Goodrich JK, et al. A genomic mutational constraint map using variation in 76,156 human genomes. Nature. 2024;625(7993):92-100. doi:10.1038/s41586-023-06045-0
19. Maricato V, Schlesinger D, de Souza Moura PN. GLOF: a large-scale expert-curated benchmark dataset of gain-of-function and loss-of-function missense variants. bioRxiv. 2026. doi:10.64898/2026.06.05.729843 (프리프린트)
20. Gerasimavicius L, Livesey BJ, Marsh JA. Loss-of-function, gain-of-function and dominant-negative mutations have profoundly different effects on protein structure. Nat Commun. 2022;13(1):3895. doi:10.1038/s41467-022-31686-6

참고문헌 확인 메모: 8번의 끝쪽(748)과 9번의 끝쪽(323)은 Crossref에 시작 쪽만 있어 직접 대조하지 못했다. 18번은 gnomAD v3 논문이다. v4.1 자료 자체의 인용 형식은 gnomAD 웹사이트 지침을 투고 전에 확인한다.
