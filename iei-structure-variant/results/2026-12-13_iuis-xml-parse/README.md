# 2026-12-13 · IUIS 2024 분류표를 논문 XML에서 다시 파싱 (todo 4 / B항)

```bash
python3 scripts/parse_iuis_xml.py --outdir results/2026-12-13_iuis-xml-parse
```

## 무엇이 문제였나

`scripts/parse_iuis_pdf.py`는 **OMIM 6자리를 앵커로** 표 행을 찾는다. 그래서 OMIM이 없는 행을 구조적으로 못 본다
([iei_todo.md](../../iei_todo.md) B항). 고유 유전자 476개에서 멈춰 있었고, todo 4는 "CSV가 세상에 없으니 PDF를 받아 달라"고
사용자에게 넘겨 둔 상태였다.

**그 전제가 틀렸다.** IUIS 2024 유전형 분류 논문(Poli et al., *J Hum Immun* 2025, doi:10.70962/jhi.20250003)은
**오픈액세스이고 Europe PMC에 전문 XML이 있다**(PMC12829761). XML에는 표가 구조로 들어 있어
`Genetic defect` 열을 직접 읽으면 OMIM 앵커가 필요 없다. 사용자 입력 없이 할 수 있는 일이었다.

## 결과

| | 수 |
|---|---|
| 표 | 10개 (Table 1–10, 행 658) |
| 파싱한 데이터 행 | 554 |
| 유전자 칸 (is_gene=1) | **496** |
| 기존 PDF 파싱 | 476 |

### 파싱에서 고친 것 세 가지

1. **머리글을 `<thead>`의 마지막 행에서만 읽는다.** 표 전체에서 `<th>`를 긁으면 다단 머리글이 섞여 열 번호가 어긋난다.
2. **열 위치를 고정하지 않는다.** 질환명 칸이 rowspan으로 묶이면 연속 행은 열이 밀린다
   (예: NCF1 행은 칸이 `['NCF1','608512']` 2개뿐, B2M 행은 4개, ADA 행은 5개).
   그래서 OMIM 칸을 찾고 그 왼쪽에서 **유전자 기호처럼 생긴 칸**을 역방향으로 찾는다.
3. **유전양식을 분류하려던 시도를 버렸다.** "AR or AD", "AD GOF/LOF", "XL/somatic mutations"처럼 형태가 다양해
   분류가 샜다. 유전자 기호 패턴(`^[A-Z][A-Z0-9]*...`)으로 거르는 쪽이 안정적이다.

### 중간에 스스로 만든 오류 하나 (기록용)

처음에 열 어긋남을 거르려고 `(AD|AR|XL).*`를 **접두사**로 매칭했다. 그 결과 **ADA, ADA2, ADAM17, ADAR1, ARF1,
ARHGEF1, ARPC1B, ARPC5**가 "유전양식"으로 오인돼 사라졌다. 패턴을 전체 일치로 바꿔 되살렸다.

## 남은 차이 (기존 CSV 대비)

| 방향 | 수 | 내용 |
|---|---|---|
| XML에만 | 34 | 대부분 질환 약어·별칭: `ALPS, ALPS-FAS, APDS, APLAID, CINCA, NOMID, VEXAS, CD20, CD21, STING, IL-1R1, NOLA2, NOLA3, PSEN, HMOX` 등 |
| 기존에만 | 14 | 그 별칭의 HGNC 표기: `MS4A1(=CD20), CR2(=CD21), TMEM173(=STING), NHP2(=NOLA2), NOP10(=NOLA3), FAS, FASLG, HMOX1, IL1R1, PSEN1, PLCG2` + 유전자 아님 2개(`11q23del`, `Del10p13-p14`) |

**즉 남은 차이는 구조적 누락이 아니라 이름 표기 차이다.** 기존 파이프라인은 이것을 하류의 HGNC 확정 단계
(`audit_gene_mapping.py` → `gene_mapping.tsv`)에서 해결한다.

## 여기서 멈춘 이유 — H1에 적용하지 않는다

`data/iuis_2024_genes.csv`를 **덮어쓰지 않았다.** 그 파일은 S0·S1의 입력이고, S1 패널이 H1의 모집단을 정한다.
**H1 결과를 본 뒤 패널을 바꾸면 1차 검정을 다시 정의하는 것**이다(설계: "결과를 본 뒤 정의를 바꾸지 않는다").

그래서 이 폴더는 **별도 산출물**이다. 쓰려면 다음 순서다. 전부 H1 바깥의 일이다.
1. XML 원시 기호를 HGNC로 확정한다(`audit_gene_mapping.py`와 같은 절차, 네트워크 조회 필요).
2. 늘어난 유전자가 S1 ClinVar 수집에 더하는 병원성 잔기 수를 센다.
3. 쓰려면 **사후로 표시한 민감도**로 돌리거나, 3단계 분석의 입력으로 쓴다.

## 파일

| 파일 | 내용 |
|---|---|
| `iuis_2024_genes_from_xml.csv` | 표에서 읽은 행: gene_raw, is_gene, disease, inheritance, omim, 표 제목, 소절, 칸 수, 유전자 열 위치 |
| `diff_vs_pdf_parse.tsv` | 기존 PDF 파싱 목록과의 양방향 차이 |
| `iuis_fulltext.xml` | Europe PMC 원문 XML. **git 제외**(논문 원문) |
