# 다음 세션에서 할 일 — iei (IEI 복합체 결합면)

**이 문서만 읽고 시작할 수 있게 쓴 인수인계.** 2026-12-13 갱신(2단계 S3~S6 완료 후).

```bash
cd /home/neojun6007/research/.worktrees/iei-structure-variant/iei-structure-variant   # 브랜치 study/iei-structure-variant
```

판정과 수치는 [iei_report.md](iei_report.md), 설계와 사전 기준은 [iei_stage2-design.md](iei_stage2-design.md),
1차 검정·민감도의 전부는 [results/2026-12-13_s5-primary/README.md](results/2026-12-13_s5-primary/README.md).

---

## 어디까지 왔나

S0~S6이 끝났다. 커밋 `99ebcaf`(S3·S4·S5), `aff1c9d`(S6). 둘 다 push됨.

**1차 검정 H1은 한 번만 돌렸고 결과를 본 뒤 정의를 바꾸지 않았다.**
공통 OR **1.391 [95% CI 1.223–1.582]**, CMH p = 4.6 × 10⁻⁷ (a/b/c/d 453/11,669/1,652/58,024).
민감도 여섯(S-a~f) 모두에서 CI가 1을 넘지 않았다. 가장 약한 것은 S-f(IEI 맥락만) 1.260 [1.057–1.502].

**사전 판정표에 없는 결과가 하나 있다.** 음성 대조(양성만 있는 잔기)가 "OR ≈ 1"이 아니라 반대 방향으로
1을 벗어났다(0.738 [0.654–0.834]). 설계 6절 3행의 편향 징후(음성 대조도 농축)는 아니다. 자동 결론을 내지 않고
근거와 뒤집히는 조건을 적어 두었다. 이 판단을 다시 검토하는 것이 S7의 핵심이다.

---

## 0. 0단계 공백 검증 — **끝났다** (2026-12-13)

Undermind 깊은검색 3건 완료. `results/2026-12-13_undermind-search/README.md`.
워크스페이스: https://app.undermind.ai/projects/3a46f9db-7a1b-48b0-92d0-0917cffeb2af

- **H1의 비교(같은 영역 + 노출도 층화)는 선행연구에 없다** (문헌 44 + 29건).
- 기존 결합면 OR은 전부 맞추지 않은 배경이다: Livesey & Marsh 2021 **1.61**, Gao 2015 **1.23**, Wong 2020 2.3–3.0.
  우리 1.391이 그 사이이고 유일하게 노출도를 맞춘 값이다.
- **H2는 Hijikata 2017의 재현이다** (GOF PPI OR 1.27 [1.04–1.54]). 새로움을 주장하지 않는다.

**검색이 찾아낸, 결과를 흔드는 선행연구 둘 — 둘 다 이미 대응했다:**
1. **Gress 2017**(구조 템플릿 수를 맞추면 농축이 사라진다) → R5로 직접 통제: **OR 1.424 [1.244–1.631]**,
   사라지지 않고 커진다. Breslow–Day p도 8.9 × 10⁻⁶ → 0.074.
2. **Hijikata 2017**(GOF의 더 강한 자리는 분자 내 도메인–도메인 결합면 OR 2.0) → 우리 `iface_protein`은
   상대 사슬을 요구해 그것을 정의상 못 본다. **설계 7절 한계에 추가했다.**

## 0-b. S8 실험 구조 RSA — **끝났다** (2026-12-13)

R6(노출 층 한정 효과)이 AF 단량체 RSA의 산물인지 봤다. **유지된다**: OR 비 1.416 [1.092–1.836], p 0.0087
(AF 판 1.524). H1도 1.384 [1.216–1.574]로 그대로다. 자세한 수치 `results/2026-12-13_s8-experimental-rsa/README.md`.
→ 결론 확정에서 사후 A("노출 잔기에 한정, 실험 RSA로 재현")를 붙인다.

## 0-c. S7 결론 확정 — **끝났다** (2026-12-13). 결론 문장은 `iei_report.md` 맨 위 절

사후 확인 R7–R9를 돌렸다: `scripts/s7_close.py` → `results/2026-12-13_s5-primary/s7_close_log.txt`, `s7_close.json`, `s7_close_per_gene.tsv`.

