#!/usr/bin/env python3
"""Step 4. Augment: build one prompt per (drug, section). Instruction text is the paper's own
prompt, Online resource 1 of Wu et al. 2025.
Usage: step4_augment.py <dir> [dili|dict|ae]   (default dili)"""
import os, sys, json
OUT = sys.argv[1]
TASK = (sys.argv[2] if len(sys.argv) > 2 else "dili").lower()
C = os.path.dirname(os.path.abspath(__file__))
INSTR = open(f"{C}/prompt_{TASK}.txt", encoding="utf-8").read().rstrip()
ret = json.load(open(f"{OUT}/retrieved.json"))
prompts = []
for drug, secs in ret.items():
    for r in secs:
        prompts.append(dict(task=TASK, drug=drug, section=r["section"], setid=r["setid"],
                            effective_time=r["effective_time"],
                            prompt=f"{INSTR}\n\n### Paragraph ([{r['section']}] of {drug}):\n{r['text']}\n\n### Output:"))
json.dump(prompts, open(f"{OUT}/prompts_{TASK}.json" if TASK != "dili" else f"{OUT}/prompts.json", "w"), indent=1)
for p in prompts:
    print(p["drug"], p["section"], f"{len(p['prompt'])} chars", sep=" | ")
