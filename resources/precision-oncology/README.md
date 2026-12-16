# 정밀종양학 (precision-oncology)

교수님이 주신 리뷰 논문 1편(Wolde 외 2025, *MedComm* 6:e70243)에 나온 도구를 한곳에 모아 쓸 수 있게 한 폴더. 2026-12-16 생성.

| 파일 | 내용 |
|---|---|
| [study/README.md](study/README.md) | **정련 학습 준비** — 개념 10개 시트(나올 말·원문 위치·요약 v1·재현 과제), 진도표, 원문 발췌 스크립트 |
| [tools-explainer.md](tools-explainer.md) | **처음 읽을 문서.** 13단계를 예시로 풀고 각 도구가 무슨 일을 하는 기계인지 |
| [tools-catalog.md](tools-catalog.md) | 도구 전부: 분석 단계, 하는 일, 이 컴퓨터에서 쓸 수 있는지, 링크 |
| [requirements-and-costs.md](requirements-and-costs.md) | 무거운 도구 4개의 메모리, 웹·DB·유료 서비스 가격 (출처 각주) |
| [cases.md](cases.md) | 분석만으로 학술지에 실린 사례 — 공개 자료 / 유료 자료 |
| [tool-usage.md](tool-usage.md) | 사례 논문 27편에서 실제로 쓰인 도구 빈도 — 무엇부터 익힐지 |
| [compute-options.md](compute-options.md) | WSL 메모리 늘리기, 무료 자원, 큰 메모리 임대 절차·값, 외장 GPU vs 임대, GPU 없을 때 막히는 연구 |
| [next-sessions.md](next-sessions.md) | 다음 세션 세 개(사례 수집, 같은 계열 분야 탐색, 정련식 깊은 학습)에 붙여 넣을 지시문 |
| [environment.yml](environment.yml) | 이 컴퓨터에 깔 수 있는 명령줄·R 도구 묶음 |
| 논문 정리 | [01 도구](../../bioinformatics/01_current_bioinformatic_tools_precision_oncology.md) · [02 바이오뱅크](../../bioinformatics/02_expanding_scope_genetic_studies_biobanks.md) |

## 사용법

```bash
# 환경 설치 (한 번만, 수십 분)
micromamba create -y -f resources/precision-oncology/environment.yml
# 도구 실행
micromamba run -n precision-oncology fastqc 샘플.fastq.gz
micromamba run -n precision-oncology Rscript -e 'library(DESeq2)'
```

- Python 도구(Scanpy, scikit-learn, SHAP …)는 저장소 규칙대로 `.venv`에 필요할 때 깐다 (`docs/analysis.md`).
- 웹 서비스는 링크로 열고, API가 있는 것(cBioPortal, GDC, GEO, STRING, KEGG, Reactome, PRIDE)은 스크립트에서 부른다.

## 결정 기록

- 폴더 이름은 저장소 규칙(`docs/placement.md`: 폴더 이름은 영어)에 따라 `precision-oncology`. 사용자가 부른 이름은 "정밀종양유전학".
- 한 연구에 속하지 않는 자원이라 `resources/` 아래에 두고 `_hub/precision-oncology`로 연결했다.
- 환경에서 뺀 것: Strelka(Python 2), DeepVariant(Docker), Windows 전용·GPU 필요 도구. 이유는 목록의 ❌ 칸.
