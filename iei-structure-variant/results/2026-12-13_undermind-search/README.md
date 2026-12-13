# 2026-12-13 · 0단계 공백 검증: Undermind 의미 기반 검색 (마지막 한 칸)

사용자가 Undermind 계정을 연결했고(OAuth, 사용자 범위 MCP), Claude가 직접 `launch_deep_search`를 돌렸다.
워크스페이스: https://app.undermind.ai/projects/3a46f9db-7a1b-48b0-92d0-0917cffeb2af

| 검색 | 상태 | 찾은 문헌 |
|---|---|---|
| ③ 영역·노출도를 맞춘 배경 대비 결합면 농축 | 완료 | 44건 |
| ① IEI 패널 전체 구조 매핑 | 완료 | 29건 |
| ② 면역 유전자 GOF 대 LOF 구조 위치 | 완료 | 102건 |

---

## ③ 판정: **H1의 비교는 선행연구에 없다** — 다만 결과를 흔드는 선행연구가 하나 나왔다

Undermind 보고서 결론(인용): *"I could not identify a study among these papers that jointly compares
interface and non-interface residues within the same resolved protein region while matching or stratifying
on relative solvent accessibility (RSA)."*

### 기존에 보고된 결합면 OR — 전부 **맞추지 않은 배경**이다

| 연구 | 보고된 결합면 OR | 배경 |
|---|---|---|
| Livesey & Marsh 2021, *PLoS Comput Biol*, doi:10.1371/journal.pcbi.1009858 | **결합면 1.61** (표면 0.31, 내부 1.50). 결합면 종류: DNA 3.81, 동종-이종 2.26, 리간드 1.43, 동종-동형 1.25, 이종 1.12, RNA 0.45. 결합면 내부: support 2.00, core 1.74, **rim 0.61** | ClinVar P/LP 대 gnomAD. OR = (질환 부분집합/질환 나머지)/(양성 부분집합/양성 나머지), Fisher. **"나머지"는 같은 단백질이나 같은 영역이 아니다.** RSA는 잔기를 분류하는 데만 쓰고 보정에 쓰지 않는다 |
| Gao 2015, *Structure*, doi:10.1016/j.str.2015.03.028 | **1.23** (p = 1.3 × 10⁻³), 약 3 Å 근방 최대 1.75 | 질환 대 중성 변이. 공통 단백질 부분집합에서도 비슷하나 영역·RSA 보정 없음 |
| Wong 2020, *Biomolecules*, doi:10.3390/biom10081097 | interface core 2.3–3.0 | **전장 단백질의 모든 잔기**(구조 미포함 위치까지) |
| David 2012, *Hum Mutat*, doi:10.1002/humu.21656 | (효과 크기 없음) | 코어를 **거칠게 제외**한 뒤 결합면 대 비결합면 표면 — 노출도 보정에 가장 가깝지만 거칠다 |
| Laddach 2021, *PLoS Biol*, doi:10.1371/journal.pbio.3001207 | (ZoomVar 영역별 농축) | 단백질·도메인·구조 영역의 **잔기 수 기대값**. 영역을 인식하지만 노출도는 맞추지 않는다 |

**우리 H1의 1.391 [1.223–1.582]은 Gao의 1.23과 Livesey의 1.61 사이에 있고, 그중 유일하게 노출도를 맞춘 값이다.**

주의: Livesey의 1.61은 병원성 대 **gnomAD 양성**이므로, 우리 1차(병원성 대 구조 영역 안 나머지 전부)보다
우리 **사후 대비**(병원성 대 양성만 잔기, 1.835 [1.425–2.363])와 비교 대상이 가깝다. 둘을 나란히 놓을 때 밝혀야 한다.

### 방향을 흔드는 사실 — Gress 2017 (원문 직접 확인)

**Gress, Ramensky & Kalinina 2017** (*Oncogenesis*, doi:10.1038/oncsis.2017.79). 원문 인용:

> "we corrected for this bias by sampling from the sets of common and benign nsSNVs those with the same
> numbers of identified protein templates as in disease-associated data sets. For such sampled sets, the
> proportion of nsSNVs mapped to PPI interfaces is **not significantly different** from that in the 'true'
> disease-associated data sets" (Results, p. 4)
> "our analysis **does not confirm** that disease-associated nsSNVs are specifically targeted to
> protein–protein interaction interfaces." (Discussion, p. 11)

보정의 정체(원문 확인):
- **구조 템플릿 수 맞추기.** 질환 집합과 **같은 수의 단백질 템플릿**을 가진 common·benign 변이를 뽑아
  결합면 비율을 비교한 것이다. 변이 위치의 무작위화가 아니다.
- 별도의 위치 무작위화는 유전자와 유전자별 변이 수를 유지한 채 "at random positions in the nucleotide
  sequence"로 넣은 것이고, **노출도·묻힘은 고정하지 않았다** (Methods, p. 11).
