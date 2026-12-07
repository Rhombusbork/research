#!/usr/bin/env python3
"""연구용 브라우저 도구. Playwright(Python) 기반.

왜 필요한가: "웹 UI가 실제로 무엇을 호출하는가"를 보는 일과, 사용자가 만든 로그인
세션으로 API를 호출하는 일은 curl로 할 수 없다.

★ 쓰지 않는 범위 (설계상 금지)
  - 봇 차단을 우회하지 않는다. UA를 위장하지 않고, 탐지 회피 플래그를 쓰지 않는다.
    bioRxiv·Wiley·Springer 처럼 자동 접근을 거부하는 사이트는 이 도구도 거부한다.
    그런 전문은 **사용자가 자기 브라우저로** 받아야 한다. 그것이 우회가 아닌 올바른 경로다.
  - 로그인은 사람이 한다(login 명령이 창을 띄운다). 자격증명을 스크립트에 넣지 않는다.
  - state/ 의 세션과 out/ 의 산출물은 커밋하지 않는다(.gitignore).

사용법 (저장소 루트에서):
  .venv/bin/python resources/browser/br.py <명령> [인자...]

명령:
  shot <url> [파일]            화면을 찍는다 (기본 out/shot.png). 전체 페이지
  text <url> [파일]            본문 텍스트를 뽑는다 (기본 out/page.txt)
  html <url> [파일]            렌더된 HTML을 저장한다
  pdf  <url> [파일]            페이지를 PDF로 저장한다
  dl   <url> [디렉터리]        클릭 없이 직접 내려받는다 (PDF 등)
  net  <url> [필터] [파일] [초]  ★ 요청·응답과 **콘솔 오류**를 기록한다 (out/net.jsonl)
                               필터는 URL 부분문자열, 초는 SPA 대기(기본 14)
                               예: net https://pk-db.com/data "" out/n.jsonl 25
  api  <url> [파일]            ★ 로그인 상태(state/)로 API를 호출해 JSON을 저장한다
  login <url> [최대초] [간격초] ★ 창을 띄워 사람이 로그인 → 주기적으로 세션 저장
                               끝내려면: touch resources/browser/state/DONE
  session                      저장된 세션 상태를 점검한다

로그인 세션은 state/storage.json 에 저장된다. **커밋하지 않는다**(.gitignore).
"""
import json, os, sys, time
from pathlib import Path

HERE = Path(__file__).resolve().parent
OUT = HERE / "out"; OUT.mkdir(exist_ok=True)
STATE_DIR = HERE / "state"; STATE_DIR.mkdir(exist_ok=True)
STATE = STATE_DIR / "storage.json"
# 정직한 UA. 자동화임을 숨기지 않는다.
# 봇을 거부하는 사이트는 이 도구도 거부해야 한다 — 그게 올바른 동작이다.
UA = "ResearchScript/1.0 (Playwright; automated; non-commercial research)"


def _ctx(p, headless=True, accept_downloads=False):
    b = p.chromium.launch(headless=headless)
    kw = dict(user_agent=UA, viewport={"width": 1440, "height": 1000},
              locale="en-US", accept_downloads=accept_downloads)
    if STATE.exists():
        kw["storage_state"] = str(STATE)
    return b, b.new_context(**kw)


def _goto(page, url, wait="networkidle", timeout=60000):
    page.goto(url, wait_until="domcontentloaded", timeout=timeout)
    try:
        page.wait_for_load_state(wait, timeout=20000)
    except Exception:
        pass   # networkidle 은 자주 타임아웃한다. 치명적이지 않다
    return page


def cmd_shot(url, out=None):
    from playwright.sync_api import sync_playwright
    out = Path(out or OUT / "shot.png")
    with sync_playwright() as p:
        b, c = _ctx(p); pg = c.new_page(); _goto(pg, url)
        pg.screenshot(path=str(out), full_page=True); b.close()
    print(f"저장: {out}  ({out.stat().st_size/1024:.0f} KB)")


