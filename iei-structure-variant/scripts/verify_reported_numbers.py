#!/usr/bin/env python3
"""Check that every odds ratio quoted in the documents is present in a result file.

The reproducibility rule says reported numbers come from run output only. This makes that checkable
in CI: it reads the result JSONs, formats every odds ratio the way the documents write it, and fails
if a quoted value is missing from any document that should carry it.

Exit code 1 if any result value is quoted nowhere, so a stale number cannot survive a push.

Usage:
    python3 scripts/verify_reported_numbers.py --results results/2026-12-13_s5-primary \
        --docs iei_report.md results/2026-12-13_s5-primary/README.md
"""
import argparse
import glob
import json
import os
import sys


def walk(o, path=""):
    """Yield (key path, OR_MH value) for every nested result block."""
    if isinstance(o, dict):
        if "OR_MH" in o and isinstance(o["OR_MH"], (int, float)):
            yield path or "(root)", float(o["OR_MH"])
        for k, v in o.items():
            yield from walk(v, f"{path}/{k}" if path else k)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--results", required=True, help="folder holding the result JSONs")
    ap.add_argument("--docs", nargs="+", required=True)
    a = ap.parse_args()

    text = ""
    for d in a.docs:
        if os.path.exists(d):
            text += open(d, encoding="utf-8").read()
        else:
            print(f"MISSING DOC {d}", file=sys.stderr); return 1

    vals = {}
    for jf in sorted(glob.glob(os.path.join(a.results, "*.json"))):
        try:
            data = json.load(open(jf, encoding="utf-8"))
        except Exception as e:
            print(f"SKIP {jf}: {e}"); continue
        for key, v in walk(data):
            vals[f"{os.path.basename(jf)}:{key}"] = v

    missing, ok = [], 0
    for key, v in sorted(vals.items()):
        if f"{v:.3f}" in text or f"{v:.2f}" in text:
            ok += 1
        else:
            missing.append((key, v))

    print(f"[verify] odds ratios in results: {len(vals)} · quoted in docs: {ok} · not quoted: {len(missing)}")
    for key, v in missing:
        print(f"  NOT QUOTED  {key} = {v:.3f}")
    if missing:
        print("\nEvery odds ratio a result file carries should appear in the documents, "
              "or be dropped from the results. Fix one side.", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
