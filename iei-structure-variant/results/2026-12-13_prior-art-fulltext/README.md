# 2026-12-13 · 0단계 공백 검증: 선행연구 원문 확인 (미확인 4칸 중 4칸 닫음)

[iei_gap-check.md](../../iei_gap-check.md) "남은 확인"에 초록만 읽고 미뤄 둔 네 건의 **원문**을 확인했다.
확인한 명제는 하나다:

> **같은 구조 영역 안에서 노출도를 맞춘 배경과 비교해 결합면 농축을 검정한 연구가 이미 있는가** (= H1의 비교).

```bash
python3 scripts/fetch_prior_fulltext.py --outdir results/2026-12-13_prior-art-fulltext
```

## 왜 스크립트로 받았나

web-fetch 에이전트 4건이 전부 실패했다: bioRxiv는 HTTP 403, PMC 웹페이지는 reCAPTCHA를 돌려준다.
공개 REST API와 PDF 직링크는 막히지 않는다. 경로와 결과는 `fetch_log.json`에 남는다.

| 논문 | 경로 | 받은 분량 |
|---|---|---|
| Jänes 2024 | Europe PMC `PMC11160786/fullTextXML` | 전문 48,850자 |
| VarLand 2025 | Europe PMC `PMC12816909/fullTextXML` | 전문 42,855자 |
| PFES 2026 | bioRxiv `...v1.full.pdf` + `pdftotext` | 전문 490,978자 (42쪽) |
| Salnikova 2021 | Europe PMC 초록 (구독 장벽) | 초록 1,745자 |

**논문 원문 텍스트는 커밋하지 않는다** (CLAUDE.md 커밋 규칙 5). 이 README와 `fetch_log.json`만 남기고
`.gitignore`로 뺐다. 스크립트가 언제든 다시 받는다.

---

## 판정: 네 편 모두 H1의 비교(영역·노출도를 맞춘 결합면 농축)를 하지 않았다

근거는 아래 인용이다. 그래도 **"없다"는 아니다** — 네 편을 확인했을 뿐이고, 의미 기반 전문 검색(Undermind)이 남았다.

### 1. Jänes 2024 — 결합면 주석을 공개했지만, 농축 검정의 질문이 다르다

- **공개 자원은 실재한다.** 데이터 공개 선언 그대로: *"All of the predictions for stability, pockets and
  AlphaFold2 multimer models can be accessed via the web interface at https://www.ebi.ac.uk/ProtVar/ and are
  available for download in bulk at https://ftp.ebi.ac.uk/pub/databases/ProtVar/"* (코드: github.com/jurgjn/af2genomics).
  → **IEI 단백질의 예측 결합면 잔기 주석은 이미 내려받을 수 있다.** 우리 연구의 "자료 접근" 차별점은 없다.
- **그러나 결합면 농축 검정의 대조가 다르다.** Fig 4C는 병원성 대 배경이 아니라
  *"predicted interface residues are enriched for variants that cause a change in interactions relative to
  variants with no impact on interactions"* — IntAct의 **상호작용 교란 변이 대 비교란 변이**다.
- **ClinVar 분석은 검정이 아니라 비율 배분이다.** AlphaMissense가 병원성으로 예측한 변이의 기전을
  *"stability changes (39.5%), followed by pockets (14.8%) and protein-protein interfaces (9.2%)"* 로 나눈다.
  배경 대비 OR도, 노출도 보정도 없다.
- 포켓 농축의 배경은 *"compared to all other residues in human single-fragment AF2 structures"* 로,
  **영역·노출도를 맞추지 않은 전체 배경**이다. 우리 1단계가 위치 효과에 오염됐던 바로 그 설계다.
- 실험 구조가 아니라 AF2 예측만 쓴다. 저자들도 *"we only cover around half of the human proteome and only a
  small fraction of the universe of human-human protein interactions"* 라고 적었다.

### 2. VarLand 2025 — 결합면 특징 자체가 없고, 면역 질병 범주도 없다

- **단량체 전용이다.** 한계 절 그대로: *"feature extraction is based solely on monomeric structure predictions.
  This can lead to inaccuracies in proteins that form obligate homomultimers or heteromultimers, e.g.,
  overestimating solvent exposure"*. → 29개 특징에 **단백질–단백질 결합면이 없다.**