def cmd_text(url, out=None):
    from playwright.sync_api import sync_playwright
    out = Path(out or OUT / "page.txt")
    with sync_playwright() as p:
        b, c = _ctx(p); pg = c.new_page(); _goto(pg, url)
        t = pg.inner_text("body"); b.close()
    out.write_text(t, encoding="utf-8")
    print(f"저장: {out}  ({len(t)} 자)"); print("--- 앞 1200자 ---"); print(t[:1200])


def cmd_html(url, out=None):
    from playwright.sync_api import sync_playwright
    out = Path(out or OUT / "page.html")
    with sync_playwright() as p:
        b, c = _ctx(p); pg = c.new_page(); _goto(pg, url)
        h = pg.content(); b.close()
    out.write_text(h, encoding="utf-8"); print(f"저장: {out}  ({len(h)} 바이트)")


def cmd_pdf(url, out=None):
    from playwright.sync_api import sync_playwright
    out = Path(out or OUT / "page.pdf")
    with sync_playwright() as p:
        b, c = _ctx(p); pg = c.new_page(); _goto(pg, url)
        pg.pdf(path=str(out), format="A4", print_background=True); b.close()
    print(f"저장: {out}  ({out.stat().st_size/1024:.0f} KB)")


def cmd_dl(url, outdir=None):
    """브라우저 컨텍스트로 바이트를 직접 받는다. Cloudflare를 통과한다."""
    from playwright.sync_api import sync_playwright
    outdir = Path(outdir or OUT); outdir.mkdir(parents=True, exist_ok=True)
    name = url.rstrip("/").split("/")[-1] or "download"
    if "." not in name[-6:]:
        name += ".bin"
    dest = outdir / name
    with sync_playwright() as p:
        b, c = _ctx(p, accept_downloads=True); pg = c.new_page()
        r = c.request.get(url, timeout=120000)
        print(f"HTTP {r.status}  {r.headers.get('content-type','')}")
        dest.write_bytes(r.body()); b.close()
    print(f"저장: {dest}  ({dest.stat().st_size/1024:.0f} KB)")


def cmd_net(url, needle="", out=None, wait="14"):
    """★ 페이지가 실제로 보내는 요청과 응답 본문을 기록한다.

    PK-DB 처럼 '웹에서는 되는데 curl로는 안 되는' API의 정답을 여기서 얻는다.
    """
    from playwright.sync_api import sync_playwright
    out = Path(out or OUT / "net.jsonl")
    recs = []
    with sync_playwright() as p:
        b, c = _ctx(p); pg = c.new_page()

        def on_resp(resp):
            u = resp.url
            if needle and needle not in u:
                return
            rec = {"url": u, "status": resp.status, "method": resp.request.method,
                   "req_headers": {k: v for k, v in resp.request.headers.items()
                                   if k.lower() in ("authorization", "cookie", "x-csrftoken",
                                                    "content-type", "referer", "accept")},
                   "post_data": (resp.request.post_data or "")[:2000]}
            try:
                ct = resp.headers.get("content-type", "")
                if "json" in ct:
                    rec["body"] = resp.text()[:4000]
                else:
                    rec["body_len"] = len(resp.body())
            except Exception as e:
                rec["body_err"] = str(e)[:120]
            recs.append(rec)

        console=[]
        pg.on("console", lambda m: console.append(f"[{m.type}] {m.text[:300]}"))
        pg.on("pageerror", lambda e: console.append(f"[pageerror] {str(e)[:300]}"))
        c.on("response", on_resp)
        _goto(pg, url)
        time.sleep(float(wait))   # SPA 의 지연 XHR 을 기다린다
        try:
            pg.mouse.wheel(0, 3000); time.sleep(3)
        except Exception:
            pass
        b.close()
    with out.open("w", encoding="utf-8") as f:
        for r in recs:
            f.write(json.dumps(r, ensure_ascii=False) + "\n")
    print(f"저장: {out}  요청 {len(recs)}건" + (f" (필터 '{needle}')" if needle else ""))
    for r in recs[:30]:
        print(f"  {r['status']} {r['method']:5s} {r['url'][:120]}")
    if console:
        print(f"\n--- 콘솔 {len(console)}줄 ---")
        for line in console[:25]:
            print("  " + line)


