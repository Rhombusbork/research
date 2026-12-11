# MAVE로 변이효과 예측기(VEP)를 검증한다 — 판정문 (2026-12-11)

스킬: [evidence-debate](../../../../../.claude/skills/evidence-debate/SKILL.md)
대상: 사용자의 연구 아이디어 + **Claude 자신의 직전 답변**("데이터는 있음 [근거: 10.1146/annurev-pharmtox-032221-085807]")

## 재현

```bash
cd /home/neojun6007/research
P=.venv/bin/python; S=studies/00_debates/work/scripts/evidence_query.py; R=2026-12-11_mave-vep-benchmark
# 예: 인용 DOI의 실체 확인
$P $S --run $R --claim F1 --role 지지 --url 'https://api.crossref.org/works/10.1146/annurev-pharmtox-032221-085807'
# 예: MaveDB 공개 점수표 직접 세기 (POST)
$P $S --run $R --claim F4 --role 교차 --url 'https://api.mavedb.org/api/v1/score-sets/search' --data '{"text": "SLCO1B1"}'
```

조회 **62건**(1차 34 + 2차 28) 전부 `ledger.tsv`, 원본은 `raw/`. 이번 회차에 `evidence_query.py`에 `--data`(POST) 옵션을 추가했다 — MaveDB 검색 엔드포인트가 POST만 받기 때문이다.

---

## steelman

> 약물유전자의 MAVE(다중화 변이효과 측정)는 임상 관찰과 달리 **예측기 학습 데이터와 순환하지 않는** 독립 측정이다. 공개된 측정이 이미 유전자 8개·변이 2.5만 규모로 있으므로, 이것을 정답지로 삼아 범용 VEP(AlphaMissense·ESM 계열)가 약물유전자에서 얼마나 맞는지를 **$0에, 통제접근 데이터 없이** 측정할 수 있다. 약물유전자는 보존 신호가 약하다는 구조적 이유가 있어 범용 VEP가 체계적으로 틀릴 것이고, 그 실패의 크기와 모양이 결과물이다.

## 쟁점 (하중 있는 명제)

| id | 명제 | 타입 | 하중 |
|---|---|---|---|
| F1 | 약물유전자 8개·약 25,000 변이의 MAVE 측정값이 **존재한다** | F | 높음 (없으면 착수 불가) |
| F4 | (F1의 하위) 그 측정값이 **MaveDB에 예탁돼 내려받을 수 있다** | F | 높음 (F1만으로는 착수 불가) |
| F2 | MAVE로 VEP를 검증하는 일은 약물유전자에서 아직 안 되어 있다 | F | **최고** (거짓이면 결론 소멸) |
| F3 | MAVE는 VEP 검증의 독립 정답지 역할을 한다 | F | 높음 (거짓이면 결과 해석 불가) |
| G1 | (대안) DMS 점수 → CPIC 기능 범주 → 디플로타입 → 용량 권고 번역은 아직 안 됐다 | F | 대안 방향의 전제 |
| G2 | (대안) G6PD MAVE가 공개돼 있고 아직 논문이 없다 | F | 대안 방향의 전제 |

---

## F1 — 데이터 가용성

**판정: F1 지지됨 / F4 약하게 지지됨** — [근거]. 근거 등급: 동료심사 리뷰 + 1차 DB 직접 조회.
단, Claude의 직전 답변이 쓴 형태("데이터는 있음")는 **두 명제를 하나로 뭉갰다** — 측정의 존재(F1)와
내려받을 수 있음(F4)은 다른 명제다. 반대되는 것은 F4를 F1으로 읽은 부분뿐이고, 측정 자체의 존재는
Geck 초록이 보고한다.

유도:
```
자료: Crossref 10.1146/annurev-pharmtox-032221-085807 = Geck et al.,
      Annu Rev Pharmacol Toxicol 62:531-550, 2022-01-06. 초록 원문:
      "multiplexed assays ... performed on nearly 25,000 variants in eight key
       pharmacogenes (ADRB2, CYP2C9, CYP2C19, NUDT15, SLCO1B1, TMPT[sic], VKORC1,
       and the LDLR promoter)"
  ↓ 숫자의 출처는 확인됐다. 그러나 이 문장은 "수행된 실험의 집계"이고,
    "내려받아 쓸 수 있는 점수표"가 아니다 — 둘은 다른 명제다
중간: 재사용 가능성은 MaveDB에 예탁됐는지로 따로 재야 한다
  ↓ 8개 유전자 이름을 MaveDB `/score-sets/search`에 각각 넣어 직접 셈 (2026-12-11)
결론: **MaveDB 텍스트 검색 기준으로** 8개 중 5개만 점수표가 걸린다.
      CYP2C9 13,454 · CYP2C19 8,802 · NUDT15 9,215 · TPMT 4,028 · LDLR promoter 2,176
      = 점수 행 합 37,675.
      ADRB2 · SLCO1B1 · VKORC1 = **numScoreSets 0** (세 건 모두 빈 결과).
      이것은 "측정이 없다"가 아니라 **"이 검색으로는 MaveDB에서 안 걸린다"**까지다 —
      원 논문 보충표·저자 배포 등 다른 경로는 확인하지 않았다(미검색)
```

**수치 오독 점검(5b).** 37,675는 **점수 행의 합이고 고유 변이 수가 아니다.** 같은 변이가
축마다 한 번씩, 거기에 combined·control 세트에 다시 들어간다(예: NUDT15는
activity 3,100 + stability 3,100 + combined 3,015 — 고유 변이는 3,100 수준).
반면 CYP2C19의 synonymous 532행은 비동의 8,149행과 **다른 변이 집합이므로 중복이 아니다**. Geck의 "25,000"도
2022년 시점 집계이므로 지금 수치와 직접 비교하면 안 된다(CYP2C19 VAMP-seq 8,149는 그 뒤에 들어왔다).
**"8개 유전자 25,000 변이"를 분석 규모로 쓰면 과대 보고가 된다.**

반증 조회: MaveDB에 ADRB2·SLCO1B1·VKORC1을 질의 → 0건. 임상적으로 큰 약물유전자
(DPYD·CYP2D6·UGT1A1 등)는 이 저장소가 2026-12-10에 이미 0으로 측정했다.

교차 확인: 다른 DB(MaveDB 1차 자료) → **어긋남**(리뷰 8개 vs 공개 5개). 이 저장소의
2026-12-10 독립 측정과는 **일치**(CYP2C9 13,454 / CYP2C19 8,802 / NUDT15 9,215 / TPMT 4,028 동일).

**Claude 직전 답변의 오류.** 리뷰 한 문장을 데이터 가용성 근거로 제시했다. 리뷰의 집계를
공개 자원으로 읽은 범주 착오이고, 같은 저장소에 하루 전 측정된 반대 수치가 있는데
`grep` 한 번을 하지 않았다
[근거: `.worktrees/pgx-function-translation/studies/05_pgx_function_translation/CONTEXT.md` 3절]. 꼬리표 [근거]를 붙일 자리가 아니었다.

---

## F2 — 독창성 (선행연구 유무)

**판정: 반대됨** — [근거]. 근거 등급: **동료심사 논문 3편**(①②③ — 피인용 135 · 17 · G3 2026은
*G3 Genes Genomes Genetics* 16(11) 게재) + **프리프린트 2편**(④⑥) + **포스터 1편**(⑤의 F1000판,
Crossref `type: posted-content`). ⑤는 bioRxiv 본문도 따로 있어 프리프린트 등급이다.
직전 답변의 [모름]은 **검색으로 해소됐고, 결론은 "선행연구 있음"이다.**