- 보정 후 **효과 크기·p값을 본문에 적지 않았다**(Supplementary Table S3). 암/비암을 나눈 수치도 없다 → 수치 비교 불가 [모름].

**우리 H1과의 관계.** 보정 축이 다르다: Gress는 **단백질당 템플릿 수**(커버리지)를, 우리는 **유전자 × 노출 층화 +
구조 영역 R 제한**을 맞춘다. 그래서 모순이 아니다. 그러나 **Gress가 다룬 축(구조 커버리지 불균형)을 우리는 S6에서
다루지 않았다.** S7의 R3(결합면 근거 항목 2개 이상만 쓸 때 1.408 [1.207–1.643])이 부분적으로만 겹친다.
보고서에서 Gress를 반드시 다루고, 템플릿 수 보정을 민감도로 추가할지 판단해야 한다.

### 함께 확인된 것

- Sivley 2018 (doi:10.1016/j.ajhg.2018.01.017)은 **각 구조 안에서** 변이 위치를 무작위화하는 순열검정을 쓴다.
  배경을 구조 안으로 제한한 선례지만, 공간적 군집 분석이고 결합면 특이 농축이 아니다.
- Iqbal 2020 (*PNAS*, doi:10.1073/pnas.2002660117)은 RSA와 상호작용 주석을 **별개 특징**으로 본다. 조건부가 아니다.
  구조에 매핑된 비율이 병원성 61% 대 집단 33%라고 보고 — 커버리지 불균형의 직접 근거다.
  기능 분류 사이 연관 차이가 최대 46%이고 **defense/immunity 분류를 포함한다** → 우리 H3 이질성과 같은 방향.

---

## ① 판정: **IEI 패널 수준 구조 분석은 없다**

Undermind 보고서 결론(인용): *"none reports a residue-level structural survey of pathogenic missense variants
across roughly 500 IUIS genes, with panel-wide structural-property statistics and enrichment tests against
background residues."*

새로 찾은 근접 선행연구 (2026-12-12 우회 검색에서 못 찾았던 것):

| 연구 | 규모 | 왜 겹치지 않는가 |
|---|---|---|
| **Var3PPred** (Bülbül 2024, *PeerJ*, doi:10.7717/peerj.17297) | 자가염증 **35유전자**, 변이 702개(병원성 572 / 양성 130). AF2 모델 + PyRosetta + 도킹, ASA·안정성·pLDDT 특징 | 가장 구조적인 다유전자 도구이지만 **예측기**이고, 패널 수준 위치 조사나 배경 대비 농축 검정이 없다 |
| **VIPPID** (Fang 2022, *Brief Bioinform*, doi:10.1093/bib/bbac176) | PID **146유전자**, 29개 유전자별 모델. 특징 85개 + 기존 점수 20개 | SNVBox의 예측 접근성·유연성 주석을 쓰는 예측기. 구조 분포·농축 분석 없음 |
| **Ramadoss & Mohan 2011** (doi:10.7763/IJBBB.2011.V1.16) | PID **105유전자**, 변이 4,600여 개 | Pfam **도메인 구간 겹침**이다(평균 56%가 상호작용 도메인 안). 3D 매핑도, 농축 검정도 아니다 |
| **RAPID** (Keerthikumar 2008) | PID **161유전자**, 2,455항목 | 상동모델 뷰어. 접근성·안정성·결합면 측정이나 농축 검정이 없다 |

→ **"IEI × 구조"의 공백은 유지된다.** 단, 보고서에 Var3PPred·VIPPID·RAPID·Ramadoss를 관련 연구로 넣어야 한다.

---

## 결론: 신규성 [모름]이 닫혔다

**H1의 비교(같은 구조 영역 + 노출도 층화)는 검색된 문헌에 없다** [근거: Undermind 깊은검색 2건, 2026-12-13,
문헌 44 + 29건, 위 인용]. 이것으로 0단계 공백 검증의 마지막 칸이 닫혔다.

**그러나 "선행연구가 없다"가 "우리 결론이 옳다"는 뜻은 아니다.** Gress 2017이 다른 축의 보정으로 신호를
없앴다는 사실이 새로 들어왔고, 이것은 S6 민감도로 다루지 않은 축이다 — **구조 템플릿(항목) 수의 불균형.**
S7의 R3(항목 2개 이상만 결합면으로 셀 때 1.408)이 부분적으로만 겹친다. 다음 단계에서 다룰 것으로 남긴다.


---

## ② 판정: **H2의 방향은 이미 수치로 보고돼 있다. 그리고 우리 결합면 정의가 가장 강한 신호를 놓친다**

이것이 이번 검색에서 가장 비싼 발견이다. H2는 탐색적이지만, 보고서에 쓸 때 아래를 반영해야 한다.

### H2의 핵심 주장은 선행연구에 수치가 있다

**Hijikata 2017** (*Sci Rep*, doi:10.1038/s41598-017-08902-1):

