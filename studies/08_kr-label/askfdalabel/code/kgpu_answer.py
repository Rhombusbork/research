#!/usr/bin/env python3
"""Step 5 on a free Kaggle GPU: an open model answers the paper's prompts.

Usage: bash code/run_open.sh   (sends DICT and AE together and scores them afterwards)
Arguments: one or more of <prompts json> <answers json> <dili|dict|ae>, then optionally a model id.
The paper used Llama 3.1-70B on 4 H100s; this is Qwen2.5-32B in 4 bits on two T4s (14B if only
one GPU is there), so its answers are not the paper's answers. Sections longer than PART characters
are asked in parts; the paper gave the whole section at once. Nothing is cut off.
"""
# kgpu-pip: accelerate bitsandbytes
import json
import os
import re
import sys
import time

MODELS = {"unsloth/Qwen2.5-32B-Instruct-bnb-4bit": "aa79e3472818bdec779075d80928602591d9f2a0",
          "unsloth/Qwen2.5-14B-Instruct-bnb-4bit": "63af63299c76dc5f79e0b0801e11304f95760ec2"}
MAXNEW = 1024   # 논문의 기본 출력 길이(섹션당 1024 토큰)
PART = 7000     # 한 번에 묻는 본문 글자 수. T4의 주의 계산 메모리는 길이의 제곱으로 는다
HEAD, TAIL = "### Paragraph", "\n\n### Output:"


def split_prompt(prompt, size=PART):
    """긴 본문만 문장 경계에서 나누고, 지시문과 '### Output:'은 조각마다 그대로 둔다."""
    i = prompt.index("\n", prompt.index(HEAD)) + 1
    head, body = prompt[:i], prompt[i:]
    assert body.endswith(TAIL), "프롬프트 끝이 '### Output:'이 아니다"
    body, parts = body[:-len(TAIL)], []
    while len(body) > size:
        k = max(body.rfind(". ", size // 2, size), body.rfind("\n", size // 2, size))
        k = k + 1 if k > 0 else body.rfind(" ", 0, size) + 1 or size
        parts.append(body[:k])
        body = body[k:]
    return [head + x + TAIL for x in parts + [body]]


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
    out = {"raw": raw.strip()[:2000], "keywords": [], "score": 0, "severity": "", "events": [],
           "format_error": False}
    if task == "ae":
        out["events"] = [m.group(1).strip() for m in re.finditer(r"\[AE\d+\]:\s*(.+)", raw)]
        out["format_error"] = not out["events"] and not re.search(r"\bno\b", raw, re.I)
        return out
    if re.search(r"\(No\s*Keywords?\)", line, re.I):
        return out
    if not re.match(r"\(Found\)", line.strip(), re.I):   # 형식을 어긴 답은 용어로 세지 않는다
        out["format_error"] = True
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


def load(wanted):
    import gc
    import torch
    from transformers import AutoModelForCausalLM, AutoTokenizer
    n = torch.cuda.device_count()
    print("GPU", n, "장", flush=True)
    names = [wanted] if wanted else list(MODELS)[0 if n > 1 else 1:]
    for name in names:
        try:
            rev = MODELS.get(name)
            tok = AutoTokenizer.from_pretrained(name, revision=rev)
            model = AutoModelForCausalLM.from_pretrained(
                name, revision=rev, dtype=torch.float16, device_map="auto",   # T4는 bf16을 못 한다
                max_memory={i: "12GiB" for i in range(n)})
            return name, tok, model.eval()
        except (torch.OutOfMemoryError, ValueError, RuntimeError) as e:
            print("!! 못 올림", name, repr(e)[:400], flush=True)
            gc.collect()
            torch.cuda.empty_cache()
    sys.exit("올릴 수 있는 모델이 없다")


def main():
    args = sys.argv[1:]
    wanted = args.pop() if len(args) % 3 == 1 else None
    if not args or len(args) % 3:
        sys.exit(__doc__)
    if os.environ.get("CUDA_VISIBLE_DEVICES") == "":
        del os.environ["CUDA_VISIBLE_DEVICES"]
    import torch
    name, tok, model = load(wanted)
    for src, dst, task in zip(args[::3], args[1::3], args[2::3]):
        t0, ans = time.time(), {}
        prompts = json.load(open(find_file(src)))
        for i, p in enumerate(prompts, 1):
            parts = split_prompt(p["prompt"])
            for k, text in enumerate(parts, 1):
                chat = tok.apply_chat_template([{"role": "user", "content": text}],
                                               tokenize=False, add_generation_prompt=True)
                b = tok(chat, return_tensors="pt").to(model.device)
                n = b["input_ids"].shape[1]
                with torch.inference_mode():
                    g = model.generate(**b, max_new_tokens=MAXNEW, do_sample=False,
                                       pad_token_id=tok.eos_token_id)
                raw = tok.decode(g[0][n:], skip_special_tokens=True)
                rec = parse(raw, task)
                rec.update(section=p["section"], setid=p["setid"], model=name, part=f"{k}/{len(parts)}",
                           tokens_in=n, output_cut=g.shape[1] - n >= MAXNEW)
                ans.setdefault(p["drug"], []).append(rec)
                print(f"{task} {i}/{len(prompts)} {p['drug']} {p['section']} {k}/{len(parts)} -> "
                      f"{raw.strip()[:120]}", flush=True)
                json.dump(ans, open(dst, "w"), ensure_ascii=False, indent=1)   # 끊겨도 여기까지는 남는다
        json.dump({"model": name, "revision": MODELS.get(name), "task": task,
                   "seconds": round(time.time() - t0)}, open(dst + ".meta.json", "w"), indent=1)
        print(f"저장 {dst} · {time.time() - t0:.0f}초 · 모델 {name}", flush=True)


if __name__ == "__main__":
    main()
