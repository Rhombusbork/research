# 2026-12-12 · 0단계 우회 검색 (Europe PMC + Semantic Scholar)

Undermind는 사용자 본인의 OAuth 로그인이 필요하고, 약관상 공식 통합(MCP) 밖의 자동 질의를 금지한다. 그래서 같은 질문을 공개 API로 검색했다.

## 실행

```bash
cd .worktrees/iei-structure-variant/iei-structure-variant
O=results/2026-12-12_gap-search-apis
python3 scripts/gap_search_apis.py --outdir $O              # 검색 + 1차 선별 → raw.json, candidates.tsv
SCREEN2=1 python3 scripts/gap_search_apis.py --outdir $O    # 2차 선별 → screen2.tsv
KEYABS=1  python3 scripts/gap_search_apis.py --outdir $O    # 핵심 문헌 초록 → key_abstracts.json
```

표준 라이브러리만 쓴다. 조회일은 2026-12-12다. 검색어는 스크립트의 `EPMC_QUERIES`와 `ANCHORS`에 있다.

## 검색 결과

### Europe PMC (PubMed + PMC 전문 + 프리프린트)

| 검색 | hitCount | 받은 수 |
|---|---|---|
| E1 IEI × 구조 × 변이 (2020–) | 422 | 300 |
| E2 IUIS/패널 × 구조 × ClinVar | 183 | 183 |
| E3 IEI × 결합면 × ClinVar | 46 | 46 |
| E4 IEI × GOF·LOF × 구조 | 363 | 300 |
| E5 프리프린트 IEI × 구조 | 562 | 300 |

받은 수가 300에서 끊긴 검색은 상위 300건만 받았다. 그 밖의 결과는 보지 않았다.

### Semantic Scholar 정방향 인용 (핵심 선행연구를 인용한 논문)

| 인용된 논문 | 인용 논문 수 |
|---|---|
| Haque 2023 | 7 |
| VarLand 2025 | 1 |
| Badonyi 2025 | 19 |
| Gerasimavicius 2022 | 269 |
| Jänes 2024 | 30 |
| Porfireva 2025 | 2 |
| IUIS 2024 | 372 |

### 선별

1. 합친 고유 문헌 1,585건
2. 1차 키워드 선별 48건. 잡음이 많아 폐기했다(유전체 "structural variation"을 단백질 구조로 잘못 잡음).
3. 2차 선별 108건
   - 소규모 핵심 논문(Haque, VarLand, Badonyi, Jänes, Porfireva)을 인용한 논문 59건 전부
   - 면역 ∧ 단백질 구조 키워드에 걸린 49건
4. 108건의 제목을 사람이 읽었고, 관련 가능성이 있는 9건은 초록을 읽었다.

## 판정에 영향을 주는 문헌 (새로 찾음)

| 문헌 | 내용 | 영향 |
|---|---|---|
| **SAVI**: de Nigro … Costa 2026, Research Square 프리프린트, doi:10.21203/rs.3.rs-9451647/v1 | IEI 전용 구조 활용 VUS 재분류 대시보드. 자가염증성 IEI 5개 유전자(ADA2, CDC42, STING1, TBK1, WDR1), VUS 672개 중 37.75% 재분류 | **"IEI × 구조"를 다룬 가장 가까운 선행연구.** 개별 VUS 해석 도구이고, 패널 수준 농축 검정은 아니다 [근거: 초록] |
| **PFES**: Kwon … Rehm, Iqbal 2026, bioRxiv, doi:10.64898/2026.05.26.726248 | 병원성 85,321개 대 대조 130,719개를 단백질 특징 103개로 분석. 기능 범주 20개별 농축. "GOF와 LOF는 PPI 특징의 불균형 농축으로 구분된다(GOF 쪽)" | 2단계 **H2의 일반론이 이미 보고됨** [근거: 초록]. IEI 분석은 재현 성격이 된다 |
| **GLOF**: Maricato … 2026, bioRxiv, doi:10.64898/2026.06.05.729843 | 전문가가 GOF/LOF를 표기한 미스센스 112,399개(2,809 유전자, 양방향 97 유전자). Kaggle·Hugging Face 공개 | **S0의 수작업 GOF/LOF 표기를 대체할 수 있는 자원.** 표기 기준은 확인 필요 |
| Zimmermann & Urrutia 2026, *Nat Genet* Perspective, doi:10.1038/s41588-026-02763-z | 계산 구조유전체학 관점 논문(Haque 2023 저자) | 관점 논문이라 직접 경쟁은 아니다 |

그 밖의 IEI 관련 문헌은 모두 유전자 하나를 다룬 증례나 기전 연구였다(JAK1 이중 상태 AF2 모델링, *EMBO Mol Med* 2025, doi:10.1038/s44321-025-00317-0 등).

## 한계

- **키워드 기반이다.** Undermind 같은 의미 기반 다단계 검색보다 재현율이 낮을 수 있다 [추론]. 받은 범위를 넘는 결과(E1·E4·E5의 300건 이후)는 보지 않았다.
- **사람의 선별 기준.** 2차 선별 108건은 제목만 읽고 9건만 초록을 읽었다. 판단을 잘못했을 수 있다.
- **인용 추적의 시차.** Semantic Scholar 인용 수는 색인된 것만 센다. 최근 프리프린트는 빠질 수 있다.

## 파일

| 파일 | 내용 |
|---|---|
| `raw.json` | 검색별 원자료(Europe PMC 결과, S2 인용 논문) |
| `candidates.tsv` | 합친 고유 문헌 + 1차 키워드 표시 |
| `screen2.tsv` | 2차 선별 108건(이유, 제목, 초록) |
| `key_abstracts.json` | 핵심 문헌 4건의 초록 (Europe PMC / Crossref) |