| | OR (95% CI) |
|---|---|
| GOF, 단백질–단백질 결합면 | **1.27 (1.04–1.54)** |
| 우성음성(DN), 단백질–단백질 결합면 | **1.45 (1.28–1.67)** |
| GOF, **분자 내 도메인–도메인 결합면** | **2.0 (1.6–2.5)** |

→ 우리 H2(GOF 1.704 [1.029–2.822] 대 LOF 1.332 [0.955–1.859])는 **방향의 재현**이다. 새로움이 아니다.

### 우리 결합면 정의가 GOF의 가장 강한 신호를 구조적으로 놓친다

Hijikata에서 GOF의 가장 강한 농축은 **외부 PPI(1.27)가 아니라 분자 내 도메인–도메인 결합면(2.0)** 이다.
자가억제 접촉이 풀려 활성 상태로 기울어지는 기전과 맞는다.

**우리 `iface_protein`은 "상대 사슬"의 중원자를 요구한다**(설계 S3 규칙). 즉 **같은 사슬 안 도메인 간 접촉은
정의상 비결합면으로 센다.** GOF가 거기 몰린다면 우리는 그것을 배경에 섞어 넣고 있다 — OR을 1 쪽으로 끌어당기는
보수적 오분류다 [추론: Hijikata의 OR 2.0과 우리 정의의 차이에서]. 이것은 설계 7절의 한계 목록에 없던 항목이고,
**보고서의 한계에 추가해야 한다.**

### GOF와 DN을 못 나누는 것이 문제다

**Gerasimavicius 2021** (*Nat Commun*, doi:10.1038/s41467-022-31686-6): 평균 |ΔΔG|가
haploinsufficiency 4.18, 열성 4.02, **DN 2.66, GOF 2.42** kcal/mol. 그런데 **기전 안에서 결합면 농축이 가장
뚜렷한 쪽은 GOF가 아니라 DN이었다.**

→ 설계는 이 논문을 "GOF가 구조적으로 온건하고 기능 부위에 모인다"는 근거로 인용했는데, **결합면 농축은 DN 쪽이
더 강하다**는 점을 함께 적어야 한다. GLOF 표기는 GOF/LOF 둘뿐이라 **우리는 DN을 분리할 수 없다** → H2의 GOF
집합에 DN이 섞여 있을 수 있다 [모름].

### GLOF 표기의 정확도는 수치로 모른다

**GLOF** (doi:10.64898/2026.06.05.729843): 변이 약 112,400개(LOF 약 25,400, GOF 약 3,100), 2,809유전자,
양방향 97유전자. 그러나 **문헌으로 검증한 변이가 13개뿐**이어서 전체 정확도를 추정할 수 없다 [근거: Undermind 전문 요약].
단방향 유전자의 표기는 유전자 단위 기전을 물려받을 수 있다 — S0에서 우리가 이미 관찰한 것(IEI 183유전자 중 양방향 9개)과 같다.

비교: **Bayrak 2021** (doi:10.1016/j.ajhg.2021.10.007)은 HGMD 초록 NLP로 GOF 1,237 / LOF 10,133을 모았고
LOF가 묻힘, GOF가 노출에 농축(보정 p = 5.33 × 10⁻¹⁹)이라고 보고한다. 표기 정확도는 수작업 점검에서 약 90%다.

### 면역 특이 비교는 여전히 없다

- 면역 유전자의 GOF/LOF를 구조로 **집단 수준에서** 비교한 연구는 찾지 못했다 [근거: 보고서].
- 가장 가까운 것은 **Kagawa 2016** (*JACI*, doi:10.1016/j.jaci.2016.09.035): STAT1의 342잔기 알라닌 스캔으로
  LOF 30 / GOF 111 / 중성 201을 측정했고, **GOF 치환이 역평행 이량체 결합면에 있었다.** 단일 유전자 기능 실험이다.
- 보고서 결론: 묻힘·안정성의 전반적 차이는 **재현**이고, 면역 유전자에 한정한 결과는 **새 하위군 발견**이 된다.
  단 GOF 표본이 적으면 추정이 불안정하다고 경고한다 — 우리 GOF 104잔기(PSEN1 제외 46)에 그대로 해당한다.

### 반영할 것 (보고서 작성 시)

1. H2는 Hijikata 2017의 **재현**으로 쓴다. 새로움을 주장하지 않는다.
2. **한계 추가:** 우리 결합면 정의는 분자 내 도메인–도메인 결합면을 제외하고, 그것이 GOF의 더 강한 자리일 수 있다.
3. **한계 추가:** GOF 집합에 DN이 섞여 있을 수 있고 분리할 수 없다.
4. GLOF 표기 정확도가 수치로 알려지지 않았음을 적는다.
5. 관련 연구에 Hijikata 2017, Bayrak 2021, Kagawa 2016, PreMode(doi:10.1038/s41467-025-62318-4)를 넣는다.
