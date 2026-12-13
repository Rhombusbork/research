# 2026-12-13 · 0단계 공백 검증: Undermind 의미 기반 검색 (마지막 한 칸)

사용자가 Undermind 계정을 연결했고(OAuth, 사용자 범위 MCP), Claude가 직접 `launch_deep_search`를 돌렸다.
워크스페이스: https://app.undermind.ai/projects/3a46f9db-7a1b-48b0-92d0-0917cffeb2af

| 검색 | 상태 | 찾은 문헌 |
|---|---|---|
| ③ 영역·노출도를 맞춘 배경 대비 결합면 농축 | 완료 | 44건 |
| ① IEI 패널 전체 구조 매핑 | 완료 | 29건 |
| ② 면역 유전자 GOF 대 LOF 구조 위치 | 진행 중(2026-12-13 기준) | 102건 |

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
- Iqbal 2020 (*PNAS*, cite key `Iqb20`)은 RSA와 상호작용 주석을 **별개 특징**으로 본다. 조건부가 아니다.
  구조에 매핑된 비율이 병원성 61% 대 집단 33%라고 보고 — 커버리지 불균형의 직접 근거다
  [근거: Undermind 전문 요약. DOI는 확인하지 않았다].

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
