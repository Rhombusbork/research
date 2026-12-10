# 유전체 × AI 연구의 구조 지도 — 측정 기록

결과물: [patterns.md](patterns.md) 구조 지도 · [directions.md](directions.md) 시작할 세 방향과 각 방향의 첫 관문.
이 파일은 **어떻게 쟀는지와 다시 돌리는 방법**만 담는다.

## 왜 이 방식인가

이 저장소의 이전 탐색은 두 가지였다. 도구를 축별로 파기([../ai-genomics-tools/](../ai-genomics-tools/)), 주제 후보를 공격해 죽이기([../../research-topics.md](../../research-topics.md)).
둘 다 **개별 대상**을 봤다. 이번에는 대상이 아니라 **설계의 분포**를 본다. 모집단을 정의하고, 무작위 표본을 전부 읽고, 축으로 코딩해 교차표를 낸다.

## 절차

```
1. corpus.py   Europe PMC 검색 → 모집단 전량 (초록 포함)
2. sample.py   제목 정규화 중복 제거 → 무작위 표본 추출 (seed 고정) → 판독용 출력
3. (수작업)    표본 전부 초록 판독 → data/codes.tsv 에 축별 코딩
4. analyze.py  분포·교차표·Wilson 95% 구간
5. signals.py  모집단 전체 신호어 비율 (표본 결과를 모집단 규모로 확인)
6. slice.py    전공 교차 슬라이스 (약물유전체·약동학·인과추론)
7. exemplars.py 패턴별 대표 논문의 존재·학술지·피인용 확인
```

재현:

```bash
cd resources/ai-genomics-patterns
python3 -I scripts/corpus.py data/corpus_<날짜>.tsv <종료일>
python3 -I scripts/sample.py data/corpus_<날짜>.tsv 200 20261210 data/sample200.tsv
python3 -I scripts/sample.py --show data/sample200.tsv 0 25 600   # 판독용
python3 -I scripts/analyze.py data/codes.tsv data/sample200.tsv
python3 -I scripts/signals.py data/corpus_<날짜>.tsv
python3 -I scripts/slice.py data/corpus_<날짜>.tsv pgx 26
python3 -I scripts/exemplars.py data/exemplar_queries.tsv
```

## 모집단 정의 (2026-12-10 실행)

제목·초록에서 **AI 용어 ∩ 유전체 용어**, `FIRST_PDATE:[2023-01-01 TO 2026-12-10]`.

- AI 용어: LLM·기초모델·에이전트 계열 + 생물 기초모델 이름(AlphaGenome, Enformer, Borzoi, Evo 2, Nucleotide Transformer, DNABERT, HyenaDNA, scGPT, Geneformer, AlphaMissense). **일반 딥러닝(CNN 등)은 넣지 않았다.**
- 유전체 용어: genom\*, transcriptom\*, single-cell, scRNA-seq, GWAS, genome-wide, genetic variant, variant effect, pharmacogenom\*, epigenom\*, gene expression, DNA sequence, regulatory sequence, mendelian randomization, polygenic.
- 결과: hitCount **3,645** → 제목 정규화 중복 제거 **3,278**(2023~2026, 프리프린트 47%). 전체 검색식은 [scripts/corpus.py](scripts/corpus.py)에 있다.

## 코딩 규칙 (data/codes.tsv)

| 열 | 값 | 판정 기준 |
|---|---|---|
| `study` | BUILD / SUBJ / USE / INTERP / DISC / INCID / HUMAN / OFF | 논문의 기여가 **무엇에 대한 주장**인지. 새 모델·도구 = BUILD, 기존 모델의 성능·한계 = SUBJ, 생물·임상 결론 = USE, 모델 내부 = INTERP, 리뷰·전망 = DISC, AI가 부수적 = INCID, 사람 대상 = HUMAN, 오탐 = OFF |
| `func` | PRED / ANNOT / EMBED / EXEC / GEN / QA | AI가 실제로 계산하는 것 |
| `contrib` | METHOD / EVAL / FINDING / RESOURCE / REVIEW / SURVEY | 산출물의 종류 |
| `valid` | V0~V5 | V0 없음, V1 자체 분할, V2 외부 정답지(남이 만든 큐레이션·가이드라인), V3 직교 실측(모델이 학습하지 않은 측정 양식), V4 전향 실험(예측을 받아 새로 수행), V5 전문가 판정·사용자 연구 |
| `layer` | SEQ / TX / PROT / CLIN / CANCER / MICRO / POP / TEXT / MULTI / OTHER | 입력 데이터 층 |
| `model` | DNALM / PLM / SCFM / LLM / AGENT / DLGEN / PATH / MULTI / OTHER | 돌린 모델 종류 |
| `org` | HU / MI / AG / MO / MX / NA | 생물 (사람·미생물·농업·모델생물·혼합·해당없음) |

판정이 갈린 5편은 초록 원문의 검증 관련 문장을 다시 뽑아 고쳤다(idx 21·36·85·106·149). 미해결 1편은 `V?`(초록 없음, idx 169).

## 커밋하지 않는 것

`data/corpus_2026-12-10.tsv`(6.5 MB, 초록 전문)는 커밋하지 않는다. 대신 초록을 뺀 `data/corpus_meta_2026-12-10.tsv`(740 KB)를 올린다. 모집단은 위 검색식으로 언제든 다시 받을 수 있다.

## 알려진 한계

[patterns.md 6절](patterns.md#6-한계)에 있다. 가장 큰 것은 **초록만 읽었다**는 점과 **arXiv가 빠졌다**는 점이다.
