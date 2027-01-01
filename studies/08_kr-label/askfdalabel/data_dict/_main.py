#!/usr/bin/env python3
"""Step 5 on a free Kaggle GPU: an open model answers the paper's prompts.

Usage on Kaggle (kgpu.sh embeds this file and runs it in /kaggle/working):
    KGPU_ARGS="prompts_dict.json answers_dict.json dict" \
    ~/tools/kaggle_gpu/kgpu.sh krlabel-dict code/kgpu_answer.py <outdir> <prompts json>

Arguments: <prompts json> <answers json> <dili|dict|ae> [model id]
The paper used Llama 3.1-70B on 4 H100s; this is a small open model on one T4, so its answers
are not the paper's answers. Everything else in the pipeline (prompts, sections, grading rule)
is the paper's own, so the difference is the model alone.
"""
# kgpu-pip: accelerate
import json
import os
import re
import sys
import time

PROMPTS, ANSWERS, TASK = sys.argv[1], sys.argv[2], sys.argv[3].lower()
MODEL = sys.argv[4] if len(sys.argv) > 4 else "Qwen/Qwen2.5-7B-Instruct"
MAXNEW = 256


def find_file(name):
    if os.path.exists(name):
        return name
    from pathlib import Path
    for p in Path("/kaggle/input").rglob(os.path.basename(name)):
        return str(p)
    sys.exit(f"{name} 파일을 찾지 못했다")


def parse(raw, task):
    """Turn one model answer into the fields step6 needs."""
    line = next((x for x in raw.splitlines() if x.strip()), "")
    out = {"raw": raw.strip()[:2000], "keywords": [], "score": 0, "severity": "", "events": []}
    if task == "ae":
        out["events"] = [m.group(1).strip() for m in re.finditer(r"\[AE\d+\]:\s*(.+)", raw)]
        return out
    if re.search(r"\(No\s*Keywords?\)", line, re.I):
        return out
    body = re.sub(r"^\(Found\)\s*", "", line.strip())
    head, _, sev = body.partition("[Severity]")
    out["keywords"] = [k.strip(" .;") for k in head.split(";") if k.strip(" .;")]
    if task == "dili":
        m = re.search(r"\[Score:\s*(\d)\]", sev)
        out["score"] = int(m.group(1)) if m else 0
    else:
        m = re.search(r"(Severe|Moderate|Mild)\s*\((Heart damage|Arrhythmia)\)|Special Condition", sev)
        out["severity"] = m.group(0).replace("  ", " ") if m else ""
    return out


def main():
    import torch
    from transformers import AutoModelForCausalLM, AutoTokenizer
    t0 = time.time()
    prompts = json.load(open(find_file(PROMPTS)))
    tok = AutoTokenizer.from_pretrained(MODEL)
    model = AutoModelForCausalLM.from_pretrained(MODEL, torch_dtype=torch.float16, device_map="auto")
    model.eval()
    ans = {}
    for i, p in enumerate(prompts, 1):
        chat = tok.apply_chat_template([{"role": "user", "content": p["prompt"]}],
                                       tokenize=False, add_generation_prompt=True)
        b = tok(chat, return_tensors="pt", truncation=True, max_length=8192).to(model.device)
        with torch.inference_mode():
            g = model.generate(**b, max_new_tokens=MAXNEW, do_sample=False,
                               pad_token_id=tok.eos_token_id)
        raw = tok.decode(g[0][b["input_ids"].shape[1]:], skip_special_tokens=True)
        rec = parse(raw, TASK)
        rec.update(section=p["section"], setid=p["setid"], model=MODEL)
        ans.setdefault(p["drug"], []).append(rec)
        print(f"{i}/{len(prompts)} {p['drug']} {p['section']} -> {raw.strip()[:120]}", flush=True)
    json.dump({"model": MODEL, "task": TASK, "seconds": round(time.time() - t0), "answers": ans},
              open(ANSWERS + ".meta.json", "w"), ensure_ascii=False, indent=1)
    json.dump(ans, open(ANSWERS, "w"), ensure_ascii=False, indent=1)
    print(f"저장 {ANSWERS} · {time.time() - t0:.0f}초 · 모델 {MODEL}")


main()
