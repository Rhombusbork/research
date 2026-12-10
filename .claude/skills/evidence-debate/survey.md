# 선행 조사: 토론·비판 프레임워크 (2026-12-10)

검색: WebSearch 6회(Claude 스킬 / Toulmin 논증 / claim verification / argument mapping / multi-agent debate / 캘리브레이션). 저장소 존재·활성도는 GitHub API와 PyPI JSON으로 직접 확인.

## Claude 스킬 (비판 전용, 증거 조회 없음)

| 이름 | 저장소 | 스타 | 최근 커밋 | 절차 | 외부 증거 요구 |
|---|---|---|---|---|---|
| the-fool | Jeffallan/claude-skills (MIT) | 12,645 | 2026-12-09 | 입장 추출→steelman→모드 선택→3~5개 공격→종합+신뢰도 | 없음. 사용자가 제시한 증거만 감사 |
| adversarial-thinking | fullo/claude-adversarial-thinking (MIT) | 0 | 2026-04-07 | 사용자 선(先)추론 100~150단어 강제→분류→기법 3개→질문만 출력(답 없음) | 없음 |
| critical-thinking | spitoglou/fabric-claude-skills | 미확인 | 미확인 | 편향 탐지·주장 평가 | 미확인 |

세 스킬 모두 **외부 문헌·데이터 조회를 절차에 넣지 않는다**(the-fool, adversarial-thinking은 문서 본문 확인). 사용자가 요구한 "실제 데이터·사례 기반"은 이들로 충족되지 않는다. [근거: 위 두 스킬 문서 본문]

## 연구용 파이프라인 (증거 조회는 있으나 토론용 아님)

| 이름 | 저장소 | 스타 | 최근 커밋 | 쓸 부분 |
|---|---|---|---|---|
| MALLM (EMNLP 2025 demo) | Multi-Agent-LLMs/mallm (Apache-2.0) | 73 | 2026-10-10 | 토론 프로토콜·결정 규칙 144종 비교 |
| ClaimCheck (arXiv 2510.01226) | idirlab/claimcheck | 6 | 2025-07-07 | 쿼리 계획→검색→요약→합성→판정 단계 분리 |
| EMULATE (arXiv 2505.16576) | qqqube/EMULATE | 1 | 2025-08-20 | 반복 검색-검증 루프 |
| aiFactCheck (arXiv 2511.03217) | AndriiLata/aiFactCheck | 3 | 2025-07-06 | KG 1차 → "정보 부족"일 때만 웹 폴백 |
| llm_argumentation | do-ald533/llm_argumentation | 0 | 2026-03-14 | 논증 성분·관계 그래프 추출 |
| toulmini | PyPI 1.0.0 | — | — | Toulmin 7성분 4단계 체인 |
| Argdown | argdown.org (MIT, KIT DebateLab) | — | — | 논증 맵 텍스트 문법, VS Code 확장 |

스타 0~6개 저장소는 사실상 유지보수되지 않는다. 설치 대상이 아니라 **설계 참고**로만 쓴다. [근거: GitHub API 응답, 2026-12-10]

## 캘리브레이션
KalshiBench(arXiv 2512.16030)는 프런티어 모델 5종(Claude Opus 4.5, GPT-5.2, DeepSeek-V3.2, Qwen3-235B, Kimi-K2) 전부에서 체계적 과신을 보고한다. 별도 논문(arXiv 2506.00723)은 인간 예측값이 학습·검색으로 유출돼 벤치마크가 부풀 수 있다고 경고한다. → 예측 명제에는 수치 확률 대신 **기저율 + 뒤집히는 조건**을 쓴다. [근거: 두 논문 요지, 본문 전체 미확인]

## 결론
기존 것 중 그대로 쓸 수 있는 것은 없다. 설치 없이, 비판 구조(the-fool·adversarial-thinking) + 단계 분리형 증거 조회(ClaimCheck) + 논증 구조(Toulmin)를 이 저장소의 근거 꼬리표 규칙에 맞춰 합쳐 `evidence-debate` 스킬로 작성했다.

## 출처
- https://github.com/Jeffallan/claude-skills · https://github.com/fullo/claude-adversarial-thinking
- https://github.com/Multi-Agent-LLMs/mallm · https://arxiv.org/html/2509.11656v3
- https://github.com/idirlab/claimcheck · https://www.arxiv.org/pdf/2510.01226
- https://github.com/qqqube/EMULATE · https://arxiv.org/pdf/2505.16576v2
- https://github.com/AndriiLata/aiFactCheck · https://arxiv.org/html/2511.03217v1
- https://github.com/do-ald533/llm_argumentation · https://pypi.org/project/toulmini/ · https://argdown.org/
- https://arxiv.org/pdf/2512.16030 · https://arxiv.org/html/2506.00723v1
