#!/usr/bin/env python3
"""작업 목록 만들기 + 완료 알림. cron(sync_results.sh)이 git pull 뒤에 부른다. Claude·토큰 없음.

- prior-research_jobs.md 를 새로 쓴다: 작업별 상태·단계·진행·마지막 체크포인트·결과 링크·다음에 요청할 말.
- 작업이 새로 '완료' 또는 '멈춤 의심'이 되면 Windows 알림을 한 번 띄운다(같은 상태로는 다시 안 띄움).
"""
import base64
import json
import shutil
import subprocess
import time
from datetime import datetime, timezone
from pathlib import Path

STUDY = Path(__file__).resolve().parents[2]
WORK = STUDY / "work"
SEEN = Path.home() / ".cache" / "prior-research-notified.json"
GH = shutil.which("gh") or str(Path.home() / ".local/bin/gh")  # cron PATH에는 ~/.local/bin이 없다
PS = "/mnt/c/Windows/System32/WindowsPowerShell/v1.0/powershell.exe"


def notify(title, msg):
    ps = ("Add-Type -AssemblyName System.Windows.Forms; $n=New-Object System.Windows.Forms.NotifyIcon; "
          "$n.Icon=[System.Drawing.SystemIcons]::Information; $n.Visible=$true; "
          f"$n.ShowBalloonTip(15000,'{title}','{msg}','Info'); Start-Sleep 15; $n.Dispose()")
    enc = base64.b64encode(ps.encode("utf-16-le")).decode()
    try:
        subprocess.Popen([PS, "-NoProfile", "-EncodedCommand", enc], stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
    except OSError:
        pass


def last_run_failed(cfg, j):
    """큐가 있는데 그 워크플로의 최근 실행이 실패로 끝났으면 True (12-14: 실패한 semantic이 '대기'로 보였다)."""
    wf = cfg.get("workflow")
    if not wf:
        return False
    try:
        out = subprocess.run([GH, "run", "list", "--workflow", wf, "-L", "1", "--json", "conclusion,createdAt"],
                             capture_output=True, text=True, timeout=30, cwd=STUDY).stdout
        run = (json.loads(out) or [{}])[0]
        req = datetime.fromisoformat((WORK / "queue" / f"{j}.run").read_text().split()[-1])
        return run.get("conclusion") == "failure" and datetime.fromisoformat(run["createdAt"].replace("Z", "+00:00")) >= req
    except (OSError, ValueError, IndexError, KeyError, subprocess.TimeoutExpired):
        return False


def main():
    jobs = sorted({p.stem for p in (WORK / "fields").glob("*.json")})
    queued = {p.stem for p in (WORK / "queue").glob("*.run")}
    seen = json.loads(SEEN.read_text()) if SEEN.exists() else {}
    rows, alerts = [], []
    for j in jobs:
        cfg = json.loads((WORK / "fields" / f"{j}.json").read_text())
        out = WORK / "results" / cfg["results_dir"]
        st = json.loads((out / "state.json").read_text()) if (out / "state.json").exists() else None
        prog = ""
        if (out / "progress.md").exists():
            for line in (out / "progress.md").read_text().splitlines():
                if line.startswith("- 단계:"):
                    prog = line[len("- 단계:"):].strip()
        last = (st or {}).get("last_checkpoint", "")
        age = None
        if last:
            age = (datetime.now(timezone.utc) - datetime.strptime(last, "%Y-%m-%dT%H:%M:%S%z")).total_seconds() / 60
        if j in queued:  # a fresh queue push restarts the clock (old checkpoint ≠ stall)
            try:
                req = datetime.fromisoformat((WORK / "queue" / f"{j}.run").read_text().split()[-1])
                req_age = (datetime.now(timezone.utc) - req).total_seconds() / 60
                age = req_age if age is None else min(age, req_age)
            except (ValueError, IndexError):
                pass
        if st and st.get("unfinished") is False:
            status = "✅ 완료"
        elif j in queued and last_run_failed(cfg, j):
            status = "❌ 실패 (Actions 로그 확인)"
        elif j in queued and st is None:
            status = "⏳ 대기"
        elif j in queued and age is not None and age > 20:
            status = f"⚠️ 멈춤 의심 ({int(age)}분 무소식)"
        elif j in queued:
            status = "▶️ 진행"
        else:
            status = "⏸ 요청 없음" if st is None else "⏸ 중단(큐 없음)"
        link = f"[summary](work/results/{cfg['results_dir']}/summary.md)" if (out / "summary.md").exists() else \
            (f"[progress](work/results/{cfg['results_dir']}/progress.md)" if (out / "progress.md").exists() else "")
        nxt = cfg.get("next", "") if status.startswith("✅") else ""
        shown = datetime.strptime(last, "%Y-%m-%dT%H:%M:%S%z").astimezone().strftime("%m-%d %H:%M") if last else ""
        rows.append(f"| {j} | {status} | {prog} | {shown} | {link} | {nxt} |")
        key = status.split(" (")[0]
        if seen.get(j) != key and (key.startswith("✅") or key.startswith("⚠️") or key.startswith("❌")):
            alerts.append((j, key))
        seen[j] = key
    md = ["# 작업 목록 — 선행연구 탐색", "",
          f"자동 생성: `work/scripts/jobs_board.py` (cron, 5분마다, 토큰 없음) · 갱신 {time.strftime('%Y-%m-%d %H:%M')}", "",
          "| 작업 | 상태 | 단계·진행 | 마지막 체크포인트 | 결과 | 완료 후 Claude에게 요청할 말 |",
          "|---|---|---|---|---|---|", *rows, "",
          "- 실행 요청: `work/queue/<작업>.run` 푸시. 실패하면 GitHub가 메일을 보낸다.",
          "- 완료·멈춤 의심·실패가 되면 Windows 알림이 한 번 뜬다.", ""]
    (STUDY / "prior-research_jobs.md").write_text("\n".join(md))
    SEEN.parent.mkdir(parents=True, exist_ok=True)
    SEEN.write_text(json.dumps(seen, ensure_ascii=False))
    for j, k in alerts:
        notify("선행연구 탐색", f"{j}: {k}")


if __name__ == "__main__":
    main()