유도:
```
자료: ① Livesey & Marsh, Mol Syst Biol, 2023-06-13, 10.15252/msb.202211474, 피인용 135.
        초록: "DMS experiments for **26 human proteins** to benchmark **55 different VEPs**,
        while introducing minimal data circularity" — ESM-1v 1위, 지도학습 VARITY 선전
      ② Zhou/APF2팀, Pharmacogenomics J, 2024-05-27, 10.1038/s41397-024-00338-x, 피인용 17.
        초록: "Benchmarking of **28 variant effect predictors on 530 pharmacogenetic
        missense variants**" + 독립 시험셋 146변이/61 약물유전자에서 92% 정확도
      ③ G3 2026, 10.1093/g3journal/jkag248 — CYP2C9·CYP2C19·NUDT15 DMS 자체가
        AlphaMissense 대조를 포함(저장소 기록: "안정하지만 활성 없는" CYP2C9 195개 중 38개)
      ④ bioRxiv 2026-08-09, 10.64898/2026.08.03.742561 "Assessing Computational Models for
        Pharmacogenomic Variant Interpretation" — DMS 또는 임상주석 붙은 약물유전체 변이로
        여러 방법 평가, CYP2C9 집중. StructureDCA가 AlphaMissense·pLM보다 우수
      ⑤ Xu·Samori·Nayar·Altman, **bioRxiv 2026-07-30 (posted 2026-08-05), 10.64898/2026.07.30.741616**
        "Homology-Based Variant-Effect Predictors Break Down on Cytochrome P450 Pharmacogenes"
        — 같은 제목의 F1000Research 포스터(2026-09-29, 10.7490/f1000research.1120677.1)가 따로 있다.
        **포스터가 아니라 본문 원고가 있다**(Crossref 제목 검색으로 두 번째 DOI를 찾았다).
        교신 저자는 Russ Altman(Stanford) — PharmGKB·PGx 계산 분야의 주 그룹이다
      ⑥ Perevozchikov, Zenodo 프리프린트 2026-10-21, 10.5281/zenodo.23525024
        "CYP2D6 variant-effect predictors fail on coverage and target validity: an audit of
         ClinPGx, Ensembl, gnomAD, and AlphaMissense" — ClinPGx 주석 34,971건 중 CYP2D6 1,772건,
        그 **90.8%(1,609/1,772)가 rsID 없음**(서열 기반 VEP의 전제 미충족), missense 749개 중
        common(AF>1%)은 7개(0.9%), SIFT+PolyPhen AUC 0.607
  ↓ 사용자 아이디어의 구성요소 세 개(약물유전자 한정 / MAVE를 정답지로 / 범용 VEP 평가)가
    ①~⑤에 전부 들어가 있는지 본다
중간: ⑤가 아이디어의 **본문·논증·결론까지** 겹친다. 포스터 초록이 이미 보고한 것:
      · AlphaMissense의 "ambiguous" 비율이 CYP 6개에서 프로테옴 대비 거의 2배
      · 그 class 안에서 CYP2C9 DMS 활성과 ρ=−0.130 (사실상 무정보)
      · **AM은 대체로 안정성 신호다**: 불안정·저발현 변이 ρ=−0.568 vs 발현독립 변이 ρ=−0.357
        (Fisher r-to-z z=−8.99, p<10⁻¹⁸)
      · ESM-2 임베딩 kNN + AM + ESM-2 앙상블로 ambiguous class 내 ρ 0.080 → 0.399,
        전체 ρ=0.721 (기성 예측기 0.523~0.686을 넘음)
      · **그러나 이 앙상블도, 다른 어떤 방법도 임상 주석과 유의하게 일치하지 않았다**
  ↓ ⑤⑥은 동료심사가 아니고 피인용 0이므로 "사실의 근거"로서는 프리프린트 등급이다.
    그러나 독창성 판정에서 선행성은 동료심사 여부와 무관하다(먼저 공개된 사실이 선행성이다)
결론: 평범한 형태의 이 아이디어는 선점됐다. ①②로 방법론이, ③④로 약물유전자 적용이,
      ⑤로 "보존 신호가 약하다 → 체계적 실패"라는 **논증 자체**가, ⑥으로 "식별자·커버리지부터
      깨진다"는 더 앞단의 공격까지 이미 공개돼 있다. 2026년에만 ④⑤⑥ 세 편이 나왔다 —
      빈 칸이 아니라 **지금 사람이 몰리는 칸**이다
```

반증 조회(= 선행연구를 깨려는 쪽, 즉 "없다"를 지지하려는 좁은 검색):
PubMed에 보낸 것은 `("deep mutational scanning"[TIAB] OR "multiplexed assay*"[TIAB]) AND (pharmacogene*[TIAB] OR pharmacogenomic*[TIAB]) AND (predict*[TIAB] OR benchmark*[TIAB])`이고 → **6건**.
좁은 검색으로도 0이 아니다.
**주의(재현용).** PubMed가 실제로 실행한 질의는 `querytranslation`에 `"multiplexed assay"[Title/Abstract]`로
찍혀 있다 — **인용부호 안의 `*`를 조용히 떨어뜨린다.** 구문 검색에 와일드카드를 넣어도 적용되지 않는다.

교차 확인: 다른 DB → OpenAlex(43건) · PubMed(37건) · Crossref(개별 DOI 메타데이터) **일치**.
**Europe PMC는 503으로 7회 연속 실패 — 교차 1축 실패.** OpenAlex와 Crossref는 **독립 경로로 보지 않는다**
[추론: OpenAlex 응답이 Crossref와 같은 DOI·저널명 필드를 그대로 돌려준다는 관찰에서. 수집 관계를
공식 문서로 확인하지는 않았다]; 진짜 독립인 축은 PubMed와 MaveDB 1차 자료뿐이다.

---

## F3 — MAVE가 독립 정답지인가

**판정: 두 명제로 쪼갠다.** (3a) 순환을 최소화하는 측정이다 → **지지됨** [근거], 동료심사·피인용 135.
(3b) 임상 기능의 정답지다 → **약하게 반대됨** [근거], 동료심사 1편(G3 2026의 축 의존성) +
프리프린트 1편(피인용 0). **양쪽 등급은 같지 않다** — 찬 측이 더 강하므로 "충돌"로 쓰지 않는다.

유도:
```
자료(찬): Livesey & Marsh 2023 — DMS를 쓰는 이유가 "임상 관찰 벤치마크의 데이터 순환 최소화"다
자료(반): bioRxiv 2026-08-09 초록 — "StructureDCA predictions showed **better agreement with
          clinically annotated phenotypes than large-scale deep mutational scanning data**
          in several cases"
자료(반): G3 2026 — 같은 유전자에서 활성축과 발현축이 다른 값을 준다.
          즉 "MAVE 점수"는 하나가 아니다. 어느 축을 정답지로 쓰느냐가 결과를 정한다
  ↓ 순환성이 없다는 것과 임상 기능의 정답지라는 것은 다른 주장이다.
    전자는 버티고 후자는 반대 근거를 맞았다
결론: MAVE는 **순환하지 않는 측정**이다(3a, 강함). 임상 기능의 정답지 지위는 **흔들린다**(3b, 약함) —
      단정하지 않는다. 다만 "VEP가 MAVE와 안 맞는다"에서 "VEP가 임상적으로 틀렸다"로 **바로** 갈 수 없다
```

교차 확인: 다른 지표(대리지표 → 임상결과) → **어긋남**. 포스터 ⑤도 같은 벽에서 멈췄다
("어떤 방법도 임상 주석과 유의하게 일치하지 않았다"). 어긋남 자체가 결과다.

---

## 연결 가정 (구조 공격)

| 연결 | 별도 근거 | 공격 |
|---|---|---|
| MAVE와 VEP의 불일치 크기 → 임상적으로 중요하다 | **없음.** 오히려 반대 근거: ⑤에서 ρ를 0.080→0.399로 올려도 임상 주석 일치는 유의하지 않았다 | [근거] 성능 지표를 개선해도 임상 층에서 아무 일도 일어나지 않을 수 있다. 이 연구의 결론은 "임상 함의"가 아니라 "상관계수 한 개"로 끝날 수 있다 |
| 보존 신호가 약함 → 약물유전자에서 VEP가 실패 | 있음 (⑤가 CYP 6개에서 ambiguous 비율 2배로 정량) | 공격 아님. 다만 **이미 측정된 것**이므로 재측정은 기여가 아니다 |
| 유전자 8개 → 일반화 | 없음 | [근거] 공개 점수표는 5개이고, 임상 중요도 상위(CYP2D6·DPYD·UGT1A1)는 0이다. "약물유전자 전반"으로 일반화할 표본이 아니다 |

---

## 종합: **PIVOT**

바꿀 축은 **정답지가 아니라 질문**이다. "VEP가 MAVE와 얼마나 맞는가"는 ①~⑤가 답했다.
남은 것은 **그 측정값이 임상 권고로 번역되는 단계**이고, 거기서 멈춘 것은 선행연구들
자신이다(G3 저자는 CPIC·PharmVar 대조를 결론에서 제안만 했고, ⑤는 임상 주석 불일치를
보고하고 끝냈다).

