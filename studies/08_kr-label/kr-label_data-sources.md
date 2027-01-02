# kr-label 자료 수집처

부작용 자료를 어디서 어떻게 받는지 모았다. 2027-01-02에 정리했다. 많은 양을 모으는 일은 DB 형식이 확정된 뒤에 시작한다(사용자).

「확인」은 어디까지 직접 봤는지다. 「자료」는 실제 자료를 받아 봄, 「응답」은 프로그램으로 물어 답이 오는 것만 확인함, 「소개」는 소개 글이나 논문만 읽음이다.

## 1. 국내

| 수집처 | 얻는 것 | 받는 방법과 조건 | 확인 |
|---|---|---|---|
| [식약처 제품 허가정보 API](https://www.data.go.kr/data/15095677/openapi.do) | 허가사항 전체 글, 품목기준코드, 성분 코드, 변경일. **우리 DB의 바탕** | 인증키 필요(있음). 하루 10,000회 | 자료. 172개 제품 받음 |
| [e약은요 API](https://www.data.go.kr/data/15075057/openapi.do) | 일반의약품의 쉬운 설명. 부작용 칸이 있음 | 인증키 필요. 이용 제한 없음 | 소개 |
| [DUR 품목정보 API](https://www.data.go.kr/data/15059486/openapi.do) | 함께 쓰면 안 되는 약, 임부와 연령 금기 등. 부작용 비율은 아님 | 인증키 필요. 이용 제한 없음 | 소개 |
| [안전관리원 실마리정보 알리미](https://nedrug.mfds.go.kr/bbs/3) | 허가사항에 새로 반영된 부작용 신호 | 로그인 없음. 사이트가 대량 수집을 막으므로 필요한 것만 받는다 | 자료. 36건 받음 |
| [증상별 이상사례 보고현황](https://www.data.go.kr/data/15089543/fileData.do) | 연도별로 많이 보고된 증상 10줄 | 로그인 없이 CSV | 소개 |
| KAERS 원시자료 | 보고 한 건 한 건 | 안전관리원에 신청하고 심의를 받아야 함. 조건은 [제목 해석](/research/kr-label/kr-label_discussion.md) 3절 | 가상 샘플만 |

## 2. 비율을 채울 수 있는 외국 자료

| 수집처 | 얻는 것 | 받는 방법과 조건 | 확인 |
|---|---|---|---|
| [ClinicalTrials.gov API](https://clinicaltrials.gov/data-api/api) | 임상시험별 부작용 표. 시험군마다 생긴 사람 수와 전체 사람 수 | 인증키 없음. 프레가발린은 결과가 올라온 시험이 170건. 프레가발린 시험 한 건은 5%를 넘은 부작용만 올림 | 응답 |
| [DailyMed](https://dailymed.nlm.nih.gov/dailymed/app-support-web-services.cfm) | 미국 라벨 전체 글. 임상시험 표에 이 약과 위약의 비율 | 인증키 없음 | 자료. 라벨 3개의 수치 확인 |
| [openFDA 라벨 API](https://open.fda.gov/apis/drug/label/) | 미국 라벨을 항목별로 나눈 글 | 인증키 없이 답이 옴. 횟수 제한은 (모름) | 응답 |
| [PubMed](https://pubmed.ncbi.nlm.nih.gov/) | 논문 초록 | 인증키 없음 | 자료 |
| [Europe PMC](https://europepmc.org/RestfulWebService) | 논문 검색과 공개 전문 | 인증키 없음. 전문은 공개된 논문만 | 자료. 유사 논문을 모으는 데 쓰는 중 |

## 3. 이미 정리된 외국 부작용 자료

비교하거나 MedDRA 번호를 참고할 때 쓴다. 전체 47개는 [기존 자료 보고서](/보고서/kr-label/기존자료_보고서/기존자료_보고서.md)에 있다.

| 수집처 | 얻는 것 | 이용 조건 | 확인 |
|---|---|---|---|
| [OnSIDES](https://github.com/tatonetti-lab/onsides) | 미국, 영국, 유럽, 일본 라벨 41,119개의 부작용. 비율 없음 | CC BY 4.0 | 자료 |
| [FarmaTox](https://doi.org/10.5281/zenodo.25165131) | 스페인 허가사항의 부작용과 빈도 구간 | CC BY 4.0 | 자료 |
| [유럽 시점별 자료](https://github.com/mauriziosessaku/UnionRegister_SmPCs_Database) | 유럽 1,479개 제품의 부작용과 라벨에 오른 날짜. 비율 없음 | 표시 없음. 쓰기 전에 확인 필요 | 자료 |
| [TAC 2017](https://pubmed.ncbi.nlm.nih.gov/29381145) | 사람이 표시한 미국 라벨 200개 | 자료의 조건은 (모름) | 자료 |
| [CT-ADE](https://github.com/ds4dh/CT-ADE) | 임상시험의 부작용 15,640건, 약 2,497개 | MIT | 소개 |
| [SIDER 4](https://pubmed.ncbi.nlm.nih.gov/26481350) | 약 1,430개의 부작용. 쌍의 39%에 빈도 | (모름). 사이트가 자동 수집을 막음 | 소개 |

## 4. 부작용 이름을 맞추는 용어집

| 수집처 | 얻는 것 | 조건 | 확인 |
|---|---|---|---|
| [MedDRA](https://www.meddra.org) | 부작용의 표준 이름과 번호 | 구독 신청 필요. 비영리 무료 등급은 확인하지 못함 | 신청 전 |

## 5. 모으는 순서

사용자가 말한 순서다. 아직 시작하지 않았다.

1. 항목 조사 자동 작업이 끝난다.
2. DB 형식을 확정한다.
3. 식약처 허가사항을 많이 모은다.
4. 식약처에 수치가 없는 부작용은 개별 논문을 찾아 정리한다. 그 값을 어떻게 표시할지는 [DB 형식 논의](/보고서/kr-label/db-format/kr-label_db-format_discussion.md)에서 논의한다.