def cmd_api(url, out=None):
    """저장된 로그인 세션으로 API를 호출한다."""
    from playwright.sync_api import sync_playwright
    out = Path(out or OUT / "api.json")
    with sync_playwright() as p:
        b, c = _ctx(p); 
        r = c.request.get(url, headers={"Accept": "application/json"}, timeout=90000)
        print(f"HTTP {r.status}  {r.headers.get('content-type','')}")
        body = r.body(); b.close()
    out.write_bytes(body)
    print(f"저장: {out}  ({len(body)} 바이트)")
    try:
        d = json.loads(body.decode("utf-8", "replace"))
        print(json.dumps(d, ensure_ascii=False)[:1200])
    except Exception:
        print(body[:600])


def cmd_login(url, seconds="600", every="10"):
    """창을 띄워 사람이 로그인하게 하고, 세션을 주기적으로 저장한다.

    고정 대기 끝에 한 번만 저장하면 사람이 늦게 끝냈을 때 잃는다.
    그래서 `every`초마다 저장한다. 언제 끝내든 최신 상태가 남는다.
    WSLg 또는 X 서버가 필요하다 (DISPLAY 확인).
    """
    from playwright.sync_api import sync_playwright
    secs, iv = int(seconds), int(every)
    flag = STATE_DIR / "DONE"          # 이 파일을 만들면 즉시 저장하고 닫는다
    flag.unlink(missing_ok=True)
    with sync_playwright() as p:
        b = p.chromium.launch(headless=False)
        kw = dict(user_agent=UA, viewport={"width": 1440, "height": 1000}, locale="en-US")
        if STATE.exists():
            kw["storage_state"] = str(STATE)
        c = b.new_context(**kw)
        pg = c.new_page(); _goto(pg, url, wait="domcontentloaded")
        print(f"창이 열렸습니다. 최대 {secs}초. {iv}초마다 세션을 저장합니다.", flush=True)
        print(f"끝나면 이 파일을 만들면 즉시 닫힙니다:  touch {flag}", flush=True)
        t0 = time.time(); n = 0
        while time.time() - t0 < secs:
            time.sleep(iv)
            try:
                c.storage_state(path=str(STATE)); n += 1
                ck = len(json.loads(STATE.read_text()).get("cookies", []))
                print(f"  [{int(time.time()-t0):4d}s] 저장 {n}회, 쿠키 {ck}개", flush=True)
            except Exception as e:
                print(f"  저장 실패: {str(e)[:80]}", flush=True); break
            if flag.exists():
                print("  DONE 신호 수신 — 닫습니다.", flush=True); break
            if pg.is_closed():
                print("  창이 닫혔습니다.", flush=True); break
        try:
            c.storage_state(path=str(STATE))
        except Exception:
            pass
        b.close()
    flag.unlink(missing_ok=True)
    print(f"세션 저장 완료: {STATE}")


def cmd_session():
    if not STATE.exists():
        print("저장된 세션이 없습니다. login 명령을 쓰세요."); return
    d = json.loads(STATE.read_text())
    print(f"쿠키 {len(d.get('cookies', []))}개, origin {len(d.get('origins', []))}개")
    for ck in d.get("cookies", [])[:20]:
        print(f"  {ck.get('domain','?'):28s} {ck.get('name','?'):24s} exp={ck.get('expires')}")


CMDS = {"shot": cmd_shot, "text": cmd_text, "html": cmd_html, "pdf": cmd_pdf,
        "dl": cmd_dl, "net": cmd_net, "api": cmd_api, "login": cmd_login,
        "session": cmd_session}

if __name__ == "__main__":
    if len(sys.argv) < 2 or sys.argv[1] not in CMDS:
        print(__doc__); sys.exit(1)
    CMDS[sys.argv[1]](*sys.argv[2:])
