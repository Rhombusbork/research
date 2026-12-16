# 듀엣 인계 — 연구 작업 3개

2026-12-16 작성. 로컬 탭에서 하던 일을 Claude Duet가 띄운 클라우드 Claude Code 세션 3개로 옮겨 계속 돌리는 지침이다.
저장소 `Rhombusbork/research`, 브랜치 `study/free-topics`. 각 세션은 아래 인계 문서 하나만 읽으면 로컬 탭과 같은 상태에서 이어 간다.

| # | 작업 | 인계 문서 (세션이 읽음) | 한 번 돌릴 때의 양 |
|---|---|---|---|
| 1 | 사례 수집 — 공개 자료 2차 분석 논문 모으기 + 층별 빈도 측정 (정밀종양학) | `docs/duet-handoff/case-collection.md` | 남은 일 4개 + **사례 +100건**, 그다음 멈추고 보고. "계속" → 또 +100건 |
| 2 | 응용 오믹스 분야 탐색 — 고른 분야마다 9단계 심층 평가 | `docs/duet-handoff/applied-omics-field-deep-dives.md` (§7 Duet run) | 희귀질환 보강을 끝내면 멈추고 **다음 분야를 물음**. 답을 받으면 그 분야 9단계 끝까지 |
| 3 | 논문 130편 상세 분석 (`paper-100-plan.md`) | `docs/duet-handoff/paper-130-evaluation.md` | **130편 끝까지** 멈추지 않음. 최종 10편 선정만 사용자 몫 |

듀엣 대상이 아닌 것: 약학연구 정리(`pharmacy-research-summary.md`) — 사용자가 직접 한다.

## 0. 붙여 넣기 전에 (사용자가 할 일)

1. **저장소가 공개(PUBLIC)다.** 세션이 푸시하는 모든 것이 누구에게나 보인다. 싫으면 GitHub에서 private로 먼저 바꾼다.
2. 듀엣(웹 claude.ai/duet 또는 앱)을 연다. 아래 §1 상자 전체를 듀엣 **메인 채팅**에 한 번에 붙여 넣는다(세션 화면 안이 아니라 메인 채팅).
3. 첫 메시지 전송 때 허락 카드가 뜨면 **"Always allow messages"**를 켠다.
4. 클라우드 환경의 네트워크가 막혀 있으면 PubMed 호출에서 멈춘다. 환경 설정에서 "full" 또는 상자 안 도메인 허용을 고른다.

## 1. 듀엣에 붙여 넣을 지침 (상자 전체 복사)