| 항목 | 결과 | 결정 |
|---|---|---|
| 2. 확인 모형 | **R7 유전자 군집 부트스트랩(2,000회)**: H1 1.391 [1.158–1.626], OR≤1 0.0005 · R6(AF) 1.524 [1.110–2.118] · R6(실험 RSA) 1.416 [1.039–1.948] | 수렴 안 한 모형 대신 이것을 CI로 쓴다 |
| 4. 효과 크기 | **R8** 기여 층 282개: P(병원성\|결합면) 3.74% 대 2.77%, MH 위험차 0.89%p. 부트스트랩 OR ≥ 2.08은 0회. 병원성 vs 양성만 1.835, 부트스트랩 [1.350–2.447], ≥2.08 19.8% | 결합면 위치 단독은 ACMG 베이즈 틀 supporting(2.08)에 못 미친다. 출처 Tavtigian 2018 PMID 29300386, doi:10.1038/gim.2017.210 — 본문 확인: $O_{PSu}=2.08$ |
| 3. 이질성 | **R9** 병원성 ≥10이고 결합면·비결합면이 다 있는 44유전자: OR>1 27, <1 17, 중앙값 1.307 (IQR 0.717–2.509) | 공통 OR은 사전 등록 주 결과로 유지하고, 유전자별 분포를 함께 보고한다. 패널 수준 경향이지 유전자 규칙이 아니다 |
| 1. 음성 대조 | **S9(2026-12-14)**: gnomAD 미스센스 AC≥1 OR 0.869 [0.840–0.899], AF≥1e-5 0.879, AF≥1e-4 0.784 — 셋 다 고갈 | **제약**으로 닫음. 돌연변이율·커버리지 교란은 남음. `results/2026-12-14_s9-gnomad/README.md` |

**문서 반영 완료:** report 맨 위 절, s5 README(S-h·R7–R9), 설계 변경 기록, explainer.

**다음 후보:** 2절 선택지 a(빠진 9유전자) → **S10, Actions 재실행 중**(첫 실행은 EBI 연결이 끊겨 1/9만 받음 · `results/2026-12-14_s10-long-proteins/RULES.md` 변경 이력). 2-b(분자 내 결합면) → **S11 끝남**(T1 부트스트랩 CI가 1을 포함, H1 불변 · `results/2026-12-14_s11-intramolecular/README.md`). gnomAD 음성 대조는 S9로 끝남.

## 1. S7 — 검토와 결론 확정

설계 5절의 마지막 단계다. 서브에이전트는 훅이 막으므로 **직접** 스크립트와 결과를 다시 읽어 검토한다.

**사후 확인 R1–R5는 2026-12-13에 끝냈다** (`results/2026-12-13_s5-primary/` "S7 검토"). 남은 것은 결론 확정이다.

검토할 때 특히 볼 것:
1. **음성 대조 해석.** R1에서 "ClinVar 기록 있음" 자체는 결합면과 무관했다(OR 0.977 [0.893–1.068], p 0.62).
   설계가 지목한 편향 기전은 배제됐다. 그래도 양성 변이 고갈이 **제약인지 확인 편향인지는 [모름]** 으로 남아 있다.
   가릴 방법이 있는지 판단한다.
2. **확인 모형 두 판이 모두 수렴하지 않았다**(`VB fitting did not converge`, `MLE failed to converge`).
   값은 CMH와 일치(1.393 / 1.399)하지만 CI는 쓰지 않았다. 1차 판정은 CMH(닫힌 형태)만으로 냈다.
   더 나은 확인 모형이 필요한지 판단한다(예: 유전자 단위 집계, 조건부 로지스틱, Firth).
3. **Breslow–Day p = 8.9 × 10⁻⁶ — 층 이질성.** 공통 OR 1.4는 이질적인 층의 평균이다.
   H3 탐색에서 범주별로 0.818(세포·체액 면역결핍)에서 2.108(보체 결핍)까지 벌어진다.
   "평균 OR 하나"를 주된 결과로 보고하는 것이 맞는지 판단한다.
4. **효과 크기.** OR 1.4는 통계적으로 분명하지만 변이 해석을 가를 크기가 아니다. 결론 문장이 이 한계를 넘지 않는지.

## 2. 아직 안 한 것 — 선택지

| | 할 일 | 왜 |
|---|---|---|
| 0 | **IUIS 목록 갱신 적용** — XML 파싱으로 496유전자를 읽어 뒀다(`results/2026-12-13_iuis-xml-parse/`). HGNC 확정 → S1 재수집까지 가면 패널이 커진다. **H1에는 적용하지 않는다**(사후 재정의가 된다). 3단계 입력이나 사후 민감도로만 |
| a | AF RSA가 없어 빠진 9유전자(`ATM BRCA2 ERCC6L2 FAT4 KMT2A KMT2D LRBA PRKDC RANBP2`, R 잔기 10,590) | 2,700 aa 초과로 AF DB가 단일 PDB를 안 준다. CIF나 단편(F1·F2…)을 받아야 한다. 설계가 S4를 "이미 받은 구조"로 한정했으므로 범위 확장이다 |
| b | S1에서 제외된 33개 전사체(레코드 807) 서열 정렬로 되살리기 | KMT2A, KDM6A, FAT4 등. 대부분 양성 잔기 쪽 |
| c | IUIS 누락 31개 행(OMIM 없음) | 파서가 구조적으로 못 본다. 사용자 작업 4번 |
| d | D1(복합체별 결합면–변이 지도) | 설계 2절의 기술적 산출. 검정 없음 |