- **질병 범주는 MONDO 상위 3개뿐이다.** *"selected the top three diseases: neurological (n variants = 8920),
  metabolic (4602), and musculoskeletal (2654)"*, 그리고 *"Variants associated with less-represented disease
  categories or lacking disease annotation were excluded"*. → **면역/IEI 범주 없음.**
- 단백질 분류는 PANTHER 27종이고 그중 "defense immunity protein"(C9)이 있지만, 깊이 분석한 것은 ECM·lyase·전사조절자다.
- 대조는 gnomAD 고빈도 양성 변이, 특징별 2×2 Fisher + Bonferroni. **노출도는 맞추는 변수가 아니라 특징 중 하나다**
  (Core(<5%), Exposed(>75%) 등).

### 3. PFES 2026 — H2의 일반론은 맞지만, 배경은 맞추지 않았고 IEI도 아니다

- **대조군 정의:** *"we used a combined control group of 25,871 common population variants and 104,848 benign
  variants, comprising 130,719 variants in total"*. 구조 영역·노출도를 맞추지 않는다.
  RSA는 **103개 특징 중 하나**이지 층화 변수가 아니다(Fig 2a는 RSA 분포 비교와 KS 통계).
- **범주는 질병이 아니라 PANTHER 단백질 분류 20종이다.** "defense/immunity proteins"가 있지만, 거기서 인용된
  OR 7.1은 결합면이 아니라 **b-bridge** 특징이다. IUIS/IEI 패널 분석이 아니다.
- **GOF/LOF는 Gene2Phenotype 기반이다:** *"1,284 LoF, 1,753 GoF, and 4,097 control variants ... across 176 genes"*.
  IEI 특이 분석이 아니다. H2의 일반론(*"loss-of-function and gain-of-function variants are distinguished by
  disproportionate enrichment of protein-protein interaction features in the latter"*)은 초록 그대로 확인됐다.
- 참고로 PFES도 *"Surface-exposed residues were consistently depleted across all classes"* 를 보고한다.
  우리 묻힘/노출 결과와 같은 방향이다.

### 4. Salnikova 2021 — 3D 분석이 아니다 (초록 근거)

- 초록: ClinVar/HGMD 합본 111,940변이(P/LP 32,452), dbSNP 고영향 38,291, 그리고
  *"a collection of damaging and neutral variations in PID genes ... with their allele frequencies and
  **mappings to protein domains**"*. 분석 축은 *"hereditary pattern and gene specific metrics, such as pLI and
  haploinsufficiency"* 다.
- → **도메인 수준 매핑이고 3D 구조·결합면 분석이 아니다** [근거: 초록]. 다만 **초록만 읽었다**
  (Hum Genet, 구독 장벽, Europe PMC `isOpenAccess: N`). 본문에 3D 분석이 있을 가능성은 [모름]으로 남는다.

---

## 이 확인이 H1 결과에 주는 영향

- **바뀌지 않는 것:** OR 1.391 [1.223–1.582]과 민감도 여섯. 전부 우리 데이터에서 나온 값이다.
- **좁아진 것:** "영역·노출도를 맞춘 결합면 농축"이라는 비교는 이 네 편 어디에도 없다 [근거: 위 인용].
  특히 Jänes·PFES·VarLand는 모두 **맞추지 않은 전체 배경**을 쓴다. 1단계에서 우리가 위치 효과에 오염됐던 설계다.
- **새로 확인된 약점:** Jänes의 ProtVar는 예측 결합면 주석을 **이미 공개**하고 있다. 즉 "그 비교를 아직 아무도
  하지 않았다"와 "그 비교를 할 재료가 이미 공개돼 있다"가 동시에 참이다. 논문에서는 우리가 더하는 것을
  (a) 실험 구조, (b) 영역·노출도를 맞춘 배경, (c) IEI 층화로 분명히 적어야 한다 [추론: 위 공개 자원 범위에서].
- **남은 [모름] 한 칸:** 의미 기반 전문 검색(Undermind). 방법 세부는 제목·초록에 안 나오므로 키워드 검색으로는
  구조적으로 못 찾는다. 사용자 계정으로 연결됐고, MCP 도구는 **새 세션**에서 올라온다.
