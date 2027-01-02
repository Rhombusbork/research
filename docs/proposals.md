# Discussion docs first, then confirmed docs

User, 2027-01-02: "앞으로 이런 식으로 논의할 땐 제안 문서를 늘 만들고 확정사항들 문서엔 제안에 대해 논의가 끝난 후 반영하게 프레임워크 짜줘."

Use whenever a study's direction, plan, design or data format is being discussed. Not for plain questions, explanations or small edits.

| Doc | Holds | Name |
|---|---|---|
| Discussion (논의) | the user's rough idea, options, open questions | `<약칭>_<topic>_discussion.md` |
| Confirmed | only what the user confirmed | `<약칭>_<topic>.md` (ex: `kr-label_plan.md`) |

## Flow
1. **Discussion starts** → make the discussion doc in the same turn (or continue the open one on that topic), link it in `_hub/<study>/` and in chat. No confirmed doc yet.
2. **While discussing** → update the discussion doc when a point moves. Each item has one status: `논의 전` · `논의 중` · `확정` · `보류` · `버림`.
3. **An item is confirmed** only when the user says so about that item ("확정", "이걸로 하자", "그렇게 해"). Agreeing with an explanation, asking a question, silence, or an auto job's result is not confirmation. Unclear → keep it in the discussion doc and go on; don't ask whether to confirm (user, 2027-01-02).
4. **Then** copy it to the confirmed doc (create it at the first confirmed item) with the date and the user's words, and mark it `확정` in the discussion doc. One fact, one place: the discussion doc keeps only a pointer.
5. **All items settled** → the confirmed doc is the working doc; the discussion doc gets "논의 끝, <date>" on top and stays as the record of why. Drop its `_hub` link.
6. **Changing a confirmed item** → back to the discussion doc as `논의 중`; the confirmed doc changes only after the user confirms the new version.
7. **Never mix** (user, 2027-01-02: "제안 은 DB 작성 규칙 논의 문서를 만들어 거기에 넣는 게 규칙이야"). No "논의 중" section, status column or `제안` inside a confirmed doc, rule docs included. An idea the user voiced but did not confirm also stays in the discussion doc.
   `.claude/hooks/confirmed_docs.py` (Stop hook) blocks the turn when `X.md` with a pair `X_discussion.md` has such words; `X_overview.md` is an index and is skipped.

## Writing
- Keep the user's words verbatim and apart from Claude's. Claude's ideas are marked `Claude 제안`; never present them as the user's plan.
- Name and title say 논의, never 제안 (user, 2027-01-02: "문서 이름 제안 말고 논의로").
- Top of a discussion doc: "확정된 것 없음" or the list of confirmed items.
- Work that depends on an unconfirmed item (code, collection, auto jobs) starts only when the user asks for it, and its result does not settle the item.
- Korean, short, terms explained at first use.
