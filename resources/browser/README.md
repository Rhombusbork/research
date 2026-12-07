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

## MCP(네이티브 브라우저 도구)를 넣으려면

이 환경에 **node/npx가 없다**(확인함). 표준 `@playwright/mcp` 서버는 node가 필요하다.
넣으려면 node를 먼저 설치하고 `.mcp.json`에 등록한 뒤 **세션을 다시 시작**해야 한다.

```jsonc
// .mcp.json  (node 설치 후에만 유효)
{ "mcpServers": { "playwright": { "command": "npx",
    "args": ["-y", "@playwright/mcp@latest", "--headless"] } } }
```

node 없이 쓰려면 지금처럼 `br.py`를 Bash로 호출하면 된다. 기능은 같고, 호출 방식만 다르다.
