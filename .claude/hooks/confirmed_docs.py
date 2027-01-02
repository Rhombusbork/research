#!/usr/bin/env python3
"""Stop hook: a confirmed doc must hold only what the user confirmed (docs/proposals.md).
A doc X.md that has a sibling X_discussion.md is a confirmed doc (X_overview.md is an index, skipped).
Lines there that carry proposal/undecided words are reported. Exit 2 blocks the turn once. Run by hand: confirmed_docs.py"""
import json, os, re, sys
from pathlib import Path
WORDS = re.compile(r"제안|논의 중|논의 전|아직 정하지 않|아직 답을")
def check(root):
    bad = []
    for base in [root, *root.glob(".worktrees/*")]:
        for d in base.glob("studies/**/*_discussion.md"):
            c = d.with_name(d.name.replace("_discussion.md", ".md"))
            if not c.is_file() or c.stem.endswith("_overview"): continue
            for n, line in enumerate(c.read_text(encoding="utf-8").splitlines(), 1):
                if "_discussion" in line: continue               # a pointer to the discussion doc is fine
                if WORDS.search(re.sub(r'"[^"]*"', "", line)):    # the user's quoted words are fine
                    bad.append(f"{c.relative_to(root)}:{n}: {line.strip()[:90]}")
    return bad
if __name__ == "__main__":
    here = Path(os.environ.get("CLAUDE_PROJECT_DIR") or Path(__file__).resolve().parents[2])
    root = Path(str(here).split("/.worktrees/")[0])
    try: active = not sys.stdin.isatty() and json.loads(sys.stdin.read() or "{}").get("stop_hook_active")
    except ValueError: active = False
    bad = [] if active else check(root)
    if bad:
        print("확정 문서에 제안이나 논의 중인 내용이 있다. 짝이 되는 _discussion.md로 옮긴다 (docs/proposals.md):\n" + "\n".join(bad), file=sys.stderr)
        sys.exit(2)