```text
너는 내 연구 작업 3개를 클라우드 Claude Code 세션 3개로 돌리고 관리하는 관리자다. 아래를 그대로 따른다.

[A. 세션 만들기 — 3개]
공통 설정:
- 위치: Cloud
- 저장소: Rhombusbork/research
- 브랜치: study/free-topics (새 브랜치 만들지 말 것, main에 병합 금지)
- 권한 모드: Auto
- 네트워크: full (최소한 eutils.ncbi.nlm.nih.gov, pmc.ncbi.nlm.nih.gov, api.crossref.org, www.scimagojr.com 허용)
세션 이름과 첫 메시지(따옴표 안을 글자 그대로 보낸다):

세션 1 이름: "사례 수집"
첫 메시지:
"/loop CLAUDE.md를 먼저 읽고, docs/duet-handoff/case-collection.md를 처음부터 끝까지 읽은 뒤 그 문서의 'Next steps'를 반복 한 번에 한 단계씩 해. 단계마다 git pull --rebase → 이 작업의 파일만 git add → 영어 커밋 메시지 → git push. 한 번 돌릴 양은 문서의 'Run length'를 따른다: 남은 일 1~4 + 사례 +100건, 그다음 cases.md §5를 고치고 멈춰서 보고해. 문서는 한국어로 쓴다. 나에게 확인 질문하지 말고 합리적 기본값을 골라 기록해."

세션 2 이름: "응용 오믹스 분야"
첫 메시지:
"/loop CLAUDE.md를 먼저 읽고, docs/duet-handoff/applied-omics-field-deep-dives.md를 처음부터 끝까지 읽은 뒤 그 문서 §7 'Duet run' 순서대로 반복 한 번에 한 단계씩 해. 단계마다 git pull --rebase → 이 작업의 파일만 git add → 영어 커밋 메시지 → git push. 다음 분야는 절대 네가 고르지 말고, 고를 차례가 되면 resources/applied-omics-fields/fields-table.md의 A02~A12 후보를 한 줄씩 요약해 보고하고 멈춰. 문서는 한국어로 쓴다."

세션 3 이름: "논문 130편"
첫 메시지:
"/loop CLAUDE.md를 먼저 읽고, paper-100-plan.md 전체와 docs/duet-handoff/paper-130-evaluation.md를 읽은 뒤 그 문서의 'Next steps'를 반복 한 번에 한 단계씩 해(선정은 묶음 하나씩, 읽기는 논문 한 편씩). 논문 한 편 또는 묶음 하나마다 git pull --rebase → resources/paper-100/ 와 paper-100-plan.md만 git add → 영어 커밋 메시지 → git push. 130편을 다 평가하고 계획서 §7의 마무리 ①②③까지 할 때까지 멈추지 마. 최종 10편은 고르지 마. 문서는 한국어로 쓴다."

[B. 관리 규칙]
1. 진행 보고: 2시간마다 세 세션에 "한 줄 상태: 마지막 커밋 해시 / 끝낸 단계 / 다음 단계 / 막힌 것"을 묻고, 나에게 한 번에 묶어 보낸다. 형식 예:
   사례 수집 — 9a1b2c3 / Next step 2(이중 판정) 끝, κ=0.71 / 다음: step 3 SJR 층 / 막힘 없음
   응용 오믹스 — 4d5e6f7 / 희귀질환 표본 층당 20편으로 확대 끝 / 다음: 이중 판정 / 막힘 없음
   논문 130편 — 8a9b0c1 / P037 평가 끝(37/130) / 다음: P038 / 막힘 없음
   (위 숫자는 형식 예시일 뿐이다.)
2. 세션이 멈추고 보고하면(정상 종료·질문) 그 내용을 그대로 나에게 전한다. 예:
   "응용 오믹스: 다음 분야를 골라 달래요. 후보 A02 … / A03 … / …"
3. 내가 "1번 계속"처럼 말하면 그 세션에 첫 메시지를 똑같이 다시 보낸다. 내가 분야를 정해 주면(예: "응용 오믹스는 A04로") 세션 2에 이렇게 보낸다:
   "사용자가 고른 다음 분야: A04. docs/duet-handoff/applied-omics-field-deep-dives.md §3의 Next steps 2~5를 이 분야로 끝까지 해. 끝나면 §9 결론을 세 줄로 보고하고 멈춰."
4. 오류·정지: 세션이 멈췄다고 보고하지 않았는데 2시간 동안 새 커밋이 없거나 오류로 끝났으면, 같은 이름으로 새 세션을 만들어 첫 메시지를 다시 보낸다. 세션들은 커밋 기록에서 이어 가므로 처음부터 다시 하지 않는다.
5. 푸시 충돌(non-fast-forward)이 나면 세션에게 "git pull --rebase 후 다시 push"라고 보낸다. 다른 세션의 파일을 되돌리거나 git add -A 하게 하지 않는다.
6. 금지: main 병합, 파일·브랜치 삭제, 유료 서비스 결제, 외부에 글 게시. 세션이 이런 것을 하려 하면 멈추게 하고 나에게 묻는다.
7. 약학연구 정리 작업(docs/duet-handoff/pharmacy-research-summary.md)은 시키지 않는다.
```

## 2. 세션이 지키는 공통 규칙 (각 인계 문서에도 있음)

- 같은 브랜치에 세 세션이 쓴다: 커밋 전 `git pull --rebase`, 자기 작업 경로만 `git add`, `-A` 금지, main 병합 금지.
- 클라우드에는 로컬 경로(`~/personal_assistant`, `~/.claude`, `~/workspace`, Windows 파일)가 없다. 필요한 규칙은 각 인계 문서 "Rules" 절에 옮겨 두었다.
- 학술지·연도는 기억으로 쓰지 않고 PubMed에서 확인한다. 평가 문장에는 근거/추론/모름 표시(`CLAUDE.md`).

## 3. 다시 시작할 때

- 로컬 탭으로 돌아오려면: `git pull` 후 해당 인계 문서의 "State now"를 최신 커밋 기준으로 고쳐 쓰게 한다.
- 인계 문서를 고친 뒤 듀엣에 "세 세션 모두 인계 문서를 다시 읽고 이어가"라고 보내면 된다.