둘 중 어디로 가는가는 **선점 위험 대 정답지 규모의 교환**이다. CYP2C9 쪽은 Altman 그룹이
들어와 있고 정답지가 36개(상한)다. G6PD 쪽은 정답지가 181개로 비어 있지 않은데 데이터에
논문이 없다 — 즉 경쟁자가 보이지 않는 대신 **그 경쟁자가 데이터 예탁자 자신**일 수 있다.
[추론] 두 위험의 크기는 비교할 근거가 없다. 다만 착수 비용이 같다면 **관문 숫자가 큰 쪽**(G6PD)이
먼저 깨지지 않는다 — 이것은 선점 확률 추정이 아니라 관문 통과 가능성의 비교다.

가장 위험한 가정: **MAVE 점수가 임상 기능의 정답지다.** (F3에서 충돌)
검증 실험: CYP2C9의 활성축·발현축 각각과 CPIC 기능 등급이 붙은 변이의 교집합에서,
두 축이 CPIC 등급을 재현하는 정도를 따로 센다. **첫 관문 — 등급이 붙은 변이가 20개 미만으로
겹치면 이 경로를 버린다**
[근거: `.worktrees/ai-genomics-patterns/resources/ai-genomics-patterns/directions.md:44`].

뒤집히는 조건(**이번 회차에 확인했다**): ⑤가 포스터가 아니라 본문 원고라면 대안 1도 함께
선점되는지 봐야 했다. Crossref 제목 검색으로 bioRxiv 본문(10.64898/2026.07.30.741616)을 찾았고,
**초록은 "어떤 방법도 임상 주석과 유의하게 일치하지 않는다"에서 멈춘다** — 즉 임상 주석까지는
갔으나 **CPIC 기능 범주·디플로타입·용량 권고 층으로는 내려가지 않았다.** 대안 1은 살아남는다.
남은 뒤집힘: 그 원고의 본문·보충자료에 CPIC 범주 대조가 들어 있는 경우. 초록만 봤으므로
**본문 PDF 확인이 다음 단계다**(미확인).

---

## 유사 방향 — 반증 검색까지 한 것만

### 대안 1. 번역 층 민감도 (살아남음, 좁아짐)

**질문.** 측정축(활성 vs 발현)을 바꿀 때 **CPIC 용량 권고가 갈리는 변이·디플로타입의 비율은 얼마인가.**

- G1 반증 조회: PubMed `("deep mutational scanning" OR "multiplexed assay*") AND (CPIC OR PharmVar OR "star allele*" OR diplotype* OR "activity score*")` [TIAB] → **4건**이고 해당 없음:
  `sortscore`(도구, Bioinformatics 2026-10), 수송체 변이 DNN(Clin Transl Sci 2026-05),
  글루코키나아제 변이 지도(Genome Biol 2023), CYP2C9 MPA(AJHG 2021).
- G1 교차(OpenAlex): `meta.count` 21이지만 `per_page=20`이어서 **20건만 받았다(1건 미확인)**.
  받은 20건은 PGx 구현·리뷰·학위논문·학회초록이고 해당 없음.
- 판정: **약하게 지지됨** — [근거] 2개 DB 미발견 + G3 저자가 미수행임을 본인들이 명시.
  "못 찾았다"는 "없다"가 아니다. Europe PMC 교차 실패로 등급을 한 칸 내렸다.
- 좁아진 이유: ⑤가 "임상 주석과 일치하지 않는다"를 이미 보고했다. 그래서 이 연구가
  주장할 수 있는 것은 새 발견이 아니라 **번역 단계의 민감도 수치 한 개**다.

**첫 관문을 실제로 쟀다** (CPIC API, 2026-12-11):
`api.cpicpgx.org/v1/allele?genesymbol=eq.CYP2C9` → 대립유전자 **94개**, 그중 임상 기능 등급이
확정된 것은 **36개**(No function 13 · Decreased 21 · Normal 2). 나머지는 Uncertain 34 ·
Unknown 5 · 미기재 19다.
→ **36은 상한이다.** CPIC 대립유전자는 단일 변이가 아니라 하플로타입이고(`*2/*3` 등),
비-미스센스·구조변이도 섞여 있다. MaveDB 미스센스 점수와 식별자로 맞붙는 수는 36보다 작다.
저장소가 2026-12-10에 세운 관문에 **걸릴 수 있는 범위다** — 착수 전 `allele_definition` 테이블로
변이 단위 매칭 수를 먼저 세야 한다.
[근거: `.worktrees/ai-genomics-patterns/resources/ai-genomics-patterns/directions.md:44` —
"CYP2C9에서 기능 등급이 붙은 변이와 20개 미만이 겹치면 경계 보정을 포기하고 방향 2로 넘어간다".
별개로 `…/05_pgx_function_translation/PLAN.md:75`에는 G6PD용 **50개** 관문이 따로 있다 — 두 숫자는
유전자와 조치가 다르므로 섞지 않는다]

### 대안 2. G6PD 전이 (데이터는 가장 크고, 선점 위험도 가장 크다)

- G2 지지 조회(MaveDB 1차): `urn:mavedb:00001266` 4세트 — 효모 성장 10,675 · VAMP-seq 10,674 ·
  combined 9,504 · 성장 대조 9,145 = **39,998 행**. **두 축이 짝지어져 있다.** Geck 리뷰의 8개에 없고,
  G3의 3개에도 없고, ⑤의 CYP 6개에도 없다.
- 이 저장소 2026-12-10 기록의 "G6PD 6세트 40,858"은 **과대 집계다.** 차이 860행은
  `urn:mavedb:00001237-a-1/-a-2`(VarChAMP 이미징, 430행씩)이고 이 둘은 G6PD 전용이 아니라
  **28개 유전자 패널**이다(BRCA1·KRAS·MSH2 등 포함). G6PD 전용은 4세트 39,998행이다.
- 정답지가 둘이다: WHO class와 CPIC 가이드라인(프리마퀸·타페노퀸·라스부리카제)
  [근거: CPIC API 조회, 등급 문자열이 `I/Deficient with CNSHA`·`II/Deficient`·`III/Deficient`·`IV/Normal`.
  **CPIC 표가 쓰는 범위가 I~IV라는 것까지가 근거이고**, WHO 고전 분류의 단계 수는 확인하지 않았다].
- **정답지 규모를 실제로 쟀다** (CPIC API, 2026-12-11):
  `genesymbol=eq.G6PD` → 대립유전자 **187개**, 그중 **181개(96.8%)에 WHO class와 묶인 기능 등급이
  붙어 있다** — I/Deficient with CNSHA 86 · II/Deficient 53 · III/Deficient 37 · IV/Normal 5,
  Uncertain은 6개뿐이다. CYP2C9(94개 중 확정 36개)보다 **정답지가 5배 크고 빈 칸이 거의 없다.**
  이름이 붙은 변이(Osaka·Palestrina·Mediterranean 등)가 대부분 단일 미스센스이므로
  MaveDB 미스센스 지도와 변이 단위로 맞붙는다.
- **그러나 등급 분포가 심하게 치우쳐 있다**: 181개 중 176개가 결핍(Deficient), 정상(IV)은 **5개**다.
  분류 성능 지표(AUC·정확도)를 쓰면 정상 클래스 표본이 5개라 신뢰구간이 무의미해진다.
  설계는 분류가 아니라 **등급 간 점수 분포 비교(순서형)** 쪽이어야 한다.
- ~~**위험.** 이 score set들의 `publicationIdentifiers`가 빈 배열이고 PubMed 0건이므로
  예탁자들의 논문이 아직 안 나왔다.~~ → **2차 라운드에서 뒤집혔다. 아래 교정 참조.**