**어느 것도 H1 판정을 막지 않는다.** a는 결과를 바꿀 수 있는 유일한 항목이다([모름]).

## 2-b. 남은 선택지 — 분자 내 결합면 (새로 생긴 것)

Hijikata 2017 때문에 생긴 항목이다. `iface_homo`는 **같은 UniProt의 다른 사슬**이고, 분자 내
도메인–도메인 접촉은 전혀 계산하지 않았다. 하려면 S3에서 **같은 사슬 안, 서열상 먼 잔기끼리의 접촉**을
새로 계산해야 한다(예: 서열 간격 ≥ 20잔기, 중원자 ≤ 4.5 Å). 1차 정의는 고정이므로 **사후 민감도**로만 쓴다.

## 3. 사용자가 해야 하는 것 (대신 할 수 없음)

**거의 없다.** 2026-12-13에 정리했다.
- **3번(Undermind):** 연결 완료, **검색까지 끝났다**(위 0번). 더 할 것 없음.
- **4번(IUIS 508 목록):** 사용자 몫이 아니었다. 논문이 오픈액세스고 XML에 표가 있어 Claude가 파싱했다.
- **1·2번(셸 설정):** 안 해도 모든 분석이 절대경로로 돈다. 사용자가 직접 환경을 켤 때만 필요하다.

---

## 이 세션에서 하지 말 것

- **1차 검정을 다시 정의해 돌리지 않는다.** H1은 한 번 돌렸고 그 수치가 판정이다. 새 분석은 사후로 표시한다.
- **다른 연구 파일을 건드리지 않는다.** 커밋 전에 `git status`가 `iei-structure-variant/` 아래만 보이는지 확인한다.
- main으로 merge하지 않는다. push는 `study/iei-structure-variant`로만.
- 서브에이전트(Agent/Task)는 훅이 막는다. `web-fetch`만 예외다.

## 다시 돌리는 명령 (전부 절대경로 환경)

```bash
# S3 결합면 (4.5 Å 1차 · 297초) — 원자료 data/pdb_cif, data/pdb_sifts 는 git 제외
~/micromamba/envs/bioinfo-py/bin/python scripts/s3_residue_interfaces.py compute \
    --sel results/2026-12-13_s2-complex-selection --outdir results/2026-12-13_s3-residue-interfaces
# S4 단량체 RSA (72초)
~/micromamba/envs/bioinfo-py/bin/python scripts/s4_monomer_rsa.py \
    --fasta results/2026-12-13_s1-clinvar-panel/uniprot_canonical.fasta \
    --outdir results/2026-12-13_s4-monomer-rsa
# S5 1차 검정 + 대조
~/micromamba/envs/bioinfo-py/bin/python scripts/s5_primary_test.py \
    --s1 results/2026-12-13_s1-clinvar-panel --s3 results/2026-12-13_s3-residue-interfaces \
    --s4 results/2026-12-13_s4-monomer-rsa \
    --rag results/2026-12-12_rag-complex-contacts/residue_contacts.tsv \
    --outdir results/2026-12-13_s5-primary
# S6 민감도 (S-a는 S3를 --cutoff 4.0 / 5.0 으로 먼저 다시 계산해야 한다)
~/micromamba/envs/bioinfo-py/bin/python scripts/s6_sensitivity.py \
    --s5 results/2026-12-13_s5-primary --s1 results/2026-12-13_s1-clinvar-panel \
    --s3 results/2026-12-13_s3-residue-interfaces --s4 results/2026-12-13_s4-monomer-rsa \
    --s3-alt 4.0=results/2026-12-13_s3-residue-interfaces-cutoff40 \
             5.0=results/2026-12-13_s3-residue-interfaces-cutoff50 \
    --outdir results/2026-12-13_s5-primary
```

환경은 공용 micromamba `bioinfo-py`(biotite 2.0.0, statsmodels 0.15.0). 저장소 `.venv`에는 biotite가 없다.
`results/2026-12-13_s5-primary/analysis_residues.tsv`는 git 제외이고 S5 명령이 다시 만든다.
