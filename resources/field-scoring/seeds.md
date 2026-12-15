# 분야 후보 목록 (씨앗 2026-12-16)

Claude 연상 금지(`field-scoring-plan.md` §3). 아래 넷에서만 긁었다. 검색 시드에 PGx·CYP·gene을 넣지 않았다.

| 씨앗 | 출처 |
|---|---|
| S1 저장소 | `fields-one-person.md` 8분야 · `permanence-screen.md` §4 · `directions.md` |
| S2 블라인드 평가 | CASP·CAPRI·CAFA·CAGI·CAMDA·BioCreative·SAMPL·D3R·DREAM·CACHE·CAMEO·FlowCAP·CSAR (검색 2026-12-16) + CCDC CSP(S1) |
| S3 명명·표준 기구 | IUBMB/JCBN(EC) · IUPAC · ICZN/ICN · IMA · WHO INN · NIST SRD (검색 2026-12-16) |
| S4 자원 목록지 | NAR Database Issue 2026: 논문 182편(신규 84·갱신 86), 컬렉션 899건 검토·96 신규·**319 URL 소실 제거** |

| # | 분야 | 씨앗 |
|---|---|---|
| F01 | 생물 분류·학명 정합 | S3 |
| F02 | 화합물 동일성·구조 표준화 | S3 |
| F03 | 온톨로지·주석 드리프트 | S4·S1 |
| F04 | 자원·도구 생존 기록 시계열 | S1·S4 |
| F05 | 변이 기능 해석(답지 관리) | S1·S2 |
| F06 | 감각 예측(후각·미각) | S1 |
| F07 | 집단 약동학 모델 큐레이션 | S1 |
| F08 | 용어·온톨로지 매핑(규제 용어) | S1 |
| F09 | 단백질 구조 예측 평가 | S2 |
| F10 | 단백질 복합체 도킹 평가(CAPRI) | S2 |
| F11 | 단백질 기능 주석 예측 평가(CAFA) | S2 |
| F12 | 결합·물성 블라인드(SAMPL·D3R·CACHE) | S2 |
| F13 | 네트워크·시스템생물 추론 평가(DREAM) | S2 |
| F14 | 생의학 텍스트마이닝 평가(BioCreative) | S2 |
| F15 | 유세포 분석 평가(FlowCAP) | S2 |
| F16 | 결정구조 예측 블라인드(CCDC CSP) | S1 |
| F17 | 계산화학 방법 벤치마크(GMTKN55 계열) | S1 |
| F18 | ADMET·분자 물성 모델 감사 | S1 |
| F19 | 효소 명명·EC 분류 | S3 |
| F20 | 광물 명명·분류(IMA) | S3 |
| F21 | 의약품 일반명(WHO INN) | S3 |
| F22 | 물성·열역학 표준 상수(NIST SRD) | S3 |
| F23 | 규제 약물안전 감시 | S1 |
| F24 | 문헌·보고 품질 메타감사 | S1 |

## 누락 보정 (2026-12-16) — 씨앗 S5 자료 저장소

왜 빠졌나: S4(NAR DB 컬렉션)에서 **카테고리 목록을 가져오려던 검색이 실패했는데 재시도하지 않았다.**
그래서 "남의 실험 원자료를 받아 내 결론을 내는" 계열이 통째로 빠졌다(사용자 지적 2026-12-16).
NAR 컬렉션은 15개 카테고리·41개 하위 카테고리, 1,613개 DB(2019) 규모이고 카테고리 전체 목록은 아직 미확보다.

| # | 분야 | 비고 |
|---|---|---|
| F25 | 공개 시퀀싱 원자료 재분석(SRA·GEO) | |
| F26 | 공개 프로테오믹스 원자료 재분석(PRIDE·PX) | |
| F27 | 재처리 판본 효과(참조유전체·주석 판본) | F03과 쌍둥이 |
| F28 | 임상시험 개인수준 자료 재분석(YODA·Vivli·CSDR) | 승인 필요 |
| F29 | 공개 코호트 재분석(NHANES·UK Biobank) | 포화 확인됨 |
| F30 | 스펙트럼·대사체 라이브러리(GNPS·MassBank·MetaboLights) | 수치 미확보 |

미해결: NAR 15개 카테고리 전체 목록, 영상·구조 원자료(EMPIAR·TCIA·OpenNeuro), 재료·결정(CSD·Materials Project), 반응(Open Reaction Database)은 아직 안 넣었다.
