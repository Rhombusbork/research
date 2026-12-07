# 연구용 브라우저 도구

Playwright(Python) 기반. 저장소 `.venv`에 설치돼 있어 **이 세션에서 바로 쓸 수 있다.**

```bash
.venv/bin/python resources/browser/br.py <명령> [인자...]
```

## 명령

| 명령 | 하는 일 | 예 |
|---|---|---|
| `shot <url> [파일]` | 전체 페이지 화면 캡처 | `shot https://pk-db.com/ out/a.png` |
| `text <url> [파일]` | 렌더 후 본문 텍스트 | `text https://example.org/x out/x.txt` |
| `html <url> [파일]` | 렌더된 HTML | |
| `pdf <url> [파일]` | 페이지를 PDF로 | |
| `dl <url> [디렉터리]` | 바이트 직접 수신 | |
| **`net <url> [필터] [파일] [초]`** | **요청·응답 + 콘솔 오류 기록** | `net https://pk-db.com/data "" out/n.jsonl 25` |
| **`api <url> [파일]`** | **저장된 로그인 세션으로 API 호출** | `api https://pk-db.com/api/v1/outputs/?uuid=...` |
| **`login <url> [초]`** | **창을 띄워 사람이 로그인 → 세션 저장** | `login https://pk-db.com/ 240` |
| `session` | 저장된 세션 점검 | |

`net`이 이 저장소에서 가장 쓸모 있다. "웹에서는 되는데 curl로는 안 되는" API의
실제 호출 문법과 JS 오류를 동시에 보여준다.

## ★ 설계상 쓰지 않는 범위

- **봇 차단을 우회하지 않는다.** UA를 위장하지 않고(`ResearchScript/1.0 (Playwright; automated; ...)`),
  탐지 회피 플래그를 쓰지 않는다. **bioRxiv · Wiley · Springer처럼 자동 접근을 거부하는 사이트는
  이 도구도 거부한다.** 그런 전문은 **사용자가 자기 브라우저로** 받아야 한다
- **로그인은 사람이 한다.** `login` 명령이 창을 띄울 뿐, 자격증명을 스크립트에 넣지 않는다
- `state/`(세션)와 `out/`(산출물)은 **커밋하지 않는다**(.gitignore)

## 로그인이 필요한 작업의 절차

```bash
# 1) 창이 열리면 사람이 로그인한다 (WSLg 또는 X 서버 필요)
.venv/bin/python resources/browser/br.py login https://pk-db.com/ 240
# 2) 세션 확인
.venv/bin/python resources/browser/br.py session
# 3) 그 세션으로 API 호출
.venv/bin/python resources/browser/br.py api "https://pk-db.com/api/v1/outputs/?uuid=<uuid>&page_size=5"
```

## 실측 기록 (2026-12-07)

| 대상 | 결과 |
|---|---|
| `shot`·`text`·`html`·`net`·콘솔 캡처 | **동작 확인** |
| `https://pk-db.com/data` | **빈 화면.** 번들은 200으로 받지만 `ERR_HTTP2_PROTOCOL_ERROR` 3건으로 Vue 앱이 부팅하지 않는다. 이 환경(WSL)의 HTTP/2 문제로 보인다 [추론] |
| **라이브 사이트와 Zenodo 소스가 다르다** | 라이브는 `app.5e130afc.css`·`chunk-vendors` 구조의 **구버전 빌드**다. Zenodo v0.12.20 소스의 `filter/?→uuid→outputs/` 2단계 검색은 **아직 배포되지 않은 버전**이다 [근거] |
| bioRxiv 전문 | **시도하지 않는다.** 봇 차단 우회에 해당한다 |

## MCP 네이티브 브라우저 도구 — 설정 완료 (2026-12-07)

**`.mcp.json`에 `@playwright/mcp` 0.0.86을 등록했다.** 다음 세션부터 네이티브 도구로 쓸 수 있다
(이번 세션에는 적용되지 않는다 — MCP는 시작 시에만 읽힌다).

- node는 **이미 설치돼 있었다**: `~/.local/opt/node` v22.20.0, npm 10.9.3.
  다만 PATH에 없었다 → `~/.zshrc`에 추가하고, `.mcp.json`은 **절대경로**로 node를 직접 호출한다
  (`npx` 셔뱅의 `/usr/bin/env node`가 PATH를 못 찾는 문제를 피한다)
- 검증: `env -i` 격리 환경에서 `.mcp.json`과 같은 명령이 `Version 0.0.86`을 출력함
- 프로필은 `state/mcp-profile/`, 산출물은 `out/` — 둘 다 커밋하지 않는다

```jsonc
{"mcpServers":{"playwright":{
  "command":"/home/neojun6007/.local/opt/node/bin/node",
  "args":["/home/neojun6007/.local/opt/node/lib/node_modules/npm/bin/npx-cli.js",
          "-y","@playwright/mcp@latest","--headless","--browser","chromium",
          "--output-dir",".../resources/browser/out",
          "--user-data-dir",".../resources/browser/state/mcp-profile"],
  "env":{"PATH":"/home/neojun6007/.local/opt/node/bin:/usr/local/bin:/usr/bin:/bin",
         "PLAYWRIGHT_BROWSERS_PATH":"/home/neojun6007/.cache/ms-playwright"}}}}
```

**`br.py`는 그대로 둔다.** MCP는 헤드리스 전용으로 걸어 뒀고,
**사람이 로그인하는 창은 `br.py login`이 띄운다**(WSLg 사용). 둘은 역할이 다르다.

## 창을 띄워 로그인하기 (WSLg 확인됨: `DISPLAY=:0`, `WAYLAND_DISPLAY=wayland-0`)

```bash
# 창이 열린다. 10초마다 세션을 저장하므로 언제 끝내든 남는다.
.venv/bin/python resources/browser/br.py login https://pk-db.com/ 1500 10
# 로그인을 마쳤으면 즉시 닫기
touch resources/browser/state/DONE
```