> **교정 (같은 날, 2차 라운드).** 논문은 **이미 나와 있다.**
> **Geck RC, Wheelock MK, Powell RL, … , Genome Biology, 2026-06-04,
> `10.1186/s13059-026-04105-y`, PMID 42237322, 피인용 3.**
> "Evidence for G6PD variant classification from multiplexed functional assays."
> 초록: 활성·발현 **두 가지** 고처리량 측정으로 **9,504개** 미스센스·논센스·동의 변이를 쟀고,
> **"알려진 임상 효과를 가진 변이를 분류하는 능력"을 근거로** 미스센스 **4,773개는 G6PD 결핍에
> 기여하고 2,295개는 기여하지 않는다**는 증거를 생성했다. G6PD 변이 1,559개 중 60% 이상이 VUS라는
> 문제 설정도 그들이 썼다.
> **1차 판정의 "논문 없음"은 오류 두 개가 겹친 것이다.**
> ① **스키마 오독.** 내가 본 `publicationIdentifiers`는 이 응답의 score set **31개 전부에서 빈 배열**이고
> (CYP2C9·NUDT15·LDLR도 마찬가지), 실제 연결은 **`primaryPublicationIdentifiers`**에 있다.
> G6PD 4세트 모두 **`10.1101/2025.08.11.669723` (Geck 외, bioRxiv 2025-08-11)**이 채워져 있었다 —
> 즉 **2025년 8월부터 프리프린트가 데이터에 붙어 있었고**, 내가 안 읽은 필드에 답이 있었다.
> ② **쿼리 실패.** 내 PubMed 검색은
> `"multiplexed assay*"[TIAB]`를 썼고, 이 논문의 제목·초록은 `multiplexed **functional** assays`다 —
> 구문 검색 사이에 단어가 끼어 매칭되지 않았다. MaveDB 레코드의 `publicationIdentifiers`가
> 비어 있던 것도 "논문 없음"의 근거가 아니라 **예탁 메타데이터의 공백**이었다.
> 또 PubMed는 bioRxiv를 색인하지 않으므로 **PubMed 0건은 프리프린트 명제에 검정력이 없었고**,
> 프리프린트를 잡을 수 있던 유일한 축(Europe PMC)은 이번 회차 내내 503이었다.
> 교훈 셋: ① 빈 필드를 보면 **스키마에 다른 필드가 있는지 먼저 본다**. ② 동의어 변형(`functional`)을
> 끼운 쿼리를 같이 돌린다. ③ **DB의 색인 범위를 모르면 0건을 근거로 쓰지 않는다.**
- 판정: **반대됨.** 이 방향의 핵심(두 축 × 임상 등급 정답지로 분류)은 **데이터 생산자들이
  직접 수행해 출판했다.** 1차 판정에서 "선점 위험이 가장 큰 구간"이라고 쓴 그 위험이 실현돼 있었다.
- 첫 저자 Renee C. Geck은 **사용자가 인용한 2022 Annual Review의 첫 저자와 동일인이다.**
  즉 리뷰를 쓴 그룹이 그 리뷰의 빈 칸을 스스로 채워 왔다.

### 대안 3. 기질 조건부 기능 — 추천하지 않는다

