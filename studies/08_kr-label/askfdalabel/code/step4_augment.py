#!/usr/bin/env python3
"""Step 4. Augment: build one prompt per (drug, section). Instruction text is the
paper's own 'DILI Classification' prompt, Online resource 1 of Wu et al. 2025."""
import sys, json
OUT = sys.argv[1]
INSTR = open("code/prompt_dili.txt").read().rstrip()
ret = json.load(open(f"{OUT}/retrieved.json"))
prompts = []
for drug, secs in ret.items():
    for r in secs:
        prompts.append(dict(drug=drug, section=r["section"], setid=r["setid"],
                            effective_time=r["effective_time"],
                            prompt=f"{INSTR}\n\n### Paragraph ([{r['section']}] of {drug}):\n{r['text']}\n\n### Output:"))
json.dump(prompts, open(f"{OUT}/prompts.json", "w"), indent=1)
for p in prompts:
    print(p["drug"], p["section"], f"{len(p['prompt'])} chars", sep=" | ")
