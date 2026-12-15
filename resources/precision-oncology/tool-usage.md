# 사례 논문에서 실제로 쓰인 도구

2026-12-16. [cases.md](cases.md)의 사례 중 PMC 전문을 받을 수 있는 27편에서 도구 이름이 **한 번이라도 나온 논문 수**를 셌다([scripts/tools_count.py](scripts/tools_count.py)).

**한계**: 단어 일치라 참고문헌·비교 언급도 센다(실제 사용보다 많게 나올 수 있다). 27편은 이 세션이 고른 사례이지 무작위 표본이 아니다. 면역항암제 쪽으로 쏠려 있다.

| 논문 수 /27 | 도구·방법 | 단계(tools-explainer) |
|---|---|---|
| 22 | 콕스 비례위험 모형 (R `survival`) | 10 검증 |
| 21 | TCGA / GDC | 12 자료 |
| 19 | 윌콕슨·맨-휘트니 검정 | 통계 기본 |
| 17 | R | — |
| 16 | 카플란-마이어 | 10 |
| 15 | 벤저미니-호흐베르크 / FDR | 다중검정 보정 |
| 12 | 로그순위 검정 · 로지스틱 회귀 | 10 · 9 |
| 10 | xCell | 11 디컨볼루션 |
| 9 | cBioPortal | 11·12 |
| 8 | GSEA·ssGSEA·GSVA · CIBERSORT | 8 · 11 |
| 7 | Python · DepMap/CCLE | — · 11 |
| 6 | glmnet(Lasso·Elastic Net) · 랜덤 포레스트 | 9 |
| 5 | MSigDB · RSEM · KEGG · Reactome | 8 · 3 |
| 3~4 | XGBoost, edgeR, limma, GDSC, scikit-learn, 딥러닝 틀, Seurat, OncoKB, maftools | |
| 1~2 | STAR, Salmon·kallisto, VEP·ANNOVAR, TCGAbiolinks, GO, DESeq2, GATK·MuTect, featureCounts | 1~6 전처리 |
| 0 | TIMER, Scanpy | |

**읽는 법**(추론, 위 표에서): 핵심은 **생존 분석 + 비모수 검정 + 다중검정 보정 + 공개 자료 접근**이고, 그다음이 **회귀(로지스틱·벌점)**, **세포 구성 추정**, **유전자 집합 분석**이다.
1~6단계 전처리 도구는 거의 안 나온다 — 이 사례들이 가공 자료에서 출발했기 때문이다(cases.md §1·§3).
