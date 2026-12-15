# frozen — 정답이 예측보다 나중에 오게 만든 고정

왜 이 구조인지는 [permanence-screen.md](../../permanence-screen.md) §5에 있다. 한 줄로: **오늘 예측을 잠그고, 내일 생기는 정답지로만 채점한다.**
CAGI가 쓰는 방식과 같다 — 제출 마감 뒤에 등재된 변이로만 재면 학습 변이로 성능을 재는 순환성(type 1 circularity)이 원리적으로 없다.

## 두 단계

| 파일 | 언제 | 하는 일 |
|---|---|---|
| `freeze.py` | **한 번만** | CPIC 유전자 목록(API) → GRCh38 좌표(Ensembl) → 그 구간의 AlphaMissense 점수 전수 = `predictions.tsv.gz`(동결된 예측), 오늘의 ClinVar PGx 단일염기변이 = `clinvar_baseline.tsv.gz`(채점에서 제외할 것) |
| `score.py` | 월 1회 (매달 첫 월요일) | 오늘 ClinVar − 기준선 = **새 변이**. 그 중 P/LP 대 B/LB 만으로 동결 점수의 AUC. `../log/frozen-score.tsv`에 한 줄, 새 변이 표는 `new/<날짜>.tsv.gz` |

`predictions.tsv.gz`가 존재하면 `freeze.py`는 아무 일도 하지 않는다. **다시 동결하면 자산이 사라진다.**

## 읽는 법

`../log/frozen-score.tsv` 한 줄이 한 달이다. `new_variants`가 그 달에 ClinVar가 더한 PGx 변이 수,
`auc`가 동결 시점 예측의 성적이다. 달이 쌓이면 **시간에 따른 성능 변화**가 나오고, 그게 이 자산의 결과물이다.
`new_variants`가 계속 0에 가까우면 움직임 관문에서 탈락한 것이다(§2) — 그때는 유전자 범위를 넓힌다.

## 출처와 라이선스

- ClinVar (NCBI, public domain), CPIC API, Ensembl REST.
- **AlphaMissense** (Cheng 외, Science 2023, doi 10.1126/science.adg7492) — **CC BY-NC-SA 4.0**.
  `predictions.tsv.gz`는 그 자료의 PGx 유전자 구간 부분집합이고, 같은 라이선스를 따른다. 비영리 연구 용도로만 쓴다.