⑤가 결론에서 **다음 연구로 명시했다**("substrate identity is the key missing feature …
redefining function as substrate-conditioned"). 데이터 쪽은 [모름] — **다중 기질 MAVE를 찾는 쿼리는 1차에서 돌리지 않았다(미검색)**.
근거로 쓸 수 있는 것은 G3 저자가 CYP2C9 활성 측정이 모델 기질 하나의 수산화임을 명시한 것까지다.
**판별 불가**: 다중 기질 MAVE의 공개 여부 확인이 먼저다. (→ 2차 라운드 D7에서 이 칸을 다시 쟀다)

---

<details>
<summary>증거 원장 요약 (원본: ledger.tsv, raw/)</summary>

| 명제 | 쿼리/도구 | DB | 역할 | 결과 |
|---|---|---|---|---|
| F1 | `api.crossref.org/works/10.1146/annurev-pharmtox-032221-085807` | Crossref | 지지 | Geck 2022, ARPT 62:531-550, 초록에 "8 pharmacogenes / nearly 25,000 variants" |
| F1 | esearch `…[doi]` | PubMed | 교차 | 1건 (동일 논문) |
| F1/F4 | `api.mavedb.org/api/v1/score-sets/search` POST ×8 유전자 | MaveDB | 교차 | 5/8 존재, ADRB2·SLCO1B1·VKORC1 = 0 |
| F2 | `("deep mutational scanning"[TIAB] OR "multiplexed assay*"[TIAB]) AND (pharmacogene*[TIAB] OR pharmacogenomic*[TIAB]) AND (predict*[TIAB] OR benchmark*[TIAB])` | PubMed | 반증 | 6건 |
| F2 | `"variant effect predict*"[TIAB] AND "deep mutational scanning"[TIAB]` | PubMed | 교차 | 37건 |
| F2 | search=`benchmarking variant effect predictors deep mutational scanning pharmacogenes` | OpenAlex | 교차 | 43건, 선행 5편 특정 |
| F2 | Crossref 개별 DOI ×5 | Crossref | 반증 | 초록 전문 확보(①②④⑤ + 2019 Sains Malaysiana) |
| F2 | `query.bibliographic=homology-based variant-effect predictors cytochrome P450 pharmacogenes` | Crossref | 교차 | 같은 제목 DOI 2개 → bioRxiv 본문 10.64898/2026.07.30.741616 발견 |
| F2 | Crossref `/works/10.64898/2026.07.30.741616` + OpenAlex `/works/doi:10.5281/zenodo.23525024` | Crossref·OpenAlex | 반증 | ⑤ 저자 Xu·Samori·Nayar·**Altman**; ⑥ CYP2D6 감사 초록(90.8% rsID 없음, AUC 0.607) |
| F2 | `"deep mutational scanning" AND pharmacogene*` | Europe PMC | 교차 | **503 ×7, 실패** |
| F3 | ProteinGym 질의 | OpenAlex | 지지 | `meta.count` 421 — 단 OpenAlex `search`의 건수는 **관련도 매칭 수**이고 상위 10건만 받았다 |
| G1 | `(…DMS…) AND (CPIC OR PharmVar OR "star allele*" OR diplotype* OR "activity score*")` | PubMed | 반증 | 4건, 해당 없음 |
| G1 | search=`…translated CPIC allele function diplotype dosing recommendation` | OpenAlex | 교차 | 21건, 해당 없음 |
| G2 | `G6PD[TIAB] AND (…DMS…)` | PubMed | 반증 | **0건** |
| G2 | MaveDB POST `{"text":"G6PD"}` | MaveDB | 지지 | G6PD 전용 4세트 = 39,998 행, `publicationIdentifiers` 빈 배열 |
| G3 | `api.cpicpgx.org/v1/allele?genesymbol=eq.CYP2C9&select=name,clinicalfunctionalstatus,functionalstatus` | CPIC | 지지 | 94 대립유전자, 기능 확정 36 (No 13 / Decreased 21 / Normal 2) |
| G3 | 같은 쿼리 `genesymbol=eq.G6PD` | CPIC | 교차 | 187 대립유전자, 기능 확정 181 (I 86 / II 53 / III 37 / IV 5), Uncertain 6 |

</details>

---

# 2차 라운드 — 새 후보를 만들고 공격했다 (같은 날)

1차의 결론("평범한 형태는 선점됐다")을 받아, **구조가 다른 후보 8개**를 세우고 각각에 반증·교차
쿼리를 돌렸다. 조회는 같은 `ledger.tsv`에 이어 쌓았다(총 62행).

## 후보별 판정

| id | 후보 | 판정 |
|---|---|---|
| D1 | 측정축·임계값 → **CPIC 용량 권고**가 갈리는 비율 | **살아남음** |
| D2 | G6PD 두 축 × WHO/CPIC 등급 (1차의 대안 2) | **반대됨** (Geck, Genome Biol 2026) |
| D3 | NUDT15 × TPMT **조합** 티오퓨린 권고 | 약하게 지지됨, 설계가 반쪽 |
| D4 | DMS 커버리지 vs 실제 환자·인구 변이 분포 | 약하게 지지됨, 기여가 작다 |
| D5 | MAVE 실험실 간 재현성·보정 방법론 | **반대됨** (질병유전자에서 성숙) |
| D6 | DMS 점수 → **사람 생체 클리어런스** | 살아남음, 관문이 가장 높다 |
| D7 | **기질 조건부** 기능 정의 | **반대됨** (J Cheminform 2026) |
| D8 | MAVE→임상 **보정(calibration) 틀을 CPIC 기능 범주로 이식** | **살아남음, 가장 강함** |

---

### D7 — 기질 조건부 기능: 반대됨

**판정: 반대됨** — [근거]. 근거 등급: 동료심사.

유도:
```
자료: Altman 그룹 원고(10.64898/2026.07.30.741616)가 결론에서 "substrate identity is the key
      missing feature … function as substrate-conditioned"를 **다음 연구로 제시**했다
  ↓ 그 제안이 이미 실행됐는지 본다 (OpenAlex: D7 반증 쿼리)
중간: J Cheminformatics 2026, 10.1186/s13321-026-01347-7 —
      "Predicting CYP2D6 variant–drug metabolic activity through experimental profiling
       and contrastive protein language modelling"
      · **CYP2D6 하플로타입 9개 × 약물 35개 = 291 변이-약물 쌍**의 intrinsic clearance를
        균일한 재조합 발현 조건에서 직접 측정
      · ESM을 CYP2 아과 미스센스 3,708개에 AlphaMissense·ESM-1v·FoldX ΔΔG를 의사라벨로 미세조정
      · 코드·데이터 공개: Zenodo 10.5281/zenodo.22159087, GitHub `sunset222/cypvar-esm`
  ↓ 선행 리뷰도 있다: Pharmacogenomics 2021, 10.2217/pgs-2021-0093
    "Substrate Specificity of CYP2D6 Genetic Variants" — 22편에서 대립유전자별 기질 특이성 추출
결론: 기질 조건부 정의는 제안 단계가 아니라 **구현·출판 단계다**
```

**단, 그 논문이 스스로 적은 실패가 남아 있다**: *"The exception is the absolute clearance of a
drug absent from training, which no design recovers."* → 학습에 없는 약물로의 전이는 열려 있다.
데이터·코드가 공개돼 있어 **$0 외부검증이 가능하다**. 다만 성격은 새 발견이 아니라 **독립 재현**이다
(이 저장소의 근거 무게 사다리에서는 재현이 최상위다).

---

### D5 — MAVE 보정 방법론: 반대됨 (그러나 D8의 재료가 된다)

**판정: 반대됨** — [근거]. 근거 등급: 동료심사 다수.

PubMed `("multiplexed assays of variant effect"[TIAB] OR MAVE[TIAB]) AND (reproducib* OR calibrat*
OR standard*)` → 29건. 관련된 것만:

| 연도 | 출처 | 내용 |
|---|---|---|
| 2026-09 | Heart Rhythm | **우도비 보정**으로 KCNH2의 MAVE와 자동 패치클램프 증거를 정렬 |
| 2026-08 | Am J Hum Genet | JAG1 기능 데이터의 **우도비 기반 보정** |
| 2026-10 | Genome Med | MAVE + 계산 예측기 결합이 **인종 간** 변이 분류를 개선 (유전성 암) |
| 2026-07 | Genome Med | 여러 다중화 기능 데이터를 **결합**해 분류 개선 |
| 2025-05 | bioRxiv | **유전자별 보정**(gene-based calibration) |
| 2026-01 | Nucleic Acids Res | **ClinMAVE** — MAVE의 임상 적용용 큐레이션 DB |
| 2025-11 | medRxiv | **MaveMD** — 유전체의학용 기능 데이터 자원 |
| 2025-10 | Mol Syst Biol | DMS 점수화 도구 리뷰 |

즉 "MAVE 점수를 임상 증거로 바꾸는 절차"는 **ACMG/AMP 틀 안에서 이미 산업화됐다.**
새로 만들 것이 없다 — **옮길 것이 있다.**

---

### D8 — 보정 틀을 CPIC 기능 범주로 이식 (가장 강함)

**판정: 약하게 지지됨(미발견)** — [근거]+[추론]. 근거 등급: 2개 DB 미발견 + 구조적 이유 확인.

유도:
```
자료: D5의 보정 문헌은 전부 **ACMG/AMP 병원성(pathogenic/benign)** 축에서 작동한다.
      ClinMAVE 초록도 "genetic disease and somatic cancer workflows"라고 범위를 적었다
  ↓ 약물유전체의 임상 축은 병원성이 아니다. CPIC는 **기능 범주**
    (No / Decreased / Normal / Increased function)와 **활성 점수 합(activity score)**을 쓰고,
    거기서 디플로타입 표현형과 약물별 용량 권고가 나온다.
    즉 **목표 척도가 다르다** — 이것이 이식이 안 된 구조적 이유다
중간: 그렇다면 보정 틀을 CPIC 척도로 옮긴 연구가 있는지 본다
  ↓ PubMed `(calibrat* OR "likelihood ratio" OR "odds of pathogenicity") AND pharmacogen*
    AND (functional OR assay*)` → **18건, 해당 없음**
    (약물유전체 예측모델·MR·메타볼로믹스 등 전혀 다른 주제)
  ↓ OpenAlex `likelihood ratio calibration functional assay evidence pharmacogenomic variant
    function CPIC activity score` → **17건, 해당 없음**(G3 2026과 G6PD 논문이 섞여 나옴)
결론: 방법은 한쪽(질병유전자)에, 측정은 다른 쪽(약물유전자)에 있고 **다리가 없다.**
      공백의 이유가 "아무도 생각 못 해서"가 아니라 **척도 불일치**라는 점이 중요하다 —
      이 이유는 내 쪽에서 해소 가능하다: CPIC 기능 등급이 정답지로 공개돼 있다
      (CYP2C9 확정 36, G6PD 확정 181 — 이 회차에 직접 셈)
```

반증 조회: 위 2개 DB. **"못 찾았다"는 "없다"가 아니다** — 특히 1차 라운드에서 동의어 변형 하나로
G6PD 논문을 놓쳤으므로, 착수 전 `calibration`·`evidence strength`·`PS3/BS3`·`activity score` 조합과
ClinGen SVI 워킹그룹 문서를 추가로 확인해야 한다.

교차 확인: 다른 DB(PubMed ↔ OpenAlex) **일치**(둘 다 미발견). Europe PMC는 이번 회차 내내
503이었다 — **교차 1축 실패, 등급을 한 칸 내렸다**(지지됨 → 약하게 지지됨).

---

### D6 — DMS 점수 → 사람 생체 클리어런스 (살아남지만 관문이 높다)

**판정: 판별 불가** — 원칙 1.

- 반증 조회: PubMed `"deep mutational scan*"[TIAB] AND (clearance[TIAB] OR pharmacokinetic*[TIAB])`
  → **7건, 해당 없음**(L-아스파라기나제 리뷰, PROTAC, HIV 항체, SARS-CoV-2 등).
- **왜 불가인가**: D7의 J Cheminformatics 논문이 재는 것은 **재조합 발현계의 intrinsic clearance**다.
  사람 생체 클리어런스(CL/F)와는 다른 양이고, 둘을 잇는 데이터셋이 없다.
  이 저장소의 `resources/pkdb-dump`가 후보지만, PK-DB는 **관측값 엔드포인트가 막혀 있다**
  (2026-12-05 기록). 게다가 유전형별 CL이 보고된 연구는 디플로타입 단위이고 DMS는 단일 변이 단위다.
- **무엇이 있으면 가능한가**: ① 변이·디플로타입별 CL/F가 개체 수준으로 붙은 공개 PK 데이터셋,
  또는 ② PK-DB 관측값 접근. 둘 중 하나 없이는 설계가 서지 않는다.

---

### D3 · D4 — 미발견이지만 기여가 작다

- **D3 (NUDT15 × TPMT 조합).** PubMed `NUDT15 AND TPMT AND ("deep mutational" OR multiplexed OR
  "activity score*")` [TIAB] → **1건**(2017 Pharmazie, 무관). 미발견이다.
  그러나 **TPMT에는 활성축이 없다**(VAMP-seq 발현만 4,028). "축을 바꾸면 권고가 갈리는가"를
  두 유전자에 대칭으로 물을 수 없다 → 설계가 반쪽이다.
- **D4 (커버리지·인구 불일치).** 인접 선행연구가 둘 있다: ⑥ CYP2D6 감사(rsID 90.8% 결손,
  common AF>1%는 749개 중 7개)와 APF2 2024(80만 명 규모 ethnogeographic 분석).
  남은 칸은 "MAVE가 있는 변이와 비유럽 인구에서 실제 관찰되는 변이의 교집합" 정도로 좁다.

---

## 2차 종합

**살아남은 것 둘, 그리고 그 둘은 한 연구로 합쳐진다.**

1. **D8 (방법)** — DMS 점수를 CPIC 기능 범주로 옮기는 **보정을 유전자별로** 한다.
   질병유전자에서 확립된 우도비 보정을 **병원성 축이 아니라 기능 축**에 맞춰 옮기는 것이 기여다.
2. **D1 (단위)** — 그 보정의 불확실성이 **용량 권고까지 전파되는 크기**를 센다.
   선행연구는 전부 "분류" 또는 "임상 주석 일치"에서 멈췄다(G1: PubMed 4 · OpenAlex 21, 해당 없음).

합친 형태: **"다중화 측정을 CPIC 기능 등급으로 보정했을 때, 보정 선택이 디플로타입 표현형과
약물별 용량 권고를 바꾸는 비율은 얼마인가."**

| 왜 이 형태가 버티는가 | 근거 |
|---|---|
| 정답지가 공개돼 있고 규모를 쟀다 | CPIC API: CYP2C9 94개 중 확정 36 · G6PD 187개 중 확정 181 (2026-12-11 직접 조회) |
| 측정값이 공개돼 있다 | MaveDB: CYP2C9 13,454행(활성·발현 짝) · G6PD 39,998행(활성·발현 짝) |
| 산출물이 분류표가 아니라 **수치**다 | "권고가 갈리는 비율" 한 개 + 어느 구간에서 갈리는지의 지도 |
| 선행연구가 **여기서 멈췄다** | Altman 원고는 "임상 주석과 유의하게 일치하지 않음"에서, Geck G6PD 논문은 "결핍 기여 여부"(이진)에서 |
| 비용 | $0 (MaveDB·CPIC 모두 공개 REST) |

**가장 위험한 가정**: CPIC 기능 등급이 보정의 정답지로 쓸 만큼 독립적이다.
→ 반례 가능성: CPIC 등급 자체가 일부 변이에서 **같은 계열의 in vitro 측정**으로 매겨졌다면
순환이 생긴다(이 저장소가 star allele 호출기에서 이미 당한 함정).
**검증 실험**: CPIC `allele_definition`·근거 문헌 필드를 받아, 등급이 붙은 변이별로 근거 유형
(in vivo PK / in vitro 활성 / 빈도·추론)을 분류해 **in vitro 근거로만 매겨진 변이를 빼고도 보정이 서는지** 본다.
이것이 착수 전 첫 관문이다.

**뒤집히는 조건**: ① ClinGen SVI 또는 CPIC가 기능 측정 보정 지침을 이미 문서로 냈다면 D8은 소멸한다
(워킹그룹 문서는 논문 DB에 안 걸리므로 **cpicpgx.org·clinicalgenome.org 직접 확인 필요, 미확인**).
② Altman 원고 본문·보충자료에 CPIC 범주 대조가 있으면 D1이 좁아진다(초록만 봤다, 미확인).

<details>
<summary>2차 라운드 증거 원장 (ledger.tsv 31~62행)</summary>

| 명제 | 쿼리 | DB | 역할 | 결과 |
|---|---|---|---|---|
| D3 | `NUDT15[TIAB] AND TPMT[TIAB] AND ("deep mutational"[TIAB] OR multiplexed[TIAB] OR "activity score*"[TIAB])` | PubMed | 반증 | 1건, 무관 |
| D4 | `(MaveDB OR "deep mutational scanning") AND (gnomAD OR "allele frequency") AND (coverage OR "observed variants")` [TIAB] | PubMed | 반증 | 1건, 무관 |
| D5 | `(…DMS…) AND (reproducibility OR concordance OR "between-laboratory" OR "inter-laboratory")` [TIAB] | PubMed | 반증 | 86건 — "multiplexed"의 다른 뜻이 섞인 잡음 |
| D5 | `("multiplexed assays of variant effect" OR MAVE) AND (reproducib* OR calibrat* OR standard*)` [TIAB] | PubMed | 반증 | 29건, 보정 문헌 8편 특정 |
| D5 | search=`concordance between independent deep mutational scanning datasets same protein reproducibility` | OpenAlex | 교차 | 4,877건(광범위), 상위에 G3 2026 |
| D6 | `(…DMS…) AND (pharmacokinetic* OR clearance OR "in vivo")` [TIAB] | PubMed | 반증 | 99건, 잡음 |
| D6 | `"deep mutational scan*"[TIAB] AND (clearance[TIAB] OR pharmacokinetic*[TIAB])` | PubMed | 반증 | **7건, 해당 없음** |
| D6 | search=`…predict in vivo drug clearance pharmacokinetics metabolizing enzyme` | OpenAlex | 교차 | 613건, 해당 없음 |
| D7 | search=`…resolve uncertain function CPIC PharmVar allele assignments` | OpenAlex | 반증 | 5건 → **J Cheminform 2026 발견** |
| D7 | search=`Predicting CYP2D6 variant-drug metabolic activity…` | OpenAlex | 반증 | 초록 확보(9 하플로타입×35 약물=291쌍), Zenodo·GitHub 공개 |
| D8 | `(calibrat* OR "likelihood ratio" OR "odds of pathogenicity") AND pharmacogen* AND (functional OR assay*)` [TIAB] | PubMed | 반증 | **18건, 해당 없음** |
| D8 | search=`likelihood ratio calibration functional assay evidence pharmacogenomic variant function CPIC activity score` | OpenAlex | 교차 | 17건, 해당 없음 → **G6PD 논문 발견** |
| D8 | search=`ClinMAVE curated database clinical application…` | OpenAlex | 지지 | ClinMAVE 범위 = "genetic disease and somatic cancer", PGx 아님 |
| G2 | search=`Evidence for G6PD variant classification from multiplexed functional assays` | OpenAlex | 반증 | **Genome Biol 2026-06-04, 10.1186/s13059-026-04105-y, 9,504변이, 4,773/2,295 증거 생성** |
| G2 | esearch `10.1186/s13059-026-04105-y[doi]` | PubMed | 교차 | 1건, PMID 42237322 — 1차의 "논문 없음"은 쿼리 실패 |

</details>

---

# 검토 기록 (서브에이전트 `reviewer`, 2026-12-11)

판정문 경로만 주고 `ledger.tsv`·`raw/`로 숫자를 대조하게 했다(자기검토 금지). 지적 13건 중
**11건을 반영**했다. 반영 패치는 `patch_verdict.py`(치환 22건, 원문이 정확히 한 번 나와야 통과).

## 반영한 것

| # | 지적 | 조치 |
|---|---|---|
| 1 | **[중대]** "G6PD 예탁 논문 없음"이 자기 raw에 반박된다 — `primaryPublicationIdentifiers`에 `10.1101/2025.08.11.669723`(Geck 외, bioRxiv 2025-08-11)이 있다 | 교정 문단을 다시 썼다. 내가 본 `publicationIdentifiers`는 **score set 31개 전부 빈 배열**이었고 실제 연결은 다른 필드였다 — 스키마 오독이다. "예탁 메타데이터의 공백"이라는 1차 설명도 틀렸다 |
| 2 | Europe PMC 503이 6회가 아니라 **7회** | 두 곳 수정 |
| 4 | F1에서 "못 찾았다"를 "없다"로 썼다 | F1(측정 존재)과 F4(MaveDB 예탁)로 쪼개고, 결론을 "MaveDB 텍스트 검색 기준"으로 한정 |
| 5 | 쿼리 오기 | PubMed가 `querytranslation`에서 **인용부호 안의 `*`를 떨어뜨린다**는 사실을 재현 주의로 추가 |
| 6 | F3 "충돌"의 등급 서술이 틀리고 결론이 판정보다 강하다 | **충돌 판정을 철회했다.** 3a(순환 최소화)=지지됨, 3b(임상 정답지)=약하게 반대됨으로 분해. 찬 측이 동료심사·피인용 135, 반 측이 피인용 0 프리프린트이므로 등급이 같지 않다 |
| 7 | 근거 등급 줄이 raw와 어긋난다(G3는 동료심사, ⑤는 포스터) | 동료심사 3편 + 프리프린트 2편 + 포스터 1편으로 수정 |
| 8 | [근거]에 파일 경로가 없다 | `CONTEXT.md` 3절, `directions.md:44` 경로를 본문에 붙였다 |
| 9 | 꼬리표 없는 평가·예측 문장 | WHO class는 "CPIC 표가 쓰는 범위가 I~IV"로 한정(고전 분류 단계 수는 미확인). OpenAlex↔Crossref 비독립성은 [추론]으로 내렸다. D7의 "데이터도 없다"는 [모름]+미검색으로 고쳤다 |
| 10 | OpenAlex `meta.count` 21인데 20건만 받았다 | "1건 미확인"을 명시. ProteinGym 421도 **관련도 매칭 수**임을 명시 |
| 11 | CYP2C19 synonymous 532행은 중복이 아니다 | 중복 메커니즘에서 synonymous를 빼고, 별개 집합임을 적었다 |
| 12 | 명제 `F4`가 쟁점 표에 없다 | 표에 추가 |
| 13 | "조회 34건"이 낡았다 | 62건(1차 34 + 2차 28)으로 수정 |

## 반영하지 않은 것 — 근거로 반박한다

**지적 3 ("저장소에 '20개 미만' 관문이 없다")은 사실이 아니다.**
`.worktrees/ai-genomics-patterns/resources/ai-genomics-patterns/directions.md:44`에 그대로 있다:
"**CYP2C9에서 기능 등급이 붙은 변이와 20개 미만이 겹치면 경계 보정을 포기하고 방향 2로 넘어간다.**"
(`grep -rn "20개 미만"`으로 확인. `pgx-function-translation` 워크트리에도 같은 파일이 있다.)
reviewer가 찾은 `PLAN.md:75`의 **50개** 관문은 G6PD용으로 **따로** 존재하는 다른 관문이다.
다만 reviewer가 경로를 요구한 것은 정당하므로 **두 관문의 경로를 본문에 모두 명시했다.**

**지적 13의 "작성 시점에는 맞았다"는 지적도 수용 범위를 줄였다.** reviewer가 검토하는 동안
2차 라운드가 같은 폴더에 행을 추가해 `ledger.tsv`가 움직였다 — 검토 대상이 고정되지 않은 것은
내 운영 실수다. 다음 회차에는 **판정문을 커밋한 뒤 reviewer를 띄운다.**

## reviewer가 추가로 확인해 준 것

- 1차 판정문의 서지·수치·인용은 위 11건을 빼면 **raw 재계산과 전부 일치**했다
  (Geck 2022 서지·`[sic]`, MaveDB 유전자별 수와 합 37,675·39,998·40,858, 선행연구 ①~⑤의
  연도·저널·피인용·$\rho$·Fisher $z$, 히트 수 1·6·37·4·0·43·21·421, G1 4건의 제목).
- `work/data/` 원자료 훼손 없음. `studies/00_debates/`의 추적 변경은 `evidence_query.py`
  한 개(`--data` POST 추가)뿐.
- CYP2C19 VAMP-seq 8,149의 `creationDate`가 **2024-06-16**이어서 "Geck 리뷰 이후에 들어왔다"는
  서술이 raw로 지지된다.

## 운영 메모 (다음 회차)

- `raw/`가 5.5 MB다. OpenAlex 응답 4개가 2.5 MB를 차지한다(레코드 전체 + 역색인 초록).
  다음 회차에는 OpenAlex 호출에 `select=id,doi,display_name,publication_year,type,primary_location,cited_by_count`를
  붙여 받는다. 이번 회차는 이미 받은 것을 그대로 둔다(사후 가공하면 원본이 아니게 된다).
- 판정문을 **커밋한 뒤** `reviewer`를 띄운다(이번에 검토 중 폴더가 움직였다).

---

# 3차 라운드 — 살아남은 후보를 직접 쟀고, 그중 하나가 죽었다

2차에서 살아남은 D8("DMS 점수를 CPIC 기능 등급으로 보정")을 공격하려고 **CPIC 답지를 직접 셌다.**
직관적 설명과 공격 로그는 **[pgx-audit_explainer.md](pgx-audit_explainer.md)**에 있다(`_hub/MAVE-VEP_살아남은연구.md`로 연결).

```bash
.venv/bin/python studies/00_debates/work/scripts/cpic_gate.py CYP2C9 G6PD CYP2C19 NUDT15 TPMT
.venv/bin/python studies/00_debates/work/scripts/cpic_evidence_audit.py CYP2C9 G6PD CYP2C19 NUDT15 TPMT
```
출력: `cpic_gate_out.txt` · `cpic_evidence_out.txt`

## 쟀다 1 — 관문 (정의 변이 1개 · 미스센스 · 기능 등급 확정)

| 유전자 | CPIC 대립유전자 | 등급 확정 | **관문** | MaveDB 점수 행 | 측정 : 답지 |
|---|---|---|---|---|---|
| G6PD | 187 | 181 | **133** | 39,998 | 301 : 1 |
| CYP2C9 | 94 | 36 | **26** | 13,454 | 517 : 1 |
| TPMT | 49 | 40 | **26** | 4,028 | 155 : 1 |
| NUDT15 | 23 | 15 | **6** | 9,215 | 1,536 : 1 |
| CYP2C19 | 49 | 26 | **2** | 8,802 | 4,401 : 1 |

MaveDB 행 수는 중복 포함 점수 행이고 고유 변이 수가 아니다(1차 라운드 5b 참조).

## 쟀다 2 — 그 등급의 근거

| 유전자 | 관문 n | `strength`=Limited | in vitro 근거만 | 인용 PMID 중위 | 정상 기능 쪽 n |
|---|---|---|---|---|---|
| CYP2C9 | 26 | 20 (77%) | **12 (46%)** | 11 | **1** |
| G6PD | 133 | 129 (97%) | 판별 불가(`findings` 133개 전부 공백) | 2 | 4 |
| TPMT | 26 | 17 (65%) | 11 (42%) | 3 | **0** |
| NUDT15 | 6 | 3 | 0 | 4 | **0** |
| CYP2C19 | 2 | 1 | 0 | 5 | 1 |

근거 유형은 `findings` 문자열 분류(heuristic)이고 **수동 검증하지 않았다**.

## 스스로 잡은 버그 (수치 교정)

첫 실행에서 미스센스 정규식의 1문자 분기(`^p\.[A-Z]\d+[A-Z]$`)가 **정지코돈을 통과시켰다**
(`p.S162X`, `p.Y428X`, `p.E118X`, `p.C216X`, `p.R226X`). 정지변이는 DMS 미스센스 점수와 1:1로 붙지 않는다.
`STOP` 패턴을 넣어 걸러내고 두 스크립트를 다시 돌렸다. 교정 전 → 후:
CYP2C9 27→**26**, G6PD 134→**133**, TPMT 28→**26**, NUDT15 7→**6**, CYP2C19 2→2.
in vitro 전용 비율도 48%→**46%**로 바뀌었다. 위 표와 `pgx-audit_explainer.md`는 교정 후 값이다.

## 판정 변경

**D8 원형은 반대됨(설계 불가).** 세 가지가 각각 독립으로 죽인다.
① **순환**: CYP2C9 관문의 46%가 in vitro 근거만 — DMS 활성 측정과 같은 계열이다.
② **클래스 공백**: 정상 기능 쪽이 CYP2C9 1개, TPMT·NUDT15 0개 — 우도비 보정은 양쪽 분포가 필요하다.
③ **품질**: Limited가 77~97%.

**PIVOT: 보정 → 감사.** 살아남은 형태는 "약물유전자 기능 등급은 무엇으로 매겨졌는가, 그 근거 위에서
어떤 평가가 가능하고 어떤 평가는 구조적으로 불가능한가"다. 반증 검색은 PubMed 2+3건·OpenAlex 1건
전부 무관(K2, `ledger.tsv`) — **미발견이고 "없다"가 아니다.**
선례는 Perevozchikov 2026(CYP2D6 **커버리지** 감사)이고, 비어 있는 축은 **근거의 질**이다.

**첫 관문**: CYP2C9 관문 26개의 `findings`를 수동으로 읽어 근거 유형을 확정한다.
in vitro 전용이 40% 이상이면 진행, **20% 이하면 이 연구를 버린다.**

**미확인 둘**: ① Altman 원고 본문(bioRxiv가 403으로 차단, 2026-12-11)
② ClinGen SVI·CPIC의 기능측정 보정 지침 문서 존재 여부(워킹그룹 문서는 논문 DB에 안 걸린다).

## 이번 라운드의 검토 상태

**reviewer 검토를 받지 못했다.** 커밋 `4cc8b19` 상태로 서브에이전트를 띄웠으나
사용량 한도(5시간)로 중단됐다(오후 5:30 재설정). 위 정지코돈 버그는 **내가 reviewer에게 보낸
질문 목록에 스스로 적어 둔 의심을 직접 확인해 잡은 것이고, 제3자 검토는 아니다.**
한도가 풀리면 같은 에이전트에 이어서 검토를 받아야 한다 — 특히 ① 문자열 기반 근거 분류,
② `allele_location_value`로 "정의 변이 1개"를 세는 방식, ③ 46%에서 "순환"으로 가는 추론.

---

# 4차 라운드 — 첫 관문을 실행했다 (수동 확정)

`findings` 본문을 사람이 읽고 근거 유형을 확정했다. 전문은 **[findings_manual.md](findings_manual.md)**,
원문 덤프는 `findings_dump.md`(스크립트 `cpic_findings_dump.py`).

## 3차의 틀린 서술을 거둔다

**"G6PD는 `findings`가 133개 전부 공백"은 틀렸다.** `findings`는 다섯 유전자 관문 집합 전부에 있다
(26/26 · 26/26 · 6/6 · 2/2 · 133/133). 문자열 분류기가 `in vitro`·`patient` 등을 못 찾아
"판별 불가"로 떨어뜨린 것을 내가 "공백"으로 옮겨 적었다. **분류기의 미분류를 데이터 부재로 읽었다** —
1차에서 MaveDB 빈 필드를 출판 부재로 읽은 것과 같은 실수다.

## 관문 통과

사전 기준은 "in vitro 전용 40% 이상이면 진행, 20% 이하면 폐기"였다.
**실측 13/26 = 50%**(수동). 문자열 분류기의 12/26 = 46%는 \*33(사람 근거가 있으나 전문가가 기각)을
잘못 센 것이고, 수동 판정이 맞다. → **통과.**

사람 근거가 있는 13개 중 **6개가 피험자 1명**(4개는 톨부타미드 단회 1명)이고,
**사람 n>1은 7개뿐**이다(\*2 \*3 \*5 \*9 \*11 \*12 \*13).

## 읽다가 나온 더 센 것 둘

**① CPIC가 기능 등급 근거에 변이효과 예측기를 직접 인용한다.**
*"X out of ten variant effect predictors tested by CPIC staff predict that …"* —
**TPMT 26/26(100%), NUDT15 6/6(100%)**. CYP2C9 1/26(4%), CYP2C19·G6PD 0.
→ 예측기를 TPMT·NUDT15의 CPIC 등급으로 채점하면 **순환**이다. 추론이 아니라 CPIC 자신의 문장이다.
(TPMT\*8은 예측기 10/10이 "손상 없음"이라 했는데 CPIC는 임상 데이터로 Decreased를 배정했다.)

**② G6PD 답지 133개가 사실상 문헌 한 편이다.**
130개(98%)의 `findings` 전문이 *"Function assigned based on the WHO recommendations included in
PMID 22293322."* 한 문장이다. 길이 중위 **77자**, PMID 22293322가 133개 중 **131개**에 인용.
→ 2차의 "G6PD는 정답지가 5배 크다"는 **수만 세고 질을 안 본 것**이다.

**③ 덤: CPIC 문서 내부 불일치 2건.** CYP2C9\*24(필드 No function / 본문 첫 문장 decreased),
CYP2C19\*16(필드 Decreased / 첫 문장 normal). 결론부는 필드와 일치하므로 서술 오류로 보이나,
첫 문장을 자동 추출하는 파이프라인은 틀린 등급을 얻는다 [추론].

## 연구의 형태가 확정됐다

| 유전자 | 답지의 결함 | 불가능해지는 평가 |
|---|---|---|
| TPMT · NUDT15 | 예측기가 근거에 들어가 있다 (100%) | 예측기 성능 평가 — 순환 |
| G6PD | 단일 문헌 전재 (98%) | 독립 재현·근거 가중 |
| CYP2C9 | in vitro 전용 50%, 사람 n>1은 7개 | DMS 활성과의 대조 |
| CYP2C19 | 관문이 2개 | 모든 평가 |

결론 문장 형태가 확정됐다: **"이것은 되고 저것은 안 된다."**

**남은 할 일**: ① TPMT·NUDT15 사람 근거 수동 확정 ② PMID 22293322 원문 확인
③ 이 감사를 Altman·Geck·APF2의 정답지에 대입해 그들의 결론이 버티는 범위 보기.
**이번 라운드도 reviewer 검토를 받지 못했다**(사용량 한도, 3차와 동일).

---

# 5차 — 확정/모름을 가르고 연구 후보 네 개로 정리

문서: **[research-options.md](research-options.md)** (`_hub/연구후보_MAVE-CPIC.md`로 연결).

## 새로 잰 것 둘

1. **CPIC가 적어 둔 예측기 찬성률을 전부 추출했다.** TPMT 26/26 · NUDT15 6/6에 "N out of M
   variant effect predictors" 수치가 있다. TPMT 분포는 10%~100%이고, **등급은 전부 No/Decreased인데
   예측기 과반이 반대인 것이 5개**(\*7 1/10 · \*20 2/10 · \*17 3/10 · \*26 4/10 · \*38 4/10).
   TPMT\*8은 예측기 **10/10이 "손상하지 않는다"**인데 CPIC는 Decreased를 배정했다.
2. **DMS가 관문 변이를 덮는지 쟀다.** CYP2C9 관문 26개 중 활성축 **21**, 발현축 **20**,
   **양 축 모두 18**. 그리고 **유일한 Normal function인 \*9(H251R)가 활성축에 없다**
   → 양 축 비교 가능한 18개 안에 정상 표본이 **0개**다.
   [근거: `gate_overlap_out.txt`, 스크립트 `gate_overlap.py`]

## 스스로 잡은 오류 둘

- 예측기 문장의 **부정문("does not impair")을 정규식이 못 읽어** TPMT\*8을 반대로 셌다. 수동 교정.
- (4차에서) `findings` 미분류를 "공백"으로 옮겨 적었다.

## 꼬리표를 내린 단정들 (research-options.md 2절)

| 앞선 서술 | 바뀐 꼬리표 |
|---|---|
| "이 분야가 CPIC 등급을 정답지로 쓴다" | **[모름]** — Altman·Geck·APF2 전부 초록만 읽었다. 감사의 동기 전체가 여기 달려 있다 |
| "in vitro 근거 = DMS와 같은 계열이므로 순환" | **[추론]** — 재조합 효소 기질별 클리어런스와 세포 풀 Click-seq가 같은 양인지 확인 안 함 |
| "정상 클래스 n=1이면 보정 불가능" | **[추론]** — 보정 논문의 불균형 처리를 안 읽음 |
| "G6PD 답지는 독립 근거가 아니다" | **절반만 근거** — 한 문장인 것은 측정값, WHO 문헌 내용은 **[모름]** |
| "선행연구가 없다" | **미발견** — Europe PMC 503 ×7 |
| "측정 : 답지 = 517:1" | **수사였다** — 실제 겹침은 18개 |
| G3 2026의 "195개 중 38개" | **[모름], 미확인** — 이 세션에서 원문·초록 모두 안 봄 |

## 연구 후보와 첫 관문

| 후보 | 첫 관문 | 실패 조건 |
|---|---|---|
| A. CPIC 등급 근거 구조 감사 | 세 논문 방법 절에서 정답지 출처 확인 | 아무도 CPIC를 안 쓰면 동기 약화 |
| B. 예측기 투표 vs 최종 등급 | CPIC 예측기 10종 목록 찾기 | 못 찾으면 A의 한 절로 축소 |
| C. DMS 두 축 × 등급 대조 | G6PD 133개의 DMS 겹침 수 측정 | 20개 미만이면 폐기 |
| D. G6PD 등급 출처 추적 | PMID 22293322 전문 확보 | 변이별 표가 없으면 불성립 |

**순서는 A의 첫 관문이 먼저다.** 네 후보 전부가 "이 분야가 CPIC 등급을 답지로 쓴다"는
확인되지 않은 전제 위에 서 있다.
