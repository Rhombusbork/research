# 확정된 사실 — 유전형 호출 층 (방향 C)

작성 2026-12-10. 계획은 [../PROGRAM_pgx_capability.md](../PROGRAM_pgx_capability.md).
이 폴더는 보류됐던 [01_pgx_starallele_benchmark/](../01_pgx_starallele_benchmark/)를 **역량 훈련 목적으로** 다시 세운 것이다. 신규성이 아니라 재현이 목적이므로 과거 폐기 사유(⑤⑥ 선행연구 존재)는 이제 걸림돌이 아니다.

## 재현 대상

Gros-La-Faige et al. 2026, Clin Pharmacol Ther 120(2):520-530. 상세는 [../../resources/lit-sweep/round2/candidates.md](../../resources/lit-sweep/round2/candidates.md) A2.

| 항목 | 확인값 |
|---|---|
| 코드 | `marcglf/benchmark-star-allele-callers` — **25파일, 7.88 MB, 라이선스 없음, push 2025-12-30** (2026-12-10 GitHub API) |
| 공개된 입력 목록 | `file/1KG_cram_list.txt`, `file/get-rm_samples.txt`, `file/Final_dat_success_mark.position38.zip`, 헤더 파일 |
| 규모 | 도구 5종 · 유전자 10개 · GeT-RM **88시료** |
| 공개 수치 (디플로타입 일치율) | **Aldy 86.1% · PyPGx 85.5% · ursaPGx 83.0% · PharmCAT 77.1%** |
| CYP2D6 단독 | ursaPGx(Cyrius) **97.7%** |
| 표현형 일치율 | **83.7% (441/527)** |
| 저자 명시 한계 | ① 모든 도구가 **GeT-RM으로 개발됨(순환)** ② SV가 88시료에 없음 ③ 롱리드·엑솜·패널 미시험 ④ **UGT1A1 제외** — `rs3064744`가 indel 정규화 때문에 부르기 어렵다 |

## 도구 상태 (2026-12-10 GitHub API 실측)

| 도구 | 별 | 라이선스 | 마지막 push | 크기 |
|---|---|---|---|---|
| PharmCAT | 204 | MPL-2.0 | 2026-12-09 | 45.6 MB |
| PyPGx | 99 | MIT | 2026-12-04 | 234.5 MB |
| Aldy | 78 | NOASSERTION | 2026-11-17 | 28.1 MB |
| DRAGEN | — | **상용** | — | 제외 |
| ursaPGx / Cyrius | [모름] | [모름] | [모름] | C1에서 확인 |

## 이 층의 선행연구 (중복을 피하기 위해 기록)

- All of Us 롱리드 연구가 HPRC∩1KGP **40시료**로 어셈블리 호출을 수행 — 숏리드 합의와 95% 일치, CYP2D6 하플로타입 1,008개 중 불일치 90건
- deCYPher (bioRxiv 2025-10, `10.1101/2025.10.13.681303`) — HPRC 2년차 **232 어셈블리**, CYP2D6 하플로타입 464개 중 66개(14.2%)가 SV·하이브리드. **미심사**
- → C4의 변형은 "새로 한다"가 아니라 "이들이 한 것을 내 손으로 다시 하고 한 칸 바꾼다"다
