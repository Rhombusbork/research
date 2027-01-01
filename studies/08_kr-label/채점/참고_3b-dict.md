# 참고 — 3b-dict (무료 T4 한 장에서 7B 모델 돌리기), 2027-01-01

## 실패한 것
`Qwen/Qwen2.5-7B-Instruct`를 fp16 + `device_map="auto"`로 Kaggle에 올렸더니 1번째 프롬프트에서
`torch.OutOfMemoryError: Tried to allocate 5.55 GiB. GPU 0 has 14.56 GiB, 728 MiB free`
(로그: `askfdalabel/data_dict/kgpu-krlabel-dict-f94b9d.log`). fp16 가중치만 약 14 GB라 KV 캐시와
긴 프롬프트(라벨 섹션 1만 자 ≈ 3,000 토큰)의 주의 계산이 들어갈 자리가 없다.

## 모은 근거
| 출처 | 말하는 것 |
|---|---|
| [HF 포럼: Llama 7B GPU memory requirement](https://discuss.huggingface.co/t/llama-7b-gpu-memory-requirement/34323/2) | 7B는 fp32 28 GB, fp16 14 GB. T4 한 장에 "겨우" 들어간다 — 즉 활성값 여유가 없다 |
| [markaicode: HF CUDA OOM 고치기](https://markaicode.com/errors/hugging-face-cuda-out-of-memory-fix/) | `device_map="auto"`는 가중치 크기를 줄이지 않는다. 4비트 같은 저정밀도를 같이 써야 한다. 수동 배치는 `infer_auto_device_map` + `max_memory` + `no_split_module_classes` |
| [HF 포럼: ORPO 멀티 GPU](https://discuss.huggingface.co/t/orpo-trainer-giving-error-when-fine-tuning-llama3-8b-in-multi-gpu-environment/86765) | Kaggle 2×T4에서 4비트 8B도 OOM 사례가 있고, 기본값으로는 GPU 한 장만 쓰이는 일이 잦다 |
| [unsloth/Qwen2.5-7B-Instruct-bnb-4bit 모델 카드](https://huggingface.co/unsloth/Qwen2.5-7B-Instruct-bnb-4bit) | 미리 4비트로 양자화된 같은 모델. 설정 기본 문맥 32,768 토큰 |
| [DEV: QLoRA 7B on 16GB](https://dev.to/sumanpro/qlora-fine-tuning-a-7b-model-on-a-16gb-gpu-it-shrank-to-54gb-in-front-of-me-28n4) | 7B의 4비트 가중치 실측 5.44 GB (짧은 시퀀스 미세조정 기준) |
| [Qwen2.5-7B-Instruct-AWQ](https://huggingface.co/Qwen/Qwen2.5-7B-Instruct-AWQ) | 4비트 대안. T4는 bf16 미지원이라 계산 dtype은 fp16 |

측정값은 어디에도 없다 — 긴 문맥에서 T4 한 장의 실제 한계를 잰 자료는 못 찾았다(검색 2027-01-01,
"Kaggle 2x T4 device_map max_memory 7B OOM", "Qwen2.5-7B T4 4-bit long context"). 그래서 아래는 [추론]이다.

## 고른 방법 (근거 → 선택)
1. **미리 4비트로 양자화된 가중치**(`unsloth/Qwen2.5-7B-Instruct-bnb-4bit`)를 쓴다. 가중치 5.4 GB 실측 근거가 있고,
   남는 9 GB로 3,000 토큰 프롬프트의 KV 캐시·활성값을 감당한다 [추론].
2. 프롬프트를 **6,144 토큰에서 자른다**. 자른 사실을 답마다 기록한다(섹션 뒷부분을 못 본 것이 되므로 재현율에 영향).
3. 그래도 OOM이면 → `max_memory`로 2×T4에 층을 나눠 싣는다(3번째 시도). 그다음은 AWQ 가중치.

## 되풀이하지 말 것
- fp16 7B + `device_map="auto"`는 T4 한 장에서 프롬프트가 2,000 토큰을 넘으면 반드시 터진다.
