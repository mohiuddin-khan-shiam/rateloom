# rateloom Model Catalog

> **Snapshot updated:** `2026-12-27T12:18:40Z`  
> **Data source:** `openrouter-api`  
> **Models tracked:** 487 across 57 providers  

Prices are normalized to **USD per 1,000,000 tokens**. Blended price assumes a 3:1 input-to-output token ratio (`(3 * input + output) / 4`). A model may appear in both a price/capability tier and **Long-Context (>= 200K)**.

## Summary

| Tier | Count | Criteria |
| --- | ---: | --- |
| Free | 18 | `$0` input and `$0` output |
| Budget | 246 | Non-free with blended price <= `$1.00/1M` |
| Frontier & Reasoning | 392 | Non-free reasoning-capable or blended > `$1.00/1M` |
| Long-Context | 384 | Context window >= `200K` tokens |

## Free Tier

| Model ID | Provider | Context | Input $/1M | Output $/1M | Capabilities |
| --- | --- | ---: | ---: | ---: | --- |
| `google/lyria-3-clip-preview` | `google` | 1M | Free | Free | Vision, JSON |
| `google/lyria-3-pro-preview` | `google` | 1M | Free | Free | Vision, JSON |
| `google/lyria-4` | `google` | 1M | Free | Free | JSON |
| `particle-ai/particle-1:free` | `particle-ai` | 1M | Free | Free | Tools, Vision, Reasoning, JSON |
| `prime-intellect/intellect-4:free` | `prime-intellect` | 1M | Free | Free | Tools, Reasoning, JSON |
| `z-ai/glm-5.3:free` | `z-ai` | 1M | Free | Free | Tools, Reasoning, JSON |
| `~z-ai/glm-latest:free` | `z-ai` | 1M | Free | Free | Tools, Reasoning, JSON |
| `nvidia/nemotron-3-ultra-550b-a55b:free` | `nvidia` | 1M | Free | Free | Tools, Reasoning |
| `nvidia/nemotron-3.5-lightning:free` | `nvidia` | 1M | Free | Free | Tools, Reasoning |
| `nvidia/nemotron-3.5-super-vl:free` | `nvidia` | 1M | Free | Free | Tools, Vision, Reasoning, JSON |
| `scaledown/toolcall:free` | `scaledown` | 1M | Free | Free | Tools |
| `google/gemma-4-26b-a4b-it:free` | `google` | 262.1K | Free | Free | Tools, Vision, Reasoning, JSON |
| `google/gemma-4-31b-it:free` | `google` | 262.1K | Free | Free | Tools, Vision, Reasoning, JSON |
| `liquid/lfm-3-1.7b:free` | `liquid` | 262.1K | Free | Free | Tools, Reasoning, JSON |
| `recursive/flint-v1.1:free` | `recursive` | 262.1K | Free | Free | Tools, Reasoning, JSON |
| `~recursive/flint-latest:free` | `recursive` | 262.1K | Free | Free | Tools, Reasoning, JSON |
| `nvidia/nemotron-3-nano-omni-30b-a3b-reasoning:free` | `nvidia` | 256K | Free | Free | Tools, Vision, Reasoning |
| `openrouter/free` | `openrouter` | 200K | Free | Free | Tools, Vision, Reasoning, JSON |

## Budget Tier (Blended <= $1.00/1M)

| Model ID | Provider | Context | Input $/1M | Output $/1M | Capabilities |
| --- | --- | ---: | ---: | ---: | --- |
| `meta-llama/llama-3.1-8b-instruct` | `meta-llama` | 131.1K | $0.02 | $0.04 | Tools, JSON |
| `mistralai/mistral-nemo` | `mistralai` | 131.1K | $0.029 | $0.03 | Tools, JSON |
| `scaledown/extract` | `scaledown` | 1M | $0.04 | Free | Vision |
| `scaledown/summarize` | `scaledown` | 1M | $0.04 | Free | Vision |
| `mistralai/mistral-nemo:tee` | `mistralai` | 131.1K | $0.03 | $0.03 | Tools, JSON |
| `scaledown/toolcall-fast` | `scaledown` | 100K | $0.04 | Free | Tools |
| `z-ai/glm-5.3-flash:batch` | `z-ai` | 1M | $0.023 | $0.068 | Tools, Vision, Reasoning, JSON |
| `deepseek/deepseek-v4.1-flash-1214` | `deepseek` | 1M | $0.02 | $0.1 | Tools, Vision, Reasoning, JSON |
| `~deepseek/deepseek-flash-latest` | `deepseek` | 1M | $0.02 | $0.1 | Tools, Vision, Reasoning, JSON |
| `sao10k/l3-lunaris-8b` | `sao10k` | 8.2K | $0.04 | $0.05 | JSON |
| `thinkingmachines/inkling-2-mini` | `thinkingmachines` | 1M | $0.0248 | $0.099 | Tools, Vision, Reasoning, JSON |
| `deepseek/deepseek-v4.1-flash-1214:batch` | `deepseek` | 1M | $0.02 | $0.115 | Tools, Vision, Reasoning, JSON |
| `nvidia/nemotron-3.5-lightning` | `nvidia` | 262.1K | $0.025 | $0.1 | Tools, Reasoning, JSON |
| `openai/gpt-oss-20b:batch` | `openai` | 131.1K | $0.024 | $0.112 | Tools, Reasoning, JSON |
| `qwen/qwen4-35b-a3b` | `qwen` | 1M | $0.02 | $0.15 | Tools, Vision, Reasoning, JSON |
| `upstage/solar-mini-4-5` | `upstage` | 524.3K | $0.03 | $0.12 | Tools, Reasoning, JSON |
| `google/gemma-4-26b-a4b-it:tee` | `google` | 262.1K | $0.032 | $0.117 | Tools, Vision, Reasoning, JSON |
| `qwen/qwen3.7-flash` | `qwen` | 1M | $0.03 | $0.13 | Tools, Vision, Reasoning, JSON |
| `openai/gpt-oss-20b` | `openai` | 131.1K | $0.03 | $0.13 | Tools, Reasoning, JSON |
| `openai/gpt-oss-120b:batch` | `openai` | 131.1K | $0.0296 | $0.136 | Tools, Reasoning, JSON |
| `mistralai/mistral-small-24b-instruct-2501` | `mistralai` | 32.8K | $0.05 | $0.08 | JSON |
| `inference-net/schematron-v2-turbo` | `inference-net` | 128K | $0.03 | $0.15 | JSON |
| `amazon/nova-micro-v1` | `amazon` | 128K | $0.035 | $0.14 | Tools |
| `tencent/hy4-flash` | `tencent` | 1M | $0.035 | $0.1405 | Tools, Vision, Reasoning, JSON |
| `tencent/hy4.1-flash` | `tencent` | 1M | $0.035 | $0.1405 | Tools, Vision, Reasoning, JSON |
| `mistralai/mistral-5-nano` | `mistralai` | 1M | $0.042 | $0.12 | Tools, Vision, Reasoning, JSON |
| `google/gemma-3-4b-it` | `google` | 131.1K | $0.05 | $0.1 | Vision, JSON |
| `deepseek/deepseek-v4.1-flash-1017:batch` | `deepseek` | 1M | $0.035 | $0.149 | Tools, Vision, Reasoning, JSON |
| `qwen/qwen4-35b-a3b:tee` | `qwen` | 1M | $0.029 | $0.175 | Tools, Vision, Reasoning, JSON |
| `cohere/command-r7b-12-2024` | `cohere` | 128K | $0.0375 | $0.15 | Tools, JSON |
| `qwen/qwen4-35b-a3b:batch` | `qwen` | 1M | $0.03 | $0.18 | Tools, Vision, Reasoning, JSON |
| `deepseek/deepseek-v4-flash-0731:batch` | `deepseek` | 1M | $0.048 | $0.144 | Tools, Reasoning, JSON |
| `deepseek/deepseek-v4.1-flash:batch` | `deepseek` | 1M | $0.05 | $0.15 | Tools, Vision, Reasoning, JSON |
| `mistralai/ministral-8b-2512:batch` | `mistralai` | 262.1K | $0.075 | $0.075 | Tools, Vision, JSON |
| `google/gemma-3-12b-it` | `google` | 131.1K | $0.05 | $0.15 | Tools, Vision, JSON |
| `tencent/hy-mt2-1.8b` | `tencent` | 8.2K | $0.044 | $0.177 | - |
| `google/gemma-4-31b-it` | `google` | 262.1K | $0.069 | $0.116 | Tools, Vision, Reasoning, JSON |
| `ibm-granite/granite-4.2-8b` | `ibm-granite` | 131.1K | $0.06 | $0.15 | Tools, Reasoning, JSON |
| `google/gemma-4-26b-a4b-it` | `google` | 262.1K | $0.0563 | $0.1688 | Tools, Vision, Reasoning, JSON |
| `microsoft/phi-4` | `microsoft` | 16.4K | $0.07 | $0.14 | JSON |
| `gryphe/mythomax-l2-13b` | `gryphe` | 4.1K | $0.08 | $0.11 | JSON |
| `deepseek/deepseek-v4-flash-0731` | `deepseek` | 1M | $0.06 | $0.18 | Tools, Reasoning, JSON |
| `~deepseek/deepseek-v4-flash-latest` | `deepseek` | 1M | $0.06 | $0.18 | Tools, Reasoning, JSON |
| `prism-ml/ternary-bonsai-2-9b` | `prism-ml` | 262.1K | $0.08 | $0.13 | Tools, Vision, Reasoning, JSON |
| `qwen/qwen3.5-9b` | `qwen` | 262.1K | $0.085 | $0.125 | Tools, Vision, Reasoning, JSON |
| `inference-net/schematron-v2-small` | `inference-net` | 128K | $0.05 | $0.23 | JSON |
| `deepseek/deepseek-v4.1-flash` | `deepseek` | 1M | $0.05 | $0.24 | Tools, Vision, Reasoning, JSON |
| `subquadratic/subq-savant-1.5` | `subquadratic` | 4.2M | $0.05 | $0.25 | Tools, Vision, Reasoning, JSON |
| `openai/gpt-6-luna-pro:batch` | `openai` | 1.1M | $0.05 | $0.25 | Tools, Vision, Reasoning, JSON |
| `openai/gpt-6-luna:batch` | `openai` | 1.1M | $0.05 | $0.25 | Tools, Vision, Reasoning, JSON |
| `anthropic/claude-haiku-5.5:batch` | `anthropic` | 1M | $0.05 | $0.25 | Tools, Vision, Reasoning, JSON |
| `mistralai/ministral-3b-2512` | `mistralai` | 131.1K | $0.1 | $0.1 | Tools, Vision, JSON |
| `rekaai/reka-edge` | `rekaai` | 16.4K | $0.1 | $0.1 | Tools, Vision, JSON |
| `deepseek/deepseek-v4.1-flash-1017` | `deepseek` | 1M | $0.04 | $0.3 | Tools, Vision, Reasoning, JSON |
| `amazon/nova-lite-v1` | `amazon` | 300K | $0.06 | $0.24 | Tools, Vision |
| `thinkingmachines/inkling-2-mini:tee` | `thinkingmachines` | 262.1K | $0.06 | $0.24 | Tools, Vision, Reasoning, JSON |
| `mistralai/mistral-small-3.2-24b-instruct` | `mistralai` | 131.1K | $0.075 | $0.2 | Tools, Vision, JSON |
| `liquid/lfm-3-1.7b` | `liquid` | 262.1K | $0.08 | $0.2 | Tools, Reasoning, JSON |
| `deepseek/deepseek-v4-flash` | `deepseek` | 1M | $0.09 | $0.18 | Tools, Reasoning, JSON |
| `inclusionai/ling-3.1-flash` | `inclusionai` | 1M | $0.075 | $0.225 | Tools, Reasoning, JSON |
| `qwen/qwen3.5-flash-02-23` | `qwen` | 1M | $0.065 | $0.26 | Tools, Vision, Reasoning, JSON |
| `z-ai/glm-5.3-flash` | `z-ai` | 1M | $0.075 | $0.25 | Tools, Vision, Reasoning, JSON |
| `~z-ai/glm-flash-latest` | `z-ai` | 1M | $0.075 | $0.25 | Tools, Vision, Reasoning, JSON |
| `meta-llama/llama-3.2-3b-instruct` | `meta-llama` | 131.1K | $0.05 | $0.33 | JSON |
| `mistralai/mistral-5-flash` | `mistralai` | 1M | $0.084 | $0.24 | Tools, Vision, Reasoning, JSON |
| `bytedance/ui-tars-1.5-7b` | `bytedance` | 128K | $0.1 | $0.2 | Vision, JSON |
| `rekaai/reka-flash-3` | `rekaai` | 65.5K | $0.1 | $0.2 | Reasoning, JSON |
| `tencent/hy-mt2-30b-a3b` | `tencent` | 8.2K | $0.074 | $0.295 | JSON |
| `tencent/hy-mt2-7b` | `tencent` | 8.2K | $0.074 | $0.295 | JSON |
| `qwen/qwen3-32b` | `qwen` | 131.1K | $0.08 | $0.28 | Tools, Reasoning, JSON |
| `mistralai/mistral-small-2603:batch` | `mistralai` | 262.1K | $0.075 | $0.3 | Tools, Vision, Reasoning, JSON |
| `openai/gpt-4o-mini:batch` | `openai` | 128K | $0.075 | $0.3 | Tools, Vision, JSON |
| `openai/gpt-5-nano` | `openai` | 400K | $0.05 | $0.4 | Tools, Vision, Reasoning, JSON |
| `meta/muse-ember-1.1` | `meta` | 1M | $0.07 | $0.35 | Tools, Vision, Reasoning, JSON |
| `qwen/qwen3-30b-a3b-instruct-2507` | `qwen` | 262.1K | $0.09 | $0.3 | Tools, JSON |
| `google/gemma-4-31b-it:tee` | `google` | 262.1K | $0.095 | $0.29 | Tools, Vision, Reasoning, JSON |
| `z-ai/glm-4.7-flash` | `z-ai` | 131.1K | $0.0605 | $0.4 | Tools, Reasoning, JSON |
| `meta-llama/llama-4-scout` | `meta-llama` | 1.3M | $0.1 | $0.3 | Tools, Vision, JSON |
| `mistralai/ministral-8b-2512` | `mistralai` | 262.1K | $0.15 | $0.15 | Tools, Vision, JSON |
| `qwen/qwen3-14b` | `qwen` | 41.0K | $0.12 | $0.24 | Tools, Reasoning, JSON |
| `mistralai/voxtral-small-24b-2507` | `mistralai` | 32.8K | $0.1 | $0.3 | Tools, JSON |
| `qwen/qwen3-30b-a3b-instruct-2507:tee` | `qwen` | 262.1K | $0.1 | $0.32 | Tools, JSON |
| `nvidia/nemotron-3-super-120b-a12b` | `nvidia` | 262.1K | $0.075 | $0.4 | Tools, Reasoning, JSON |
| `upstage/solar-pro-4-contributor` | `upstage` | 524.3K | $0.09 | $0.36 | Tools, Reasoning, JSON |
| `openai/gpt-oss-120b` | `openai` | 131.1K | $0.09 | $0.36 | Tools, Reasoning, JSON |
| `google/gemma-3-27b-it` | `google` | 131.1K | $0.08 | $0.45 | Tools, Vision, JSON |
| `google/gemini-2.5-flash-lite` | `google` | 1M | $0.1 | $0.4 | Tools, Vision, Reasoning, JSON |
| `prime-intellect/intellect-4` | `prime-intellect` | 1M | $0.1 | $0.4 | Tools, Reasoning, JSON |
| `xiaomi/mimo-v2.6-flash` | `xiaomi` | 1M | $0.14 | $0.28 | Tools, Vision, Reasoning, JSON |
| `openai/gpt-4.1-nano` | `openai` | 1M | $0.1 | $0.4 | Tools, Vision, JSON |
| `bytedance-seed/seed-2.0-mini` | `bytedance-seed` | 262.1K | $0.1 | $0.4 | Tools, Vision, Reasoning, JSON |
| `particle-ai/particle-1` | `particle-ai` | 1M | $0.07 | $0.5 | Tools, Vision, Reasoning, JSON |
| `meta-llama/llama-guard-4-12b` | `meta-llama` | 163.8K | $0.18 | $0.18 | Vision |
| `inclusionai/lingsante-3.1-air-vl` | `inclusionai` | 131.1K | $0.12 | $0.36 | Tools, Vision, Reasoning, JSON |
| `prism-ml/ternary-bonsai-2-27b` | `prism-ml` | 262.1K | $0.075 | $0.5 | Tools, Vision, Reasoning, JSON |
| `z-ai/glm-5.3-flash:tee` | `z-ai` | 1M | $0.08 | $0.5 | Tools, Vision, Reasoning, JSON |
| `~z-ai/glm-flash-latest:tee` | `z-ai` | 1M | $0.08 | $0.5 | Tools, Vision, Reasoning, JSON |
| `cognitivecomputations/dolphin-mistral-24b-venice-edition` | `cognitivecomputations` | 128K | $0.1 | $0.45 | JSON |
| `reflection/beam-1.0-501b-a23b` | `reflection` | 1M | $0.125 | $0.4 | Tools, Reasoning, JSON |
| `openai/gpt-6-luna` | `openai` | 1.1M | $0.1 | $0.5 | Tools, Vision, Reasoning, JSON |
| `openai/gpt-6-luna-pro` | `openai` | 1.1M | $0.1 | $0.5 | Tools, Vision, Reasoning, JSON |
| `~openai/gpt-luna-latest` | `openai` | 1.1M | $0.1 | $0.5 | Tools, Vision, Reasoning, JSON |
| `meta/muse-ember` | `meta` | 1M | $0.1 | $0.5 | Tools, Vision, Reasoning, JSON |
| `anthropic/claude-haiku-5.5` | `anthropic` | 1M | $0.1 | $0.5 | Tools, Vision, Reasoning, JSON |
| `~anthropic/claude-haiku-latest` | `anthropic` | 1M | $0.1 | $0.5 | Tools, Vision, Reasoning, JSON |
| `mistralai/ministral-14b-2512` | `mistralai` | 262.1K | $0.2 | $0.2 | Tools, Vision, JSON |
| `liquid/lfm-2.5-24b-a2b` | `liquid` | 128K | $0.05 | $0.7 | Tools, Reasoning, JSON |
| `openai/gpt-oss-120b:tee` | `openai` | 131.1K | $0.12 | $0.5 | Tools, Reasoning, JSON |
| `qwen/qwen3-30b-a3b` | `qwen` | 41.0K | $0.12 | $0.5 | Tools, Reasoning, JSON |
| `openai/gpt-oss-safeguard-20b` | `openai` | 131.1K | $0.17 | $0.36 | Tools, Reasoning, JSON |
| `openai/gpt-5.6-luna-pro:batch` | `openai` | 1.1M | $0.1 | $0.6 | Tools, Vision, Reasoning, JSON |
| `openai/gpt-5.6-luna:batch` | `openai` | 1.1M | $0.1 | $0.6 | Tools, Vision, Reasoning, JSON |
| `mistralai/codestral-2508:batch` | `mistralai` | 256K | $0.15 | $0.45 | Tools, JSON |
| `nvidia/nemotron-3.5-super-vl` | `nvidia` | 1M | $0.15 | $0.47 | Tools, Vision, Reasoning, JSON |
| `qwen/qwen3.8-flash` | `qwen` | 1M | $0.15 | $0.47 | Tools, Vision, Reasoning, JSON |
| `qwen/qwen3.8-omni-flash` | `qwen` | 1M | $0.15 | $0.47 | Tools, Vision, Reasoning, JSON |
| `openai/gpt-5.4-nano:batch` | `openai` | 400K | $0.1 | $0.625 | Tools, Vision, Reasoning, JSON |
| `thinkingmachines/inkling-2-small` | `thinkingmachines` | 1M | $0.15 | $0.5 | Tools, Vision, Reasoning, JSON |
| `minimax/minimax-m3.1-flash` | `minimax` | 1M | $0.15 | $0.6 | Tools, Vision, Reasoning, JSON |
| `upstage/solar-pro4` | `upstage` | 524.3K | $0.15 | $0.6 | Tools, Reasoning, JSON |
| `mistralai/mistral-small-2603` | `mistralai` | 262.1K | $0.15 | $0.6 | Tools, Vision, Reasoning, JSON |
| `qwen/qwen3-coder-30b-a3b-instruct` | `qwen` | 262.1K | $0.15 | $0.6 | Tools, JSON |
| `qwen/qwen3-vl-30b-a3b-instruct` | `qwen` | 262.1K | $0.15 | $0.6 | Tools, Vision, JSON |
| `cohere/command-r-08-2024` | `cohere` | 128K | $0.15 | $0.6 | Tools, JSON |
| `openai/gpt-4o-mini` | `openai` | 128K | $0.15 | $0.6 | Tools, Vision, JSON |
| `openai/gpt-4o-mini-2024-07-18` | `openai` | 128K | $0.15 | $0.6 | Tools, Vision, JSON |
| `google/gemini-3.1-flash-lite:batch` | `google` | 1M | $0.125 | $0.75 | Tools, Vision, Reasoning, JSON |
| `google/gemini-3.1-flash-lite-image:batch` | `google` | 65.5K | $0.125 | $0.75 | Vision, Reasoning, JSON |
| `qwen/qwen3-coder-next:tee` | `qwen` | 262.1K | $0.11 | $0.8 | Tools, JSON |
| `qwen/qwen3-coder-next` | `qwen` | 262.1K | $0.12 | $0.8 | Tools, JSON |
| `qwen/qwen3-vl-30b-a3b-instruct:tee` | `qwen` | 262.1K | $0.17 | $0.65 | Tools, Vision, JSON |
| `deepseek/deepseek-v3.2` | `deepseek` | 163.8K | $0.26 | $0.38 | Tools, Reasoning, JSON |
| `ricursiveai/ripple-65b-preview` | `ricursiveai` | 131.1K | $0.2 | $0.6 | Reasoning, JSON |
| `qwen/qwen3-235b-a22b-2507` | `qwen` | 262.1K | $0.14 | $0.8 | Tools, JSON |
| `deepseek/deepseek-v3.2-exp` | `deepseek` | 163.8K | $0.27 | $0.41 | Tools, Reasoning, JSON |
| `qwen/qwen3.6-35b-a3b` | `qwen` | 262.1K | $0.12 | $0.9 | Tools, Vision, Reasoning, JSON |
| `deepseek/deepseek-v4-flash-vision-exp` | `deepseek` | 1M | $0.2156 | $0.6468 | Tools, Vision, Reasoning, JSON |
| `qwen/qwen3-next-80b-a3b-instruct` | `qwen` | 262.1K | $0.09 | $1.10 | Tools, JSON |
| `qwen/qwen3.8-27b:tee` | `qwen` | 262.1K | $0.04 | $1.25 | Tools, Vision, Reasoning, JSON |
| `openai/gpt-4.1-mini:batch` | `openai` | 1M | $0.2 | $0.8 | Tools, Vision, JSON |
| `kt/midm-k-3.0-pro` | `kt` | 261.8K | $0.2 | $0.8 | Tools, Reasoning, JSON |
| `thedrummer/cydonia-24b-v4.1` | `thedrummer` | 131.1K | $0.3 | $0.5 | JSON |
| `qwen/qwen3.5-35b-a3b` | `qwen` | 262.1K | $0.14 | $1.00 | Tools, Vision, Reasoning, JSON |
| `qwen/qwen-2.5-72b-instruct` | `qwen` | 32.8K | $0.36 | $0.4 | Tools, JSON |
| `mistralai/mistral-large-2512:batch` | `mistralai` | 262.1K | $0.25 | $0.75 | Tools, Vision, JSON |
| `qwen/qwen3-vl-8b-instruct` | `qwen` | 262.1K | $0.25 | $0.75 | Tools, Vision, JSON |
| `minimax/minimax-m3:batch` | `minimax` | 524.3K | $0.224 | $0.88 | Tools, Vision, Reasoning, JSON |
| `qwen/qwen-plus` | `qwen` | 1M | $0.26 | $0.78 | Tools, JSON |
| `qwen/qwen3-coder-flash` | `qwen` | 1M | $0.195 | $0.975 | Tools, JSON |
| `thedrummer/unslopnemo-12b` | `thedrummer` | 1M | $0.4 | $0.4 | JSON |
| `mistralai/mistral-small-3.1-24b-instruct` | `mistralai` | 128K | $0.351 | $0.555 | Tools, Vision, JSON |
| `qwen/qwen3.7-plus:batch` | `qwen` | 262.1K | $0.23 | $0.92 | Tools, Vision, Reasoning, JSON |
| `meta/muse-glimmer-30b:batch` | `meta` | 131.1K | $0.24 | $0.96 | Tools, Vision, Reasoning, JSON |
| `qwen/qwen3.6-flash` | `qwen` | 1M | $0.1875 | $1.12 | Tools, Vision, Reasoning, JSON |
| `google/gemini-3.5-flash-lite:batch` | `google` | 1M | $0.15 | $1.25 | Tools, Vision, Reasoning, JSON |
| `deepseek/deepseek-chat-v3.1` | `deepseek` | 163.8K | $0.25 | $0.95 | Tools, Reasoning, JSON |
| `z-ai/glm-4.5-air` | `z-ai` | 131.1K | $0.2 | $1.10 | Tools, Reasoning |
| `deepseek/deepseek-v4.1-flash-1214:tee` | `deepseek` | 1M | $0.21 | $1.10 | Tools, Vision, Reasoning, JSON |
| `~deepseek/deepseek-flash-latest:tee` | `deepseek` | 1M | $0.21 | $1.10 | Tools, Vision, Reasoning, JSON |
| `stepfun/step-3.7-flash` | `stepfun` | 256K | $0.2 | $1.15 | Tools, Vision, Reasoning, JSON |
| `deepseek/deepseek-chat-v3-0324` | `deepseek` | 163.8K | $0.25 | $1.00 | Tools, JSON |
| `openai/gpt-5.6-luna` | `openai` | 1.1M | $0.2 | $1.20 | Tools, Vision, Reasoning, JSON |
| `openai/gpt-5.6-luna-pro` | `openai` | 1.1M | $0.2 | $1.20 | Tools, Vision, Reasoning, JSON |
| `inclusionai/ling-3.2-flash` | `inclusionai` | 262.1K | $0.3 | $0.9 | Tools, Vision, Reasoning, JSON |
| `mistralai/codestral-2508` | `mistralai` | 256K | $0.3 | $0.9 | Tools, JSON |
| `z-ai/glm-4.6v` | `z-ai` | 131.1K | $0.3 | $0.9 | Tools, Vision, Reasoning |
| `deepseek/deepseek-chat` | `deepseek` | 163.8K | $0.2574 | $1.03 | Tools, JSON |
| `deepseek/deepseek-v3.1-terminus` | `deepseek` | 163.8K | $0.27 | $1.00 | Tools, Reasoning, JSON |
| `openai/gpt-5.4-nano` | `openai` | 400K | $0.2 | $1.25 | Tools, Vision, Reasoning, JSON |
| `thinkingmachines/inkling-2-small:tee` | `thinkingmachines` | 524.3K | $0.3 | $1.00 | Tools, Vision, Reasoning, JSON |
| `qwen/qwen3-coder` | `qwen` | 262.1K | $0.3 | $1.00 | Tools, JSON |
| `perceptron/perceptron-mk1.5` | `perceptron` | 36.9K | $0.15 | $1.50 | Tools, Vision, Reasoning, JSON |
| `perceptron/perceptron-mk1` | `perceptron` | 32.8K | $0.15 | $1.50 | Vision, Reasoning, JSON |
| `baidu/ernie-5.5-flash-preview` | `baidu` | 1M | $0.28 | $1.13 | Tools, Reasoning, JSON |
| `thinkingmachines/inkling-small:batch` | `thinkingmachines` | 524.3K | $0.36 | $0.96 | Tools, Vision, Reasoning |
| `meta-llama/llama-4-maverick` | `meta-llama` | 524.3K | $0.35 | $1.00 | Tools, Vision, JSON |
| `meta/muse-glimmer-1.5` | `meta` | 1M | $0.29 | $1.20 | Tools, Vision, Reasoning, JSON |
| `z-ai/glm-5.3:batch` | `z-ai` | 1M | $0.28 | $1.25 | Tools, Reasoning, JSON |
| `deepseek/deepseek-v4.1-flash-1017:tee` | `deepseek` | 1M | $0.3 | $1.20 | Tools, Vision, Reasoning, JSON |
| `meta/muse-glimmer-1.5:tee` | `meta` | 1M | $0.3 | $1.20 | Tools, Vision, Reasoning, JSON |
| `minimax/minimax-m3` | `minimax` | 1M | $0.3 | $1.20 | Tools, Vision, Reasoning, JSON |
| `moonshotai/kimi-k3.2-flash` | `moonshotai` | 1M | $0.3 | $1.20 | Tools, Vision, Reasoning, JSON |
| `motif-technologies/motif-3` | `motif-technologies` | 262.1K | $0.3 | $1.20 | Tools, Reasoning, JSON |
| `nvidia/nemotron-3-ultra-550b-a55b` | `nvidia` | 262.1K | $0.3 | $1.20 | Tools, Reasoning, JSON |
| `meta/muse-glimmer-30b` | `meta` | 131.1K | $0.3 | $1.20 | Tools, Vision, Reasoning, JSON |
| `minimax/minimax-m2.5` | `minimax` | 65.5K | $0.3 | $1.20 | Tools, Reasoning, JSON |
| `xiaomi/mimo-v2.6-pro` | `xiaomi` | 1M | $0.435 | $0.87 | Tools, Vision, Reasoning, JSON |
| `qwen/qwen3.7-plus` | `qwen` | 1M | $0.32 | $1.28 | Tools, Vision, Reasoning, JSON |
| `google/gemini-3-flash-preview:batch` | `google` | 1M | $0.25 | $1.50 | Tools, Vision, Reasoning, JSON |
| `google/gemini-3.1-flash-lite` | `google` | 1M | $0.25 | $1.50 | Tools, Vision, Reasoning, JSON |
| `google/gemini-3.1-flash-lite-preview` | `google` | 1M | $0.25 | $1.50 | Tools, Vision, Reasoning, JSON |
| `google/gemini-3.1-flash-lite-image` | `google` | 65.5K | $0.25 | $1.50 | Vision, Reasoning, JSON |
| `morph/morph-v3-large:batch` | `morph` | 262.1K | $0.45 | $0.95 | JSON |
| `qwen/qwen3.5-plus-02-15` | `qwen` | 1M | $0.26 | $1.56 | Tools, Vision, Reasoning, JSON |
| `z-ai/glm-5.3-flashx` | `z-ai` | 1M | $0.37 | $1.25 | Tools, Vision, Reasoning, JSON |
| `z-ai/glm-5.3-flashx-legal` | `z-ai` | 1M | $0.37 | $1.25 | Tools, Vision, Reasoning, JSON |
| `cohere/command-a-plus` | `cohere` | 192K | $0.3 | $1.50 | Tools, Vision, Reasoning, JSON |
| `qwen/qwen3.8-27b` | `qwen` | 1M | $0.04 | $2.30 | Tools, Vision, Reasoning, JSON |
| `thedrummer/skyfall-36b-v2` | `thedrummer` | 32.8K | $0.55 | $0.8 | JSON |
| `qwen/qwen3.8-27b:batch` | `qwen` | 262.1K | $0.16 | $2.00 | Tools, Vision, Reasoning, JSON |
| `xiaomi/mimo-v2.6-flash-mopd` | `xiaomi` | 1M | $0.5 | $1.00 | Tools, Vision, Reasoning, JSON |
| `inclusionai/ling-3.2-air` | `inclusionai` | 262.1K | $0.5 | $1.00 | Tools, Vision, Reasoning |
| `tencent/hy4` | `tencent` | 1M | $0.417 | $1.25 | Tools, Vision, Reasoning, JSON |
| `qwen/qwen3-vl-235b-a22b-instruct` | `qwen` | 262.1K | $0.21 | $1.90 | Tools, Vision, JSON |
| `qwen/qwen3.5-27b:tee` | `qwen` | 262.1K | $0.225 | $1.88 | Tools, Vision, Reasoning, JSON |
| `meta-llama/llama-3.3-70b-instruct` | `meta-llama` | 131.1K | $0.59 | $0.79 | Tools, JSON |
| `google/gemma-2-27b-it` | `google` | 8.2K | $0.65 | $0.65 | JSON |
| `qwen/qwen3.5-plus-20260420` | `qwen` | 1M | $0.3 | $1.80 | Tools, Vision, Reasoning, JSON |
| `openai/gpt-5-mini` | `openai` | 400K | $0.25 | $2.00 | Tools, Vision, Reasoning, JSON |
| `openai/gpt-5.1-codex-mini` | `openai` | 400K | $0.25 | $2.00 | Tools, Vision, Reasoning, JSON |
| `bytedance-seed/seed-2.0-lite` | `bytedance-seed` | 262.1K | $0.25 | $2.00 | Tools, Vision, Reasoning, JSON |
| `openai/gpt-4.1-mini` | `openai` | 1M | $0.4 | $1.60 | Tools, Vision, JSON |
| `qwen/qwen3.5-122b-a10b` | `qwen` | 262.1K | $0.26 | $2.08 | Tools, Vision, Reasoning, JSON |
| `meta-llama/llama-3.1-70b-instruct` | `meta-llama` | 131.1K | $0.72 | $0.72 | Tools |
| `amazon/ergo-1.0:batch` | `amazon` | 1M | $0.485 | $1.47 | Tools, Reasoning, JSON |
| `qwen/qwen3.6-plus` | `qwen` | 1M | $0.325 | $1.95 | Tools, Vision, Reasoning, JSON |
| `z-ai/glm-4.7` | `z-ai` | 202.8K | $0.4 | $1.75 | Tools, Reasoning, JSON |
| `qwen/qwen-2.5-coder-32b-instruct` | `qwen` | 32.8K | $0.66 | $1.00 | JSON |
| `google/gemini-3.6-flash:batch` | `google` | 1M | $0.375 | $1.88 | Tools, Vision, Reasoning, JSON |
| `google/gemini-3.7-flash:batch` | `google` | 1M | $0.375 | $1.88 | Tools, Vision, Reasoning, JSON |
| `google/gemini-3.8-flash:batch` | `google` | 1M | $0.375 | $1.88 | Tools, Vision, Reasoning, JSON |
| `mistralai/mistral-large-2512` | `mistralai` | 262.1K | $0.5 | $1.50 | Tools, Vision, JSON |
| `radixark/daisyrose-27b` | `radixark` | 262.1K | $0.2 | $2.50 | Tools, Vision, Reasoning, JSON |
| `z-ai/glm-5.3` | `z-ai` | 1M | $0.45 | $2.00 | Tools, Reasoning, JSON |
| `openai/gpt-5.4-mini:batch` | `openai` | 400K | $0.375 | $2.25 | Tools, Vision, Reasoning, JSON |
| `qwen/qwen3.5-27b` | `qwen` | 262.1K | $0.26 | $2.60 | Tools, Vision, Reasoning, JSON |
| `google/gemini-3.5-flash-lite` | `google` | 1M | $0.3 | $2.50 | Tools, Vision, Reasoning, JSON |
| `qwen/qwen2.5-vl-72b-instruct` | `qwen` | 128K | $0.8 | $1.00 | Vision, JSON |
| `google/gemini-2.5-flash-image` | `google` | 32.8K | $0.3 | $2.50 | Vision, JSON |
| `aion-labs/aion-3.5-mini` | `aion-labs` | 262.1K | $0.7 | $1.40 | Tools, Reasoning, JSON |
| `z-ai/glm-4.6` | `z-ai` | 202.8K | $0.5 | $2.00 | Tools, Reasoning, JSON |
| `aion-labs/aion-3.0-mini` | `aion-labs` | 131.1K | $0.7 | $1.40 | Tools, Reasoning, JSON |
| `morph/morph-v3-fast` | `morph` | 262.1K | $0.8 | $1.20 | JSON |
| `minimax/minimax-m2.7` | `minimax` | 196.6K | $0.6 | $1.80 | Tools, Reasoning |
| `deepseek/deepseek-r1-0528` | `deepseek` | 163.8K | $0.5 | $2.15 | Tools, Reasoning, JSON |
| `z-ai/glm-5` | `z-ai` | 204.8K | $0.6 | $1.92 | Tools, Reasoning, JSON |
| `amazon/nova-2-lite-v1` | `amazon` | 1M | $0.33 | $2.75 | Tools, Vision, Reasoning |
| `relace/relace-apply-3` | `relace` | 256K | $0.85 | $1.25 | - |
| `qwen/qwen3.6-27b:tee` | `qwen` | 262.1K | $0.31 | $3.04 | Tools, Vision, Reasoning, JSON |
| `openai/gpt-6.1-terra-pro:batch` | `openai` | 1.1M | $0.5 | $2.50 | Tools, Vision, Reasoning, JSON |
| `openai/gpt-6.1-terra:batch` | `openai` | 1.1M | $0.5 | $2.50 | Tools, Vision, Reasoning, JSON |
| `bytedance-seed/seed-2-1-turbo` | `bytedance-seed` | 262.1K | $0.5 | $2.50 | Tools, Vision, Reasoning, JSON |
| `anthropic/claude-haiku-4.5:batch` | `anthropic` | 200K | $0.5 | $2.50 | Tools, Vision, Reasoning, JSON |
| `aion-labs/aion-2.0` | `aion-labs` | 131.1K | $0.8 | $1.60 | Tools, Reasoning, JSON |
| `perplexity/sonar` | `perplexity` | 127.1K | $1.00 | $1.00 | Vision |
| `aion-labs/aion-rp-llama-3.1-8b` | `aion-labs` | 32.8K | $0.8 | $1.60 | - |

## Frontier & Reasoning Tier

| Model ID | Provider | Context | Input $/1M | Output $/1M | Capabilities |
| --- | --- | ---: | ---: | ---: | --- |
| `openai/gpt-6.2-cyber` | `openai` | 1.1M | $40.00 | $200.00 | Reasoning, JSON |
| `openai/gpt-5.4-pro` | `openai` | 1.1M | $30.00 | $180.00 | Tools, Vision, Reasoning, JSON |
| `openai/gpt-5.5-pro` | `openai` | 1.1M | $30.00 | $180.00 | Tools, Vision, Reasoning, JSON |
| `openai/gpt-5.2-pro` | `openai` | 400K | $21.00 | $168.00 | Tools, Vision, Reasoning, JSON |
| `openai/gpt-5.4-pro:batch` | `openai` | 1.1M | $15.00 | $90.00 | Tools, Vision, Reasoning, JSON |
| `openai/gpt-5.5-pro:batch` | `openai` | 1.1M | $15.00 | $90.00 | Tools, Vision, Reasoning, JSON |
| `anthropic/claude-opus-4.1` | `anthropic` | 200K | $15.00 | $75.00 | Tools, Vision, Reasoning |
| `openai/gpt-5.2-pro:batch` | `openai` | 400K | $10.50 | $84.00 | Tools, Vision, Reasoning, JSON |
| `openai/gpt-5.6-cyber` | `openai` | 400K | $12.50 | $75.00 | Tools, Vision, Reasoning, JSON |
| `anthropic/claude-fable-5` | `anthropic` | 1M | $10.00 | $50.00 | Tools, Vision, Reasoning, JSON |
| `anthropic/claude-fable-5.1` | `anthropic` | 1M | $10.00 | $50.00 | Tools, Vision, Reasoning, JSON |
| `anthropic/claude-mythos-5` | `anthropic` | 1M | $10.00 | $50.00 | Tools, Vision, Reasoning, JSON |
| `anthropic/claude-mythos-5.1` | `anthropic` | 1M | $10.00 | $50.00 | Tools, Vision, Reasoning, JSON |
| `openai/gpt-6-astra` | `openai` | 1.1M | $10.00 | $50.00 | Tools, Vision, Reasoning, JSON |
| `openai/gpt-6-astra-pro` | `openai` | 1.1M | $10.00 | $50.00 | Tools, Vision, Reasoning, JSON |
| `anthropic/claude-fable-5.2` | `anthropic` | 1M | $8.00 | $40.00 | Tools, Vision, Reasoning, JSON |
| `anthropic/claude-mythos-5.2` | `anthropic` | 1M | $8.00 | $40.00 | Tools, Vision, Reasoning, JSON |
| `openai/gpt-6.2-astra` | `openai` | 1.1M | $8.00 | $40.00 | Tools, Vision, Reasoning, JSON |
| `openai/gpt-6.2-astra-pro` | `openai` | 1.1M | $8.00 | $40.00 | Tools, Vision, Reasoning, JSON |
| `openai/gpt-6.3-astra` | `openai` | 1.1M | $8.00 | $40.00 | Tools, Vision, Reasoning, JSON |
| `~anthropic/claude-fable-latest` | `anthropic` | 1M | $8.00 | $40.00 | Tools, Vision, Reasoning, JSON |
| `~openai/gpt-astra-latest` | `openai` | 1.1M | $8.00 | $40.00 | Tools, Vision, Reasoning, JSON |
| `anthropic/claude-opus-4.1:batch` | `anthropic` | 200K | $7.50 | $37.50 | Tools, Vision, Reasoning, JSON |
| `openai/gpt-5.6-sol` | `openai` | 1.1M | $5.50 | $33.00 | Tools, Vision, Reasoning, JSON |
| `openai/gpt-5.5` | `openai` | 1.1M | $5.00 | $30.00 | Tools, Vision, Reasoning, JSON |
| `openai/gpt-5.6-sol-pro` | `openai` | 1.1M | $5.00 | $30.00 | Tools, Vision, Reasoning, JSON |
| `openai/gpt-chat-latest` | `openai` | 400K | $5.00 | $30.00 | Tools, Vision, JSON |
| `sakana/fugu-ultra` | `sakana` | 1M | $5.00 | $30.00 | Tools, Vision, Reasoning, JSON |
| `sakana/fugu-ultra-v2` | `sakana` | 1M | $5.00 | $30.00 | Tools, Vision, Reasoning, JSON |
| `anthropic/claude-fable-5.1:batch` | `anthropic` | 1M | $5.00 | $25.00 | Tools, Vision, Reasoning, JSON |
| `anthropic/claude-fable-5:batch` | `anthropic` | 1M | $5.00 | $25.00 | Tools, Vision, Reasoning, JSON |
| `anthropic/claude-opus-4.5` | `anthropic` | 200K | $5.00 | $25.00 | Tools, Vision, Reasoning, JSON |
| `anthropic/claude-opus-4.6` | `anthropic` | 1M | $5.00 | $25.00 | Tools, Vision, Reasoning, JSON |
| `anthropic/claude-opus-4.7` | `anthropic` | 1M | $5.00 | $25.00 | Tools, Vision, Reasoning, JSON |
| `anthropic/claude-opus-4.8` | `anthropic` | 1M | $5.00 | $25.00 | Tools, Vision, Reasoning, JSON |
| `anthropic/claude-opus-5` | `anthropic` | 1M | $5.00 | $25.00 | Tools, Vision, Reasoning, JSON |
| `openai/gpt-6-astra-pro:batch` | `openai` | 1.1M | $5.00 | $25.00 | Tools, Vision, Reasoning, JSON |
| `openai/gpt-6-astra:batch` | `openai` | 1.1M | $5.00 | $25.00 | Tools, Vision, Reasoning, JSON |
| `openai/gpt-5.4-image-2` | `openai` | 272K | $8.00 | $15.00 | Vision, Reasoning, JSON |
| `juice/juice-1` | `juice` | 32K | $4.00 | $22.00 | Vision |
| `anthropic/claude-fable-5.2:batch` | `anthropic` | 1M | $4.00 | $20.00 | Tools, Vision, Reasoning, JSON |
| `anthropic/claude-opus-5.5` | `anthropic` | 1M | $4.00 | $20.00 | Tools, Vision, Reasoning, JSON |
| `anthropic/claude-opus-5.6` | `anthropic` | 1M | $4.00 | $20.00 | Tools, Vision, Reasoning, JSON |
| `google/gemini-4-argon` | `google` | 1M | $4.00 | $20.00 | Tools, Vision, Reasoning, JSON |
| `google/gemini-4-carbon` | `google` | 1M | $4.00 | $20.00 | Tools, Vision, Reasoning, JSON |
| `meta/muse-wonder` | `meta` | 1M | $4.00 | $20.00 | Tools, Vision, Reasoning, JSON |
| `openai/gpt-6.2-astra-pro:batch` | `openai` | 1.1M | $4.00 | $20.00 | Tools, Vision, Reasoning, JSON |
| `openai/gpt-6.2-astra:batch` | `openai` | 1.1M | $4.00 | $20.00 | Tools, Vision, Reasoning, JSON |
| `openai/gpt-6.3-astra:batch` | `openai` | 1.1M | $4.00 | $20.00 | Tools, Vision, Reasoning, JSON |
| `~anthropic/claude-opus-latest` | `anthropic` | 1M | $4.00 | $20.00 | Tools, Vision, Reasoning, JSON |
| `~google/gemini-carbon-latest` | `google` | 1M | $4.00 | $20.00 | Tools, Vision, Reasoning, JSON |
| `~google/gemini-pro-latest` | `google` | 1M | $4.00 | $20.00 | Tools, Vision, Reasoning, JSON |
| `openai/gpt-4o-2024-05-13` | `openai` | 128K | $5.00 | $15.00 | Tools, Vision, JSON |
| `anthropic/claude-sonnet-4.5` | `anthropic` | 1M | $3.00 | $15.00 | Tools, Vision, Reasoning, JSON |
| `anthropic/claude-sonnet-4.6` | `anthropic` | 1M | $3.00 | $15.00 | Tools, Vision, Reasoning, JSON |
| `fireworks/ember-1` | `fireworks` | 1M | $3.00 | $15.00 | Tools, Vision, Reasoning, JSON |
| `google/gemini-4-neon` | `google` | 1M | $3.00 | $15.00 | Tools, Vision, Reasoning, JSON |
| `perplexity/sonar-pro` | `perplexity` | 200K | $3.00 | $15.00 | Vision |
| `perplexity/sonar-pro-search` | `perplexity` | 200K | $3.00 | $15.00 | Vision, Reasoning, JSON |
| `qwen/qwen3.8-max-prime` | `qwen` | 1M | $4.00 | $12.00 | Tools, Vision, Reasoning, JSON |
| `~google/gemini-neon-latest` | `google` | 1M | $3.00 | $15.00 | Tools, Vision, Reasoning, JSON |
| `openai/gpt-5.4` | `openai` | 1.1M | $2.50 | $15.00 | Tools, Vision, Reasoning, JSON |
| `openai/gpt-5.5:batch` | `openai` | 1.1M | $2.50 | $15.00 | Tools, Vision, Reasoning, JSON |
| `openai/gpt-5.6-sol-pro:batch` | `openai` | 1.1M | $2.50 | $15.00 | Tools, Vision, Reasoning, JSON |
| `openai/gpt-5.6-sol:batch` | `openai` | 1.1M | $2.50 | $15.00 | Tools, Vision, Reasoning, JSON |
| `xiaomi/mimo-v2.6-pro-ultraspeed` | `xiaomi` | 1M | $4.35 | $8.70 | Tools, Vision, Reasoning, JSON |
| `moonshotai/kimi-k3.1-pro:tee` | `moonshotai` | 1M | $2.70 | $13.50 | Tools, Vision, Reasoning, JSON |
| `~moonshotai/kimi-pro-latest:tee` | `moonshotai` | 1M | $2.70 | $13.50 | Tools, Vision, Reasoning, JSON |
| `anthropic/claude-opus-4.5:batch` | `anthropic` | 200K | $2.50 | $12.50 | Tools, Vision, Reasoning, JSON |
| `anthropic/claude-opus-4.6:batch` | `anthropic` | 1M | $2.50 | $12.50 | Tools, Vision, Reasoning, JSON |
| `anthropic/claude-opus-4.7:batch` | `anthropic` | 1M | $2.50 | $12.50 | Tools, Vision, Reasoning, JSON |
| `anthropic/claude-opus-4.8:batch` | `anthropic` | 1M | $2.50 | $12.50 | Tools, Vision, Reasoning, JSON |
| `anthropic/claude-opus-5:batch` | `anthropic` | 1M | $2.50 | $12.50 | Tools, Vision, Reasoning, JSON |
| `openai/gpt-5.2` | `openai` | 400K | $1.75 | $14.00 | Tools, Vision, Reasoning, JSON |
| `openai/gpt-5.2-chat` | `openai` | 128K | $1.75 | $14.00 | Tools, Vision, JSON |
| `openai/gpt-5.2-codex` | `openai` | 400K | $1.75 | $14.00 | Tools, Vision, Reasoning, JSON |
| `openai/gpt-5.3-codex` | `openai` | 400K | $1.75 | $14.00 | Tools, Vision, Reasoning, JSON |
| `moonshotai/kimi-k3:batch` | `moonshotai` | 1M | $2.28 | $11.40 | Tools, Vision, Reasoning, JSON |
| `google/gemini-3-pro-image` | `google` | 131.1K | $2.00 | $12.00 | Tools, Vision, Reasoning, JSON |
| `google/gemini-3-pro-image-preview` | `google` | 65.5K | $2.00 | $12.00 | Vision, Reasoning, JSON |
| `google/gemini-3.1-pro-preview` | `google` | 1M | $2.00 | $12.00 | Tools, Vision, Reasoning, JSON |
| `google/gemini-3.1-pro-preview-customtools` | `google` | 1M | $2.00 | $12.00 | Tools, Vision, Reasoning, JSON |
| `openai/gpt-5.6-terra` | `openai` | 1.1M | $2.00 | $12.00 | Tools, Vision, Reasoning, JSON |
| `openai/gpt-5.6-terra-pro` | `openai` | 1.1M | $2.00 | $12.00 | Tools, Vision, Reasoning, JSON |
| `cohere/command-a` | `cohere` | 256K | $2.50 | $10.00 | Tools, JSON |
| `cohere/command-r-plus-08-2024` | `cohere` | 128K | $2.50 | $10.00 | Tools, JSON |
| `openai/gpt-4o` | `openai` | 128K | $2.50 | $10.00 | Tools, Vision, JSON |
| `openai/gpt-4o-2024-08-06` | `openai` | 128K | $2.50 | $10.00 | Tools, Vision, JSON |
| `openai/gpt-4o-2024-11-20` | `openai` | 128K | $2.50 | $10.00 | Tools, Vision, JSON |
| `openai/gpt-audio` | `openai` | 128K | $2.50 | $10.00 | Tools, JSON |
| `moonshotai/kimi-k3` | `moonshotai` | 1M | $0.192 | $15.90 | Tools, Vision, Reasoning, JSON |
| `~moonshotai/kimi-latest` | `moonshotai` | 1M | $0.192 | $15.90 | Tools, Vision, Reasoning, JSON |
| `anthropic/claude-opus-5.5:batch` | `anthropic` | 1M | $2.00 | $10.00 | Tools, Vision, Reasoning, JSON |
| `anthropic/claude-opus-5.6:batch` | `anthropic` | 1M | $2.00 | $10.00 | Tools, Vision, Reasoning, JSON |
| `anthropic/claude-sonnet-5` | `anthropic` | 1M | $2.00 | $10.00 | Tools, Vision, Reasoning, JSON |
| `anthropic/claude-sonnet-5.5` | `anthropic` | 1M | $2.00 | $10.00 | Tools, Vision, Reasoning, JSON |
| `anthropic/claude-sonnet-5.6` | `anthropic` | 1M | $2.00 | $10.00 | Tools, Vision, Reasoning, JSON |
| `google/gemini-4-argon:batch` | `google` | 1M | $2.00 | $10.00 | Tools, Vision, Reasoning, JSON |
| `google/gemini-4-carbon:batch` | `google` | 1M | $2.00 | $10.00 | Tools, Vision, Reasoning, JSON |
| `openai/gpt-6-sol` | `openai` | 1.1M | $2.00 | $10.00 | Tools, Vision, Reasoning, JSON |
| `openai/gpt-6-sol-pro` | `openai` | 1.1M | $2.00 | $10.00 | Tools, Vision, Reasoning, JSON |
| `openai/gpt-6.1-sol` | `openai` | 1.1M | $2.00 | $10.00 | Tools, Vision, Reasoning, JSON |
| `openai/gpt-6.1-sol-pro` | `openai` | 1.1M | $2.00 | $10.00 | Tools, Vision, Reasoning, JSON |
| `openai/gpt-6.2-sol` | `openai` | 1.1M | $2.00 | $10.00 | Tools, Vision, Reasoning, JSON |
| `openai/gpt-6.2-sol-pro` | `openai` | 1.1M | $2.00 | $10.00 | Tools, Vision, Reasoning, JSON |
| `~anthropic/claude-sonnet-latest` | `anthropic` | 1M | $2.00 | $10.00 | Tools, Vision, Reasoning, JSON |
| `~openai/gpt-sol-latest` | `openai` | 1.1M | $2.00 | $10.00 | Tools, Vision, Reasoning, JSON |
| `aion-labs/aion-3.0` | `aion-labs` | 131.1K | $3.00 | $6.00 | Tools, Reasoning, JSON |
| `aion-labs/aion-3.5` | `aion-labs` | 262.1K | $3.00 | $6.00 | Tools, Reasoning, JSON |
| `openai/gpt-4.1` | `openai` | 1M | $2.00 | $8.00 | Tools, Vision, JSON |
| `perplexity/sonar-deep-research` | `perplexity` | 128K | $2.00 | $8.00 | Reasoning |
| `perplexity/sonar-reasoning-pro` | `perplexity` | 128K | $2.00 | $8.00 | Vision, Reasoning |
| `google/gemini-2.5-pro-preview` | `google` | 1M | $1.25 | $10.00 | Tools, Vision, Reasoning, JSON |
| `openai/gpt-5` | `openai` | 400K | $1.25 | $10.00 | Tools, Vision, Reasoning, JSON |
| `openai/gpt-5.1` | `openai` | 400K | $1.25 | $10.00 | Tools, Vision, Reasoning, JSON |
| `openai/gpt-5.1-codex` | `openai` | 400K | $1.25 | $10.00 | Tools, Vision, Reasoning, JSON |
| `openai/gpt-5.1-codex-max` | `openai` | 400K | $1.25 | $10.00 | Tools, Vision, Reasoning, JSON |
| `google/gemini-3.5-flash` | `google` | 1M | $1.50 | $9.00 | Tools, Vision, Reasoning, JSON |
| `google/gemini-omni-1.1-flash` | `google` | 131.1K | $1.50 | $9.00 | Vision, Reasoning |
| `google/gemini-omni-1.2-flash` | `google` | 131.1K | $1.50 | $9.00 | Vision, Reasoning |
| `z-ai/glm-5.1` | `z-ai` | 204.8K | $1.95 | $6.20 | Tools, Reasoning, JSON |
| `z-ai/glm-5.1:tee` | `z-ai` | 202.8K | $1.95 | $6.20 | Tools, Reasoning, JSON |
| `anthropic/claude-sonnet-4.6:batch` | `anthropic` | 1M | $1.50 | $7.50 | Tools, Vision, Reasoning, JSON |
| `google/gemini-4-hydrogen` | `google` | 1M | $1.50 | $7.50 | Tools, Vision, Reasoning, JSON |
| `google/gemini-4-neon:batch` | `google` | 1M | $1.50 | $7.50 | Tools, Vision, Reasoning, JSON |
| `google/gemini-helium` | `google` | 1M | $1.50 | $7.50 | Tools, Vision, Reasoning, JSON |
| `google/gemini-nano-banana-2.1` | `google` | 65.5K | $1.50 | $7.50 | Tools, Vision, Reasoning, JSON |
| `google/gemini-nano-banana-3` | `google` | 131.1K | $1.50 | $7.50 | Tools, Vision, Reasoning |
| `mistralai/mistral-medium-3-5` | `mistralai` | 262.1K | $1.50 | $7.50 | Tools, Vision, Reasoning, JSON |
| `mistralai/pixtral-large-2502` | `mistralai` | 128K | $2.00 | $6.00 | Vision |
| `qwen/qwen3.8-2.4t-a95b` | `qwen` | 1M | $2.00 | $6.00 | Tools, Reasoning, JSON |
| `qwen/qwen3.8-max-0902` | `qwen` | 1M | $2.00 | $6.00 | Tools, Vision, Reasoning, JSON |
| `sakana/fugu-max` | `sakana` | 1M | $2.00 | $6.00 | Tools, Vision, Reasoning, JSON |
| `x-ai/grok-4.5` | `x-ai` | 500K | $2.00 | $6.00 | Tools, Vision, Reasoning, JSON |
| `x-ai/grok-4.6` | `x-ai` | 500K | $2.00 | $6.00 | Tools, Vision, Reasoning, JSON |
| `x-ai/grok-4.7` | `x-ai` | 500K | $2.00 | $6.00 | Tools, Vision, Reasoning, JSON |
| `~google/gemini-flash-latest` | `google` | 1M | $1.50 | $7.50 | Tools, Vision, Reasoning, JSON |
| `~google/gemini-helium-latest` | `google` | 1M | $1.50 | $7.50 | Tools, Vision, Reasoning, JSON |
| `~x-ai/grok-latest` | `x-ai` | 500K | $2.00 | $6.00 | Tools, Vision, Reasoning, JSON |
| `sakana/sakana-namazu` | `sakana` | 262.1K | $1.90 | $6.00 | Tools, Vision, Reasoning, JSON |
| `openai/gpt-5.4:batch` | `openai` | 1.1M | $1.25 | $7.50 | Tools, Vision, Reasoning, JSON |
| `z-ai/glm-5.3:tee` | `z-ai` | 1M | $1.80 | $5.75 | Tools, Reasoning, JSON |
| `~z-ai/glm-latest:tee` | `z-ai` | 1M | $1.80 | $5.75 | Tools, Reasoning, JSON |
| `z-ai/glm-5.3-prime` | `z-ai` | 1M | $1.68 | $5.28 | Tools, Reasoning, JSON |
| `amazon/ergo-1.0:tee` | `amazon` | 1M | $1.60 | $5.05 | Tools, Reasoning, JSON |
| `openai/gpt-5.2:batch` | `openai` | 400K | $0.875 | $7.00 | Tools, Vision, Reasoning, JSON |
| `x-ai/grok-4.6:batch` | `x-ai` | 500K | $1.60 | $4.80 | Tools, Vision, Reasoning, JSON |
| `x-ai/grok-4.7:batch` | `x-ai` | 500K | $1.60 | $4.80 | Tools, Vision, Reasoning, JSON |
| `google/gemini-3.1-pro-preview:batch` | `google` | 1M | $1.00 | $6.00 | Tools, Vision, Reasoning, JSON |
| `openai/gpt-5.6-terra-pro:batch` | `openai` | 1.1M | $1.00 | $6.00 | Tools, Vision, Reasoning, JSON |
| `openai/gpt-5.6-terra:batch` | `openai` | 1.1M | $1.00 | $6.00 | Tools, Vision, Reasoning, JSON |
| `deepseek/deepseek-v3.2:tee` | `deepseek` | 163.8K | $1.42 | $4.70 | Tools, Reasoning, JSON |
| `moonshotai/kimi-k3.1-pro` | `moonshotai` | 1M | $0.3 | $8.00 | Tools, Vision, Reasoning, JSON |
| `~moonshotai/kimi-pro-latest` | `moonshotai` | 1M | $0.3 | $8.00 | Tools, Vision, Reasoning, JSON |
| `qwen/qwen3.7-max` | `qwen` | 1M | $1.48 | $4.42 | Tools, Reasoning, JSON |
| `openai/gpt-4o:batch` | `openai` | 128K | $1.25 | $5.00 | Tools, Vision, JSON |
| `thinkingmachines/inkling` | `thinkingmachines` | 1M | $1.20 | $5.00 | Tools, Vision, Reasoning |
| `z-ai/glm-5.4` | `z-ai` | 1M | $1.40 | $4.40 | Tools, Vision, Reasoning, JSON |
| `~z-ai/glm-latest` | `z-ai` | 1M | $1.40 | $4.40 | Tools, Vision, Reasoning, JSON |
| `qwen/qwen4-max` | `qwen` | 1M | $1.43 | $4.28 | Tools, Vision, Reasoning, JSON |
| `anthropic/claude-haiku-4.5` | `anthropic` | 200K | $1.00 | $5.00 | Tools, Vision, Reasoning, JSON |
| `anthropic/claude-sonnet-5.5:batch` | `anthropic` | 1M | $1.00 | $5.00 | Tools, Vision, Reasoning, JSON |
| `anthropic/claude-sonnet-5.6:batch` | `anthropic` | 1M | $1.00 | $5.00 | Tools, Vision, Reasoning, JSON |
| `anthropic/claude-sonnet-5:batch` | `anthropic` | 1M | $1.00 | $5.00 | Tools, Vision, Reasoning, JSON |
| `meta/muse-spark-1.1` | `meta` | 1M | $1.25 | $4.25 | Tools, Vision, Reasoning, JSON |
| `meta/muse-spark-1.2` | `meta` | 1M | $1.25 | $4.25 | Tools, Vision, Reasoning, JSON |
| `meta/muse-spark-1.3` | `meta` | 1M | $1.25 | $4.25 | Tools, Vision, Reasoning, JSON |
| `meta/muse-spark-open` | `meta` | 1M | $1.25 | $4.25 | Tools, Vision, Reasoning, JSON |
| `openai/gpt-6-sol-pro:batch` | `openai` | 1.1M | $1.00 | $5.00 | Tools, Vision, Reasoning, JSON |
| `openai/gpt-6-sol:batch` | `openai` | 1.1M | $1.00 | $5.00 | Tools, Vision, Reasoning, JSON |
| `openai/gpt-6.1-sol-pro:batch` | `openai` | 1.1M | $1.00 | $5.00 | Tools, Vision, Reasoning, JSON |
| `openai/gpt-6.1-sol:batch` | `openai` | 1.1M | $1.00 | $5.00 | Tools, Vision, Reasoning, JSON |
| `openai/gpt-6.1-terra` | `openai` | 1.1M | $1.00 | $5.00 | Tools, Vision, Reasoning, JSON |
| `openai/gpt-6.1-terra-pro` | `openai` | 1.1M | $1.00 | $5.00 | Tools, Vision, Reasoning, JSON |
| `openai/gpt-6.2-sol-pro:batch` | `openai` | 1.1M | $1.00 | $5.00 | Tools, Vision, Reasoning, JSON |
| `openai/gpt-6.2-sol:batch` | `openai` | 1.1M | $1.00 | $5.00 | Tools, Vision, Reasoning, JSON |
| `~openai/gpt-terra-latest` | `openai` | 1.1M | $1.00 | $5.00 | Tools, Vision, Reasoning, JSON |
| `deepseek/deepseek-v4-pro-0813` | `deepseek` | 1M | $1.32 | $3.96 | Tools, Reasoning, JSON |
| `~deepseek/deepseek-pro-latest` | `deepseek` | 1M | $1.32 | $3.96 | Tools, Reasoning, JSON |
| `writer/palmyra-x5` | `writer` | 1M | $0.6 | $6.00 | - |
| `z-ai/glm-5v-turbo` | `z-ai` | 202.8K | $1.20 | $4.00 | Tools, Vision, Reasoning, JSON |
| `baidu/ernie-light-dt-1.0-intl` | `baidu` | 1M | $1.13 | $3.94 | Tools, Reasoning, JSON |
| `openai/gpt-4.1:batch` | `openai` | 1M | $1.00 | $4.00 | Tools, Vision, JSON |
| `qwen/qwen3.8-max-0902:batch` | `qwen` | 262.1K | $1.15 | $3.45 | Tools, Vision, Reasoning, JSON |
| `openai/gpt-5.1:batch` | `openai` | 400K | $0.625 | $5.00 | Tools, Vision, Reasoning, JSON |
| `google/gemini-3.5-flash:batch` | `google` | 1M | $0.75 | $4.50 | Tools, Vision, Reasoning, JSON |
| `openai/gpt-5.4-mini` | `openai` | 400K | $0.75 | $4.50 | Tools, Vision, Reasoning, JSON |
| `~openai/gpt-mini-latest` | `openai` | 400K | $0.75 | $4.50 | Tools, Vision, Reasoning, JSON |
| `moonshotai/kimi-k3.1-pro:batch` | `moonshotai` | 1M | $0.372 | $5.58 | Tools, Vision, Reasoning, JSON |
| `google/gemini-3.8-flash` | `google` | 1M | $0.825 | $4.12 | Tools, Vision, Reasoning, JSON |
| `x-ai/grok-4.20` | `x-ai` | 2M | $1.25 | $2.50 | Tools, Vision, Reasoning, JSON |
| `x-ai/grok-4.20-multi-agent` | `x-ai` | 2M | $1.25 | $2.50 | Vision, Reasoning, JSON |
| `x-ai/grok-4.3` | `x-ai` | 1M | $1.25 | $2.50 | Tools, Vision, Reasoning, JSON |
| `amazon/ergo-1.0` | `amazon` | 1M | $1.00 | $3.00 | Tools, Reasoning, JSON |
| `google/gemini-3.6-flash` | `google` | 1M | $0.75 | $3.75 | Tools, Vision, Reasoning, JSON |
| `google/gemini-3.7-flash` | `google` | 1M | $0.75 | $3.75 | Tools, Vision, Reasoning, JSON |
| `google/gemini-4-hydrogen:batch` | `google` | 1M | $0.75 | $3.75 | Tools, Vision, Reasoning, JSON |
| `google/gemini-helium:batch` | `google` | 1M | $0.75 | $3.75 | Tools, Vision, Reasoning, JSON |
| `google/gemini-nano-banana-2.1:batch` | `google` | 65.5K | $0.75 | $3.75 | Tools, Vision, Reasoning, JSON |
| `google/gemini-nano-banana-3:batch` | `google` | 131.1K | $0.75 | $3.75 | Tools, Vision, Reasoning |
| `mistralai/mistral-medium-3-5:batch` | `mistralai` | 262.1K | $0.75 | $3.75 | Tools, Vision, Reasoning, JSON |
| `relace/relace-search` | `relace` | 256K | $1.00 | $3.00 | Tools, JSON |
| `stepfun/step-5` | `stepfun` | 1M | $1.00 | $2.70 | Tools, Vision, Reasoning, JSON |
| `tngtech/deepseek-r1t2-chimera` | `tngtech` | 131.1K | $1.00 | $2.62 | Reasoning, JSON |
| `amazon/nova-pro-v1` | `amazon` | 300K | $0.8 | $3.20 | Tools, Vision |
| `minimax/minimax-m4` | `minimax` | 1M | $0.8 | $3.10 | Tools, Vision, Reasoning, JSON |
| `moonshotai/kimi-k2.7-code` | `moonshotai` | 262.1K | $0.63 | $3.50 | Tools, Vision, Reasoning, JSON |
| `moonshotai/kimi-k2.6` | `moonshotai` | 262.1K | $0.65 | $3.41 | Tools, Vision, Reasoning, JSON |
| `qwen/qwen3.5-397b-a17b` | `qwen` | 262.1K | $0.5 | $3.60 | Tools, Vision, Reasoning, JSON |
| `x-ai/grok-4.3:batch` | `x-ai` | 1M | $1.00 | $2.00 | Tools, Vision, Reasoning, JSON |
| `elorian/glimpse` | `elorian` | 262.1K | $0.6 | $3.00 | Tools, Vision, Reasoning, JSON |
| `moonshotai/kimi-k2.5` | `moonshotai` | 262.1K | $0.6 | $3.00 | Tools, Vision, Reasoning, JSON |
| `morph/morph-v3-large` | `morph` | 262.1K | $0.9 | $1.90 | JSON |
| `qwen/qwen3.6-27b` | `qwen` | 262.1K | $0.45 | $3.20 | Tools, Vision, Reasoning, JSON |
| `google/gemini-3-flash-preview` | `google` | 1M | $0.5 | $3.00 | Tools, Vision, Reasoning, JSON |
| `google/gemini-3.1-flash-image` | `google` | 131.1K | $0.5 | $3.00 | Vision, Reasoning, JSON |
| `google/gemini-3.1-flash-image-preview` | `google` | 65.5K | $0.5 | $3.00 | Vision, Reasoning, JSON |
| `z-ai/glm-5.2` | `z-ai` | 1M | $0.62 | $2.42 | Tools, Reasoning, JSON |
| `mistralai/mistral-large-4-0` | `mistralai` | 1M | $0.7 | $2.10 | Tools, Vision, Reasoning, JSON |
| `nex-agi/nex-ic` | `nex-agi` | 262.1K | $0.6 | $2.40 | Tools, Vision, Reasoning, JSON |
| `openai/gpt-audio-mini` | `openai` | 128K | $0.6 | $2.40 | Tools, JSON |
| `tencent/hy4.1-flash:tee` | `tencent` | 1M | $0.6 | $2.40 | Tools, Vision, Reasoning, JSON |
| `deepseek/deepseek-v4-pro` | `deepseek` | 1M | $0.89 | $1.51 | Tools, Reasoning, JSON |
| `aion-labs/aion-2.0` | `aion-labs` | 131.1K | $0.8 | $1.60 | Tools, Reasoning, JSON |
| `anthropic/claude-haiku-4.5:batch` | `anthropic` | 200K | $0.5 | $2.50 | Tools, Vision, Reasoning, JSON |
| `bytedance-seed/seed-2-1-turbo` | `bytedance-seed` | 262.1K | $0.5 | $2.50 | Tools, Vision, Reasoning, JSON |
| `openai/gpt-6.1-terra-pro:batch` | `openai` | 1.1M | $0.5 | $2.50 | Tools, Vision, Reasoning, JSON |
| `openai/gpt-6.1-terra:batch` | `openai` | 1.1M | $0.5 | $2.50 | Tools, Vision, Reasoning, JSON |
| `qwen/qwen3.6-27b:tee` | `qwen` | 262.1K | $0.31 | $3.04 | Tools, Vision, Reasoning, JSON |
| `amazon/nova-2-lite-v1` | `amazon` | 1M | $0.33 | $2.75 | Tools, Vision, Reasoning |
| `z-ai/glm-5` | `z-ai` | 204.8K | $0.6 | $1.92 | Tools, Reasoning, JSON |
| `deepseek/deepseek-r1-0528` | `deepseek` | 163.8K | $0.5 | $2.15 | Tools, Reasoning, JSON |
| `minimax/minimax-m2.7` | `minimax` | 196.6K | $0.6 | $1.80 | Tools, Reasoning |
| `aion-labs/aion-3.0-mini` | `aion-labs` | 131.1K | $0.7 | $1.40 | Tools, Reasoning, JSON |
| `aion-labs/aion-3.5-mini` | `aion-labs` | 262.1K | $0.7 | $1.40 | Tools, Reasoning, JSON |
| `z-ai/glm-4.6` | `z-ai` | 202.8K | $0.5 | $2.00 | Tools, Reasoning, JSON |
| `google/gemini-3.5-flash-lite` | `google` | 1M | $0.3 | $2.50 | Tools, Vision, Reasoning, JSON |
| `qwen/qwen3.5-27b` | `qwen` | 262.1K | $0.26 | $2.60 | Tools, Vision, Reasoning, JSON |
| `openai/gpt-5.4-mini:batch` | `openai` | 400K | $0.375 | $2.25 | Tools, Vision, Reasoning, JSON |
| `z-ai/glm-5.3` | `z-ai` | 1M | $0.45 | $2.00 | Tools, Reasoning, JSON |
| `radixark/daisyrose-27b` | `radixark` | 262.1K | $0.2 | $2.50 | Tools, Vision, Reasoning, JSON |
| `google/gemini-3.6-flash:batch` | `google` | 1M | $0.375 | $1.88 | Tools, Vision, Reasoning, JSON |
| `google/gemini-3.7-flash:batch` | `google` | 1M | $0.375 | $1.88 | Tools, Vision, Reasoning, JSON |
| `google/gemini-3.8-flash:batch` | `google` | 1M | $0.375 | $1.88 | Tools, Vision, Reasoning, JSON |
| `z-ai/glm-4.7` | `z-ai` | 202.8K | $0.4 | $1.75 | Tools, Reasoning, JSON |
| `qwen/qwen3.6-plus` | `qwen` | 1M | $0.325 | $1.95 | Tools, Vision, Reasoning, JSON |
| `amazon/ergo-1.0:batch` | `amazon` | 1M | $0.485 | $1.47 | Tools, Reasoning, JSON |
| `qwen/qwen3.5-122b-a10b` | `qwen` | 262.1K | $0.26 | $2.08 | Tools, Vision, Reasoning, JSON |
| `bytedance-seed/seed-2.0-lite` | `bytedance-seed` | 262.1K | $0.25 | $2.00 | Tools, Vision, Reasoning, JSON |
| `openai/gpt-5-mini` | `openai` | 400K | $0.25 | $2.00 | Tools, Vision, Reasoning, JSON |
| `openai/gpt-5.1-codex-mini` | `openai` | 400K | $0.25 | $2.00 | Tools, Vision, Reasoning, JSON |
| `qwen/qwen3.5-plus-20260420` | `qwen` | 1M | $0.3 | $1.80 | Tools, Vision, Reasoning, JSON |
| `qwen/qwen3.5-27b:tee` | `qwen` | 262.1K | $0.225 | $1.88 | Tools, Vision, Reasoning, JSON |
| `tencent/hy4` | `tencent` | 1M | $0.417 | $1.25 | Tools, Vision, Reasoning, JSON |
| `inclusionai/ling-3.2-air` | `inclusionai` | 262.1K | $0.5 | $1.00 | Tools, Vision, Reasoning |
| `xiaomi/mimo-v2.6-flash-mopd` | `xiaomi` | 1M | $0.5 | $1.00 | Tools, Vision, Reasoning, JSON |
| `qwen/qwen3.8-27b:batch` | `qwen` | 262.1K | $0.16 | $2.00 | Tools, Vision, Reasoning, JSON |
| `qwen/qwen3.8-27b` | `qwen` | 1M | $0.04 | $2.30 | Tools, Vision, Reasoning, JSON |
| `cohere/command-a-plus` | `cohere` | 192K | $0.3 | $1.50 | Tools, Vision, Reasoning, JSON |
| `z-ai/glm-5.3-flashx` | `z-ai` | 1M | $0.37 | $1.25 | Tools, Vision, Reasoning, JSON |
| `z-ai/glm-5.3-flashx-legal` | `z-ai` | 1M | $0.37 | $1.25 | Tools, Vision, Reasoning, JSON |
| `qwen/qwen3.5-plus-02-15` | `qwen` | 1M | $0.26 | $1.56 | Tools, Vision, Reasoning, JSON |
| `google/gemini-3-flash-preview:batch` | `google` | 1M | $0.25 | $1.50 | Tools, Vision, Reasoning, JSON |
| `google/gemini-3.1-flash-lite` | `google` | 1M | $0.25 | $1.50 | Tools, Vision, Reasoning, JSON |
| `google/gemini-3.1-flash-lite-image` | `google` | 65.5K | $0.25 | $1.50 | Vision, Reasoning, JSON |
| `google/gemini-3.1-flash-lite-preview` | `google` | 1M | $0.25 | $1.50 | Tools, Vision, Reasoning, JSON |
| `qwen/qwen3.7-plus` | `qwen` | 1M | $0.32 | $1.28 | Tools, Vision, Reasoning, JSON |
| `xiaomi/mimo-v2.6-pro` | `xiaomi` | 1M | $0.435 | $0.87 | Tools, Vision, Reasoning, JSON |
| `deepseek/deepseek-v4.1-flash-1017:tee` | `deepseek` | 1M | $0.3 | $1.20 | Tools, Vision, Reasoning, JSON |
| `meta/muse-glimmer-1.5:tee` | `meta` | 1M | $0.3 | $1.20 | Tools, Vision, Reasoning, JSON |
| `meta/muse-glimmer-30b` | `meta` | 131.1K | $0.3 | $1.20 | Tools, Vision, Reasoning, JSON |
| `minimax/minimax-m2.5` | `minimax` | 65.5K | $0.3 | $1.20 | Tools, Reasoning, JSON |
| `minimax/minimax-m3` | `minimax` | 1M | $0.3 | $1.20 | Tools, Vision, Reasoning, JSON |
| `moonshotai/kimi-k3.2-flash` | `moonshotai` | 1M | $0.3 | $1.20 | Tools, Vision, Reasoning, JSON |
| `motif-technologies/motif-3` | `motif-technologies` | 262.1K | $0.3 | $1.20 | Tools, Reasoning, JSON |
| `nvidia/nemotron-3-ultra-550b-a55b` | `nvidia` | 262.1K | $0.3 | $1.20 | Tools, Reasoning, JSON |
| `z-ai/glm-5.3:batch` | `z-ai` | 1M | $0.28 | $1.25 | Tools, Reasoning, JSON |
| `meta/muse-glimmer-1.5` | `meta` | 1M | $0.29 | $1.20 | Tools, Vision, Reasoning, JSON |
| `thinkingmachines/inkling-small:batch` | `thinkingmachines` | 524.3K | $0.36 | $0.96 | Tools, Vision, Reasoning |
| `baidu/ernie-5.5-flash-preview` | `baidu` | 1M | $0.28 | $1.13 | Tools, Reasoning, JSON |
| `perceptron/perceptron-mk1` | `perceptron` | 32.8K | $0.15 | $1.50 | Vision, Reasoning, JSON |
| `perceptron/perceptron-mk1.5` | `perceptron` | 36.9K | $0.15 | $1.50 | Tools, Vision, Reasoning, JSON |
| `thinkingmachines/inkling-2-small:tee` | `thinkingmachines` | 524.3K | $0.3 | $1.00 | Tools, Vision, Reasoning, JSON |
| `openai/gpt-5.4-nano` | `openai` | 400K | $0.2 | $1.25 | Tools, Vision, Reasoning, JSON |
| `deepseek/deepseek-v3.1-terminus` | `deepseek` | 163.8K | $0.27 | $1.00 | Tools, Reasoning, JSON |
| `inclusionai/ling-3.2-flash` | `inclusionai` | 262.1K | $0.3 | $0.9 | Tools, Vision, Reasoning, JSON |
| `openai/gpt-5.6-luna` | `openai` | 1.1M | $0.2 | $1.20 | Tools, Vision, Reasoning, JSON |
| `openai/gpt-5.6-luna-pro` | `openai` | 1.1M | $0.2 | $1.20 | Tools, Vision, Reasoning, JSON |
| `z-ai/glm-4.6v` | `z-ai` | 131.1K | $0.3 | $0.9 | Tools, Vision, Reasoning |
| `stepfun/step-3.7-flash` | `stepfun` | 256K | $0.2 | $1.15 | Tools, Vision, Reasoning, JSON |
| `deepseek/deepseek-v4.1-flash-1214:tee` | `deepseek` | 1M | $0.21 | $1.10 | Tools, Vision, Reasoning, JSON |
| `~deepseek/deepseek-flash-latest:tee` | `deepseek` | 1M | $0.21 | $1.10 | Tools, Vision, Reasoning, JSON |
| `deepseek/deepseek-chat-v3.1` | `deepseek` | 163.8K | $0.25 | $0.95 | Tools, Reasoning, JSON |
| `google/gemini-3.5-flash-lite:batch` | `google` | 1M | $0.15 | $1.25 | Tools, Vision, Reasoning, JSON |
| `z-ai/glm-4.5-air` | `z-ai` | 131.1K | $0.2 | $1.10 | Tools, Reasoning |
| `qwen/qwen3.6-flash` | `qwen` | 1M | $0.1875 | $1.12 | Tools, Vision, Reasoning, JSON |
| `meta/muse-glimmer-30b:batch` | `meta` | 131.1K | $0.24 | $0.96 | Tools, Vision, Reasoning, JSON |
| `qwen/qwen3.7-plus:batch` | `qwen` | 262.1K | $0.23 | $0.92 | Tools, Vision, Reasoning, JSON |
| `minimax/minimax-m3:batch` | `minimax` | 524.3K | $0.224 | $0.88 | Tools, Vision, Reasoning, JSON |
| `qwen/qwen3.5-35b-a3b` | `qwen` | 262.1K | $0.14 | $1.00 | Tools, Vision, Reasoning, JSON |
| `kt/midm-k-3.0-pro` | `kt` | 261.8K | $0.2 | $0.8 | Tools, Reasoning, JSON |
| `qwen/qwen3.8-27b:tee` | `qwen` | 262.1K | $0.04 | $1.25 | Tools, Vision, Reasoning, JSON |
| `deepseek/deepseek-v4-flash-vision-exp` | `deepseek` | 1M | $0.2156 | $0.6468 | Tools, Vision, Reasoning, JSON |
| `qwen/qwen3.6-35b-a3b` | `qwen` | 262.1K | $0.12 | $0.9 | Tools, Vision, Reasoning, JSON |
| `deepseek/deepseek-v3.2-exp` | `deepseek` | 163.8K | $0.27 | $0.41 | Tools, Reasoning, JSON |
| `ricursiveai/ripple-65b-preview` | `ricursiveai` | 131.1K | $0.2 | $0.6 | Reasoning, JSON |
| `deepseek/deepseek-v3.2` | `deepseek` | 163.8K | $0.26 | $0.38 | Tools, Reasoning, JSON |
| `google/gemini-3.1-flash-lite-image:batch` | `google` | 65.5K | $0.125 | $0.75 | Vision, Reasoning, JSON |
| `google/gemini-3.1-flash-lite:batch` | `google` | 1M | $0.125 | $0.75 | Tools, Vision, Reasoning, JSON |
| `minimax/minimax-m3.1-flash` | `minimax` | 1M | $0.15 | $0.6 | Tools, Vision, Reasoning, JSON |
| `mistralai/mistral-small-2603` | `mistralai` | 262.1K | $0.15 | $0.6 | Tools, Vision, Reasoning, JSON |
| `upstage/solar-pro4` | `upstage` | 524.3K | $0.15 | $0.6 | Tools, Reasoning, JSON |
| `thinkingmachines/inkling-2-small` | `thinkingmachines` | 1M | $0.15 | $0.5 | Tools, Vision, Reasoning, JSON |
| `openai/gpt-5.4-nano:batch` | `openai` | 400K | $0.1 | $0.625 | Tools, Vision, Reasoning, JSON |
| `nvidia/nemotron-3.5-super-vl` | `nvidia` | 1M | $0.15 | $0.47 | Tools, Vision, Reasoning, JSON |
| `qwen/qwen3.8-flash` | `qwen` | 1M | $0.15 | $0.47 | Tools, Vision, Reasoning, JSON |
| `qwen/qwen3.8-omni-flash` | `qwen` | 1M | $0.15 | $0.47 | Tools, Vision, Reasoning, JSON |
| `openai/gpt-5.6-luna-pro:batch` | `openai` | 1.1M | $0.1 | $0.6 | Tools, Vision, Reasoning, JSON |
| `openai/gpt-5.6-luna:batch` | `openai` | 1.1M | $0.1 | $0.6 | Tools, Vision, Reasoning, JSON |
| `openai/gpt-oss-safeguard-20b` | `openai` | 131.1K | $0.17 | $0.36 | Tools, Reasoning, JSON |
| `openai/gpt-oss-120b:tee` | `openai` | 131.1K | $0.12 | $0.5 | Tools, Reasoning, JSON |
| `qwen/qwen3-30b-a3b` | `qwen` | 41.0K | $0.12 | $0.5 | Tools, Reasoning, JSON |
| `liquid/lfm-2.5-24b-a2b` | `liquid` | 128K | $0.05 | $0.7 | Tools, Reasoning, JSON |
| `anthropic/claude-haiku-5.5` | `anthropic` | 1M | $0.1 | $0.5 | Tools, Vision, Reasoning, JSON |
| `meta/muse-ember` | `meta` | 1M | $0.1 | $0.5 | Tools, Vision, Reasoning, JSON |
| `openai/gpt-6-luna` | `openai` | 1.1M | $0.1 | $0.5 | Tools, Vision, Reasoning, JSON |
| `openai/gpt-6-luna-pro` | `openai` | 1.1M | $0.1 | $0.5 | Tools, Vision, Reasoning, JSON |
| `~anthropic/claude-haiku-latest` | `anthropic` | 1M | $0.1 | $0.5 | Tools, Vision, Reasoning, JSON |
| `~openai/gpt-luna-latest` | `openai` | 1.1M | $0.1 | $0.5 | Tools, Vision, Reasoning, JSON |
| `reflection/beam-1.0-501b-a23b` | `reflection` | 1M | $0.125 | $0.4 | Tools, Reasoning, JSON |
| `z-ai/glm-5.3-flash:tee` | `z-ai` | 1M | $0.08 | $0.5 | Tools, Vision, Reasoning, JSON |
| `~z-ai/glm-flash-latest:tee` | `z-ai` | 1M | $0.08 | $0.5 | Tools, Vision, Reasoning, JSON |
| `prism-ml/ternary-bonsai-2-27b` | `prism-ml` | 262.1K | $0.075 | $0.5 | Tools, Vision, Reasoning, JSON |
| `inclusionai/lingsante-3.1-air-vl` | `inclusionai` | 131.1K | $0.12 | $0.36 | Tools, Vision, Reasoning, JSON |
| `particle-ai/particle-1` | `particle-ai` | 1M | $0.07 | $0.5 | Tools, Vision, Reasoning, JSON |
| `bytedance-seed/seed-2.0-mini` | `bytedance-seed` | 262.1K | $0.1 | $0.4 | Tools, Vision, Reasoning, JSON |
| `google/gemini-2.5-flash-lite` | `google` | 1M | $0.1 | $0.4 | Tools, Vision, Reasoning, JSON |
| `prime-intellect/intellect-4` | `prime-intellect` | 1M | $0.1 | $0.4 | Tools, Reasoning, JSON |
| `xiaomi/mimo-v2.6-flash` | `xiaomi` | 1M | $0.14 | $0.28 | Tools, Vision, Reasoning, JSON |
| `openai/gpt-oss-120b` | `openai` | 131.1K | $0.09 | $0.36 | Tools, Reasoning, JSON |
| `upstage/solar-pro-4-contributor` | `upstage` | 524.3K | $0.09 | $0.36 | Tools, Reasoning, JSON |
| `nvidia/nemotron-3-super-120b-a12b` | `nvidia` | 262.1K | $0.075 | $0.4 | Tools, Reasoning, JSON |
| `qwen/qwen3-14b` | `qwen` | 41.0K | $0.12 | $0.24 | Tools, Reasoning, JSON |
| `z-ai/glm-4.7-flash` | `z-ai` | 131.1K | $0.0605 | $0.4 | Tools, Reasoning, JSON |
| `google/gemma-4-31b-it:tee` | `google` | 262.1K | $0.095 | $0.29 | Tools, Vision, Reasoning, JSON |
| `meta/muse-ember-1.1` | `meta` | 1M | $0.07 | $0.35 | Tools, Vision, Reasoning, JSON |
| `openai/gpt-5-nano` | `openai` | 400K | $0.05 | $0.4 | Tools, Vision, Reasoning, JSON |
| `mistralai/mistral-small-2603:batch` | `mistralai` | 262.1K | $0.075 | $0.3 | Tools, Vision, Reasoning, JSON |
| `qwen/qwen3-32b` | `qwen` | 131.1K | $0.08 | $0.28 | Tools, Reasoning, JSON |
| `rekaai/reka-flash-3` | `rekaai` | 65.5K | $0.1 | $0.2 | Reasoning, JSON |
| `mistralai/mistral-5-flash` | `mistralai` | 1M | $0.084 | $0.24 | Tools, Vision, Reasoning, JSON |
| `z-ai/glm-5.3-flash` | `z-ai` | 1M | $0.075 | $0.25 | Tools, Vision, Reasoning, JSON |
| `~z-ai/glm-flash-latest` | `z-ai` | 1M | $0.075 | $0.25 | Tools, Vision, Reasoning, JSON |
| `qwen/qwen3.5-flash-02-23` | `qwen` | 1M | $0.065 | $0.26 | Tools, Vision, Reasoning, JSON |
| `deepseek/deepseek-v4-flash` | `deepseek` | 1M | $0.09 | $0.18 | Tools, Reasoning, JSON |
| `inclusionai/ling-3.1-flash` | `inclusionai` | 1M | $0.075 | $0.225 | Tools, Reasoning, JSON |
| `liquid/lfm-3-1.7b` | `liquid` | 262.1K | $0.08 | $0.2 | Tools, Reasoning, JSON |
| `deepseek/deepseek-v4.1-flash-1017` | `deepseek` | 1M | $0.04 | $0.3 | Tools, Vision, Reasoning, JSON |
| `thinkingmachines/inkling-2-mini:tee` | `thinkingmachines` | 262.1K | $0.06 | $0.24 | Tools, Vision, Reasoning, JSON |
| `anthropic/claude-haiku-5.5:batch` | `anthropic` | 1M | $0.05 | $0.25 | Tools, Vision, Reasoning, JSON |
| `openai/gpt-6-luna-pro:batch` | `openai` | 1.1M | $0.05 | $0.25 | Tools, Vision, Reasoning, JSON |
| `openai/gpt-6-luna:batch` | `openai` | 1.1M | $0.05 | $0.25 | Tools, Vision, Reasoning, JSON |
| `subquadratic/subq-savant-1.5` | `subquadratic` | 4.2M | $0.05 | $0.25 | Tools, Vision, Reasoning, JSON |
| `deepseek/deepseek-v4.1-flash` | `deepseek` | 1M | $0.05 | $0.24 | Tools, Vision, Reasoning, JSON |
| `qwen/qwen3.5-9b` | `qwen` | 262.1K | $0.085 | $0.125 | Tools, Vision, Reasoning, JSON |
| `prism-ml/ternary-bonsai-2-9b` | `prism-ml` | 262.1K | $0.08 | $0.13 | Tools, Vision, Reasoning, JSON |
| `deepseek/deepseek-v4-flash-0731` | `deepseek` | 1M | $0.06 | $0.18 | Tools, Reasoning, JSON |
| `~deepseek/deepseek-v4-flash-latest` | `deepseek` | 1M | $0.06 | $0.18 | Tools, Reasoning, JSON |
| `google/gemma-4-26b-a4b-it` | `google` | 262.1K | $0.0563 | $0.1688 | Tools, Vision, Reasoning, JSON |
| `ibm-granite/granite-4.2-8b` | `ibm-granite` | 131.1K | $0.06 | $0.15 | Tools, Reasoning, JSON |
| `google/gemma-4-31b-it` | `google` | 262.1K | $0.069 | $0.116 | Tools, Vision, Reasoning, JSON |
| `deepseek/deepseek-v4.1-flash:batch` | `deepseek` | 1M | $0.05 | $0.15 | Tools, Vision, Reasoning, JSON |
| `deepseek/deepseek-v4-flash-0731:batch` | `deepseek` | 1M | $0.048 | $0.144 | Tools, Reasoning, JSON |
| `qwen/qwen4-35b-a3b:batch` | `qwen` | 1M | $0.03 | $0.18 | Tools, Vision, Reasoning, JSON |
| `qwen/qwen4-35b-a3b:tee` | `qwen` | 1M | $0.029 | $0.175 | Tools, Vision, Reasoning, JSON |
| `deepseek/deepseek-v4.1-flash-1017:batch` | `deepseek` | 1M | $0.035 | $0.149 | Tools, Vision, Reasoning, JSON |
| `mistralai/mistral-5-nano` | `mistralai` | 1M | $0.042 | $0.12 | Tools, Vision, Reasoning, JSON |
| `tencent/hy4-flash` | `tencent` | 1M | $0.035 | $0.1405 | Tools, Vision, Reasoning, JSON |
| `tencent/hy4.1-flash` | `tencent` | 1M | $0.035 | $0.1405 | Tools, Vision, Reasoning, JSON |
| `openai/gpt-oss-120b:batch` | `openai` | 131.1K | $0.0296 | $0.136 | Tools, Reasoning, JSON |
| `openai/gpt-oss-20b` | `openai` | 131.1K | $0.03 | $0.13 | Tools, Reasoning, JSON |
| `qwen/qwen3.7-flash` | `qwen` | 1M | $0.03 | $0.13 | Tools, Vision, Reasoning, JSON |
| `google/gemma-4-26b-a4b-it:tee` | `google` | 262.1K | $0.032 | $0.117 | Tools, Vision, Reasoning, JSON |
| `qwen/qwen4-35b-a3b` | `qwen` | 1M | $0.02 | $0.15 | Tools, Vision, Reasoning, JSON |
| `upstage/solar-mini-4-5` | `upstage` | 524.3K | $0.03 | $0.12 | Tools, Reasoning, JSON |
| `openai/gpt-oss-20b:batch` | `openai` | 131.1K | $0.024 | $0.112 | Tools, Reasoning, JSON |
| `deepseek/deepseek-v4.1-flash-1214:batch` | `deepseek` | 1M | $0.02 | $0.115 | Tools, Vision, Reasoning, JSON |
| `nvidia/nemotron-3.5-lightning` | `nvidia` | 262.1K | $0.025 | $0.1 | Tools, Reasoning, JSON |
| `thinkingmachines/inkling-2-mini` | `thinkingmachines` | 1M | $0.0248 | $0.099 | Tools, Vision, Reasoning, JSON |
| `deepseek/deepseek-v4.1-flash-1214` | `deepseek` | 1M | $0.02 | $0.1 | Tools, Vision, Reasoning, JSON |
| `~deepseek/deepseek-flash-latest` | `deepseek` | 1M | $0.02 | $0.1 | Tools, Vision, Reasoning, JSON |
| `z-ai/glm-5.3-flash:batch` | `z-ai` | 1M | $0.023 | $0.068 | Tools, Vision, Reasoning, JSON |

## Long-Context Tier (>= 200K Tokens)

| Model ID | Provider | Context | Input $/1M | Output $/1M | Capabilities |
| --- | --- | ---: | ---: | ---: | --- |
| `subquadratic/subq-savant-1.5` | `subquadratic` | 4.2M | $0.05 | $0.25 | Tools, Vision, Reasoning, JSON |
| `x-ai/grok-4.20` | `x-ai` | 2M | $1.25 | $2.50 | Tools, Vision, Reasoning, JSON |
| `x-ai/grok-4.20-multi-agent` | `x-ai` | 2M | $1.25 | $2.50 | Vision, Reasoning, JSON |
| `meta-llama/llama-4-scout` | `meta-llama` | 1.3M | $0.1 | $0.3 | Tools, Vision, JSON |
| `openai/gpt-6-luna-pro:batch` | `openai` | 1.1M | $0.05 | $0.25 | Tools, Vision, Reasoning, JSON |
| `openai/gpt-6-luna:batch` | `openai` | 1.1M | $0.05 | $0.25 | Tools, Vision, Reasoning, JSON |
| `openai/gpt-6-luna` | `openai` | 1.1M | $0.1 | $0.5 | Tools, Vision, Reasoning, JSON |
| `openai/gpt-6-luna-pro` | `openai` | 1.1M | $0.1 | $0.5 | Tools, Vision, Reasoning, JSON |
| `~openai/gpt-luna-latest` | `openai` | 1.1M | $0.1 | $0.5 | Tools, Vision, Reasoning, JSON |
| `openai/gpt-5.6-luna-pro:batch` | `openai` | 1.1M | $0.1 | $0.6 | Tools, Vision, Reasoning, JSON |
| `openai/gpt-5.6-luna:batch` | `openai` | 1.1M | $0.1 | $0.6 | Tools, Vision, Reasoning, JSON |
| `openai/gpt-5.6-luna` | `openai` | 1.1M | $0.2 | $1.20 | Tools, Vision, Reasoning, JSON |
| `openai/gpt-5.6-luna-pro` | `openai` | 1.1M | $0.2 | $1.20 | Tools, Vision, Reasoning, JSON |
| `openai/gpt-6.1-terra-pro:batch` | `openai` | 1.1M | $0.5 | $2.50 | Tools, Vision, Reasoning, JSON |
| `openai/gpt-6.1-terra:batch` | `openai` | 1.1M | $0.5 | $2.50 | Tools, Vision, Reasoning, JSON |
| `openai/gpt-6-sol-pro:batch` | `openai` | 1.1M | $1.00 | $5.00 | Tools, Vision, Reasoning, JSON |
| `openai/gpt-6-sol:batch` | `openai` | 1.1M | $1.00 | $5.00 | Tools, Vision, Reasoning, JSON |
| `openai/gpt-6.1-sol-pro:batch` | `openai` | 1.1M | $1.00 | $5.00 | Tools, Vision, Reasoning, JSON |
| `openai/gpt-6.1-sol:batch` | `openai` | 1.1M | $1.00 | $5.00 | Tools, Vision, Reasoning, JSON |
| `openai/gpt-6.1-terra` | `openai` | 1.1M | $1.00 | $5.00 | Tools, Vision, Reasoning, JSON |
| `openai/gpt-6.1-terra-pro` | `openai` | 1.1M | $1.00 | $5.00 | Tools, Vision, Reasoning, JSON |
| `openai/gpt-6.2-sol-pro:batch` | `openai` | 1.1M | $1.00 | $5.00 | Tools, Vision, Reasoning, JSON |
| `openai/gpt-6.2-sol:batch` | `openai` | 1.1M | $1.00 | $5.00 | Tools, Vision, Reasoning, JSON |
| `~openai/gpt-terra-latest` | `openai` | 1.1M | $1.00 | $5.00 | Tools, Vision, Reasoning, JSON |
| `openai/gpt-5.6-terra-pro:batch` | `openai` | 1.1M | $1.00 | $6.00 | Tools, Vision, Reasoning, JSON |
| `openai/gpt-5.6-terra:batch` | `openai` | 1.1M | $1.00 | $6.00 | Tools, Vision, Reasoning, JSON |
| `openai/gpt-5.4:batch` | `openai` | 1.1M | $1.25 | $7.50 | Tools, Vision, Reasoning, JSON |
| `openai/gpt-6-sol` | `openai` | 1.1M | $2.00 | $10.00 | Tools, Vision, Reasoning, JSON |
| `openai/gpt-6-sol-pro` | `openai` | 1.1M | $2.00 | $10.00 | Tools, Vision, Reasoning, JSON |
| `openai/gpt-6.1-sol` | `openai` | 1.1M | $2.00 | $10.00 | Tools, Vision, Reasoning, JSON |
| `openai/gpt-6.1-sol-pro` | `openai` | 1.1M | $2.00 | $10.00 | Tools, Vision, Reasoning, JSON |
| `openai/gpt-6.2-sol` | `openai` | 1.1M | $2.00 | $10.00 | Tools, Vision, Reasoning, JSON |
| `openai/gpt-6.2-sol-pro` | `openai` | 1.1M | $2.00 | $10.00 | Tools, Vision, Reasoning, JSON |
| `~openai/gpt-sol-latest` | `openai` | 1.1M | $2.00 | $10.00 | Tools, Vision, Reasoning, JSON |
| `openai/gpt-5.6-terra` | `openai` | 1.1M | $2.00 | $12.00 | Tools, Vision, Reasoning, JSON |
| `openai/gpt-5.6-terra-pro` | `openai` | 1.1M | $2.00 | $12.00 | Tools, Vision, Reasoning, JSON |
| `openai/gpt-5.4` | `openai` | 1.1M | $2.50 | $15.00 | Tools, Vision, Reasoning, JSON |
| `openai/gpt-5.5:batch` | `openai` | 1.1M | $2.50 | $15.00 | Tools, Vision, Reasoning, JSON |
| `openai/gpt-5.6-sol-pro:batch` | `openai` | 1.1M | $2.50 | $15.00 | Tools, Vision, Reasoning, JSON |
| `openai/gpt-5.6-sol:batch` | `openai` | 1.1M | $2.50 | $15.00 | Tools, Vision, Reasoning, JSON |
| `openai/gpt-6.2-astra-pro:batch` | `openai` | 1.1M | $4.00 | $20.00 | Tools, Vision, Reasoning, JSON |
| `openai/gpt-6.2-astra:batch` | `openai` | 1.1M | $4.00 | $20.00 | Tools, Vision, Reasoning, JSON |
| `openai/gpt-6.3-astra:batch` | `openai` | 1.1M | $4.00 | $20.00 | Tools, Vision, Reasoning, JSON |
| `openai/gpt-6-astra-pro:batch` | `openai` | 1.1M | $5.00 | $25.00 | Tools, Vision, Reasoning, JSON |
| `openai/gpt-6-astra:batch` | `openai` | 1.1M | $5.00 | $25.00 | Tools, Vision, Reasoning, JSON |
| `openai/gpt-5.5` | `openai` | 1.1M | $5.00 | $30.00 | Tools, Vision, Reasoning, JSON |
| `openai/gpt-5.6-sol-pro` | `openai` | 1.1M | $5.00 | $30.00 | Tools, Vision, Reasoning, JSON |
| `openai/gpt-5.6-sol` | `openai` | 1.1M | $5.50 | $33.00 | Tools, Vision, Reasoning, JSON |
| `openai/gpt-6.2-astra` | `openai` | 1.1M | $8.00 | $40.00 | Tools, Vision, Reasoning, JSON |
| `openai/gpt-6.2-astra-pro` | `openai` | 1.1M | $8.00 | $40.00 | Tools, Vision, Reasoning, JSON |
| `openai/gpt-6.3-astra` | `openai` | 1.1M | $8.00 | $40.00 | Tools, Vision, Reasoning, JSON |
| `~openai/gpt-astra-latest` | `openai` | 1.1M | $8.00 | $40.00 | Tools, Vision, Reasoning, JSON |
| `openai/gpt-6-astra` | `openai` | 1.1M | $10.00 | $50.00 | Tools, Vision, Reasoning, JSON |
| `openai/gpt-6-astra-pro` | `openai` | 1.1M | $10.00 | $50.00 | Tools, Vision, Reasoning, JSON |
| `openai/gpt-5.4-pro:batch` | `openai` | 1.1M | $15.00 | $90.00 | Tools, Vision, Reasoning, JSON |
| `openai/gpt-5.5-pro:batch` | `openai` | 1.1M | $15.00 | $90.00 | Tools, Vision, Reasoning, JSON |
| `openai/gpt-5.4-pro` | `openai` | 1.1M | $30.00 | $180.00 | Tools, Vision, Reasoning, JSON |
| `openai/gpt-5.5-pro` | `openai` | 1.1M | $30.00 | $180.00 | Tools, Vision, Reasoning, JSON |
| `openai/gpt-6.2-cyber` | `openai` | 1.1M | $40.00 | $200.00 | Reasoning, JSON |
| `google/lyria-3-clip-preview` | `google` | 1M | Free | Free | Vision, JSON |
| `google/lyria-3-pro-preview` | `google` | 1M | Free | Free | Vision, JSON |
| `google/lyria-4` | `google` | 1M | Free | Free | JSON |
| `particle-ai/particle-1:free` | `particle-ai` | 1M | Free | Free | Tools, Vision, Reasoning, JSON |
| `prime-intellect/intellect-4:free` | `prime-intellect` | 1M | Free | Free | Tools, Reasoning, JSON |
| `z-ai/glm-5.3:free` | `z-ai` | 1M | Free | Free | Tools, Reasoning, JSON |
| `~z-ai/glm-latest:free` | `z-ai` | 1M | Free | Free | Tools, Reasoning, JSON |
| `z-ai/glm-5.3-flash:batch` | `z-ai` | 1M | $0.023 | $0.068 | Tools, Vision, Reasoning, JSON |
| `deepseek/deepseek-v4.1-flash-1214` | `deepseek` | 1M | $0.02 | $0.1 | Tools, Vision, Reasoning, JSON |
| `~deepseek/deepseek-flash-latest` | `deepseek` | 1M | $0.02 | $0.1 | Tools, Vision, Reasoning, JSON |
| `thinkingmachines/inkling-2-mini` | `thinkingmachines` | 1M | $0.0248 | $0.099 | Tools, Vision, Reasoning, JSON |
| `deepseek/deepseek-v4.1-flash-1214:batch` | `deepseek` | 1M | $0.02 | $0.115 | Tools, Vision, Reasoning, JSON |
| `qwen/qwen4-35b-a3b` | `qwen` | 1M | $0.02 | $0.15 | Tools, Vision, Reasoning, JSON |
| `tencent/hy4-flash` | `tencent` | 1M | $0.035 | $0.1405 | Tools, Vision, Reasoning, JSON |
| `tencent/hy4.1-flash` | `tencent` | 1M | $0.035 | $0.1405 | Tools, Vision, Reasoning, JSON |
| `mistralai/mistral-5-nano` | `mistralai` | 1M | $0.042 | $0.12 | Tools, Vision, Reasoning, JSON |
| `deepseek/deepseek-v4.1-flash-1017:batch` | `deepseek` | 1M | $0.035 | $0.149 | Tools, Vision, Reasoning, JSON |
| `qwen/qwen4-35b-a3b:tee` | `qwen` | 1M | $0.029 | $0.175 | Tools, Vision, Reasoning, JSON |
| `qwen/qwen4-35b-a3b:batch` | `qwen` | 1M | $0.03 | $0.18 | Tools, Vision, Reasoning, JSON |
| `deepseek/deepseek-v4-flash-0731:batch` | `deepseek` | 1M | $0.048 | $0.144 | Tools, Reasoning, JSON |
| `deepseek/deepseek-v4.1-flash:batch` | `deepseek` | 1M | $0.05 | $0.15 | Tools, Vision, Reasoning, JSON |
| `deepseek/deepseek-v4-flash-0731` | `deepseek` | 1M | $0.06 | $0.18 | Tools, Reasoning, JSON |
| `~deepseek/deepseek-v4-flash-latest` | `deepseek` | 1M | $0.06 | $0.18 | Tools, Reasoning, JSON |
| `deepseek/deepseek-v4.1-flash` | `deepseek` | 1M | $0.05 | $0.24 | Tools, Vision, Reasoning, JSON |
| `deepseek/deepseek-v4.1-flash-1017` | `deepseek` | 1M | $0.04 | $0.3 | Tools, Vision, Reasoning, JSON |
| `deepseek/deepseek-v4-flash` | `deepseek` | 1M | $0.09 | $0.18 | Tools, Reasoning, JSON |
| `inclusionai/ling-3.1-flash` | `inclusionai` | 1M | $0.075 | $0.225 | Tools, Reasoning, JSON |
| `z-ai/glm-5.3-flash` | `z-ai` | 1M | $0.075 | $0.25 | Tools, Vision, Reasoning, JSON |
| `~z-ai/glm-flash-latest` | `z-ai` | 1M | $0.075 | $0.25 | Tools, Vision, Reasoning, JSON |
| `mistralai/mistral-5-flash` | `mistralai` | 1M | $0.084 | $0.24 | Tools, Vision, Reasoning, JSON |
| `meta/muse-ember-1.1` | `meta` | 1M | $0.07 | $0.35 | Tools, Vision, Reasoning, JSON |
| `google/gemini-2.5-flash-lite` | `google` | 1M | $0.1 | $0.4 | Tools, Vision, Reasoning, JSON |
| `prime-intellect/intellect-4` | `prime-intellect` | 1M | $0.1 | $0.4 | Tools, Reasoning, JSON |
| `xiaomi/mimo-v2.6-flash` | `xiaomi` | 1M | $0.14 | $0.28 | Tools, Vision, Reasoning, JSON |
| `particle-ai/particle-1` | `particle-ai` | 1M | $0.07 | $0.5 | Tools, Vision, Reasoning, JSON |
| `z-ai/glm-5.3-flash:tee` | `z-ai` | 1M | $0.08 | $0.5 | Tools, Vision, Reasoning, JSON |
| `~z-ai/glm-flash-latest:tee` | `z-ai` | 1M | $0.08 | $0.5 | Tools, Vision, Reasoning, JSON |
| `reflection/beam-1.0-501b-a23b` | `reflection` | 1M | $0.125 | $0.4 | Tools, Reasoning, JSON |
| `meta/muse-ember` | `meta` | 1M | $0.1 | $0.5 | Tools, Vision, Reasoning, JSON |
| `nvidia/nemotron-3.5-super-vl` | `nvidia` | 1M | $0.15 | $0.47 | Tools, Vision, Reasoning, JSON |
| `thinkingmachines/inkling-2-small` | `thinkingmachines` | 1M | $0.15 | $0.5 | Tools, Vision, Reasoning, JSON |
| `minimax/minimax-m3.1-flash` | `minimax` | 1M | $0.15 | $0.6 | Tools, Vision, Reasoning, JSON |
| `google/gemini-3.1-flash-lite:batch` | `google` | 1M | $0.125 | $0.75 | Tools, Vision, Reasoning, JSON |
| `deepseek/deepseek-v4-flash-vision-exp` | `deepseek` | 1M | $0.2156 | $0.6468 | Tools, Vision, Reasoning, JSON |
| `google/gemini-3.5-flash-lite:batch` | `google` | 1M | $0.15 | $1.25 | Tools, Vision, Reasoning, JSON |
| `deepseek/deepseek-v4.1-flash-1214:tee` | `deepseek` | 1M | $0.21 | $1.10 | Tools, Vision, Reasoning, JSON |
| `~deepseek/deepseek-flash-latest:tee` | `deepseek` | 1M | $0.21 | $1.10 | Tools, Vision, Reasoning, JSON |
| `meta/muse-glimmer-1.5` | `meta` | 1M | $0.29 | $1.20 | Tools, Vision, Reasoning, JSON |
| `z-ai/glm-5.3:batch` | `z-ai` | 1M | $0.28 | $1.25 | Tools, Reasoning, JSON |
| `deepseek/deepseek-v4.1-flash-1017:tee` | `deepseek` | 1M | $0.3 | $1.20 | Tools, Vision, Reasoning, JSON |
| `meta/muse-glimmer-1.5:tee` | `meta` | 1M | $0.3 | $1.20 | Tools, Vision, Reasoning, JSON |
| `minimax/minimax-m3` | `minimax` | 1M | $0.3 | $1.20 | Tools, Vision, Reasoning, JSON |
| `moonshotai/kimi-k3.2-flash` | `moonshotai` | 1M | $0.3 | $1.20 | Tools, Vision, Reasoning, JSON |
| `xiaomi/mimo-v2.6-pro` | `xiaomi` | 1M | $0.435 | $0.87 | Tools, Vision, Reasoning, JSON |
| `google/gemini-3-flash-preview:batch` | `google` | 1M | $0.25 | $1.50 | Tools, Vision, Reasoning, JSON |
| `google/gemini-3.1-flash-lite` | `google` | 1M | $0.25 | $1.50 | Tools, Vision, Reasoning, JSON |
| `google/gemini-3.1-flash-lite-preview` | `google` | 1M | $0.25 | $1.50 | Tools, Vision, Reasoning, JSON |
| `z-ai/glm-5.3-flashx` | `z-ai` | 1M | $0.37 | $1.25 | Tools, Vision, Reasoning, JSON |
| `z-ai/glm-5.3-flashx-legal` | `z-ai` | 1M | $0.37 | $1.25 | Tools, Vision, Reasoning, JSON |
| `xiaomi/mimo-v2.6-flash-mopd` | `xiaomi` | 1M | $0.5 | $1.00 | Tools, Vision, Reasoning, JSON |
| `tencent/hy4` | `tencent` | 1M | $0.417 | $1.25 | Tools, Vision, Reasoning, JSON |
| `amazon/ergo-1.0:batch` | `amazon` | 1M | $0.485 | $1.47 | Tools, Reasoning, JSON |
| `google/gemini-3.6-flash:batch` | `google` | 1M | $0.375 | $1.88 | Tools, Vision, Reasoning, JSON |
| `google/gemini-3.7-flash:batch` | `google` | 1M | $0.375 | $1.88 | Tools, Vision, Reasoning, JSON |
| `google/gemini-3.8-flash:batch` | `google` | 1M | $0.375 | $1.88 | Tools, Vision, Reasoning, JSON |
| `z-ai/glm-5.3` | `z-ai` | 1M | $0.45 | $2.00 | Tools, Reasoning, JSON |
| `google/gemini-3.5-flash-lite` | `google` | 1M | $0.3 | $2.50 | Tools, Vision, Reasoning, JSON |
| `deepseek/deepseek-v4-pro` | `deepseek` | 1M | $0.89 | $1.51 | Tools, Reasoning, JSON |
| `mistralai/mistral-large-4-0` | `mistralai` | 1M | $0.7 | $2.10 | Tools, Vision, Reasoning, JSON |
| `tencent/hy4.1-flash:tee` | `tencent` | 1M | $0.6 | $2.40 | Tools, Vision, Reasoning, JSON |
| `z-ai/glm-5.2` | `z-ai` | 1M | $0.62 | $2.42 | Tools, Reasoning, JSON |
| `google/gemini-3-flash-preview` | `google` | 1M | $0.5 | $3.00 | Tools, Vision, Reasoning, JSON |
| `minimax/minimax-m4` | `minimax` | 1M | $0.8 | $3.10 | Tools, Vision, Reasoning, JSON |
| `stepfun/step-5` | `stepfun` | 1M | $1.00 | $2.70 | Tools, Vision, Reasoning, JSON |
| `amazon/ergo-1.0` | `amazon` | 1M | $1.00 | $3.00 | Tools, Reasoning, JSON |
| `google/gemini-3.6-flash` | `google` | 1M | $0.75 | $3.75 | Tools, Vision, Reasoning, JSON |
| `google/gemini-3.7-flash` | `google` | 1M | $0.75 | $3.75 | Tools, Vision, Reasoning, JSON |
| `google/gemini-4-hydrogen:batch` | `google` | 1M | $0.75 | $3.75 | Tools, Vision, Reasoning, JSON |
| `google/gemini-helium:batch` | `google` | 1M | $0.75 | $3.75 | Tools, Vision, Reasoning, JSON |
| `google/gemini-3.8-flash` | `google` | 1M | $0.825 | $4.12 | Tools, Vision, Reasoning, JSON |
| `moonshotai/kimi-k3.1-pro:batch` | `moonshotai` | 1M | $0.372 | $5.58 | Tools, Vision, Reasoning, JSON |
| `google/gemini-3.5-flash:batch` | `google` | 1M | $0.75 | $4.50 | Tools, Vision, Reasoning, JSON |
| `deepseek/deepseek-v4-pro-0813` | `deepseek` | 1M | $1.32 | $3.96 | Tools, Reasoning, JSON |
| `~deepseek/deepseek-pro-latest` | `deepseek` | 1M | $1.32 | $3.96 | Tools, Reasoning, JSON |
| `meta/muse-spark-1.1` | `meta` | 1M | $1.25 | $4.25 | Tools, Vision, Reasoning, JSON |
| `meta/muse-spark-1.2` | `meta` | 1M | $1.25 | $4.25 | Tools, Vision, Reasoning, JSON |
| `meta/muse-spark-1.3` | `meta` | 1M | $1.25 | $4.25 | Tools, Vision, Reasoning, JSON |
| `meta/muse-spark-open` | `meta` | 1M | $1.25 | $4.25 | Tools, Vision, Reasoning, JSON |
| `thinkingmachines/inkling` | `thinkingmachines` | 1M | $1.20 | $5.00 | Tools, Vision, Reasoning |
| `z-ai/glm-5.4` | `z-ai` | 1M | $1.40 | $4.40 | Tools, Vision, Reasoning, JSON |
| `~z-ai/glm-latest` | `z-ai` | 1M | $1.40 | $4.40 | Tools, Vision, Reasoning, JSON |
| `moonshotai/kimi-k3.1-pro` | `moonshotai` | 1M | $0.3 | $8.00 | Tools, Vision, Reasoning, JSON |
| `~moonshotai/kimi-pro-latest` | `moonshotai` | 1M | $0.3 | $8.00 | Tools, Vision, Reasoning, JSON |
| `google/gemini-3.1-pro-preview:batch` | `google` | 1M | $1.00 | $6.00 | Tools, Vision, Reasoning, JSON |
| `amazon/ergo-1.0:tee` | `amazon` | 1M | $1.60 | $5.05 | Tools, Reasoning, JSON |
| `z-ai/glm-5.3:tee` | `z-ai` | 1M | $1.80 | $5.75 | Tools, Reasoning, JSON |
| `~z-ai/glm-latest:tee` | `z-ai` | 1M | $1.80 | $5.75 | Tools, Reasoning, JSON |
| `google/gemini-4-hydrogen` | `google` | 1M | $1.50 | $7.50 | Tools, Vision, Reasoning, JSON |
| `google/gemini-4-neon:batch` | `google` | 1M | $1.50 | $7.50 | Tools, Vision, Reasoning, JSON |
| `google/gemini-helium` | `google` | 1M | $1.50 | $7.50 | Tools, Vision, Reasoning, JSON |
| `~google/gemini-flash-latest` | `google` | 1M | $1.50 | $7.50 | Tools, Vision, Reasoning, JSON |
| `~google/gemini-helium-latest` | `google` | 1M | $1.50 | $7.50 | Tools, Vision, Reasoning, JSON |
| `google/gemini-3.5-flash` | `google` | 1M | $1.50 | $9.00 | Tools, Vision, Reasoning, JSON |
| `google/gemini-2.5-pro-preview` | `google` | 1M | $1.25 | $10.00 | Tools, Vision, Reasoning, JSON |
| `google/gemini-4-argon:batch` | `google` | 1M | $2.00 | $10.00 | Tools, Vision, Reasoning, JSON |
| `google/gemini-4-carbon:batch` | `google` | 1M | $2.00 | $10.00 | Tools, Vision, Reasoning, JSON |
| `moonshotai/kimi-k3` | `moonshotai` | 1M | $0.192 | $15.90 | Tools, Vision, Reasoning, JSON |
| `~moonshotai/kimi-latest` | `moonshotai` | 1M | $0.192 | $15.90 | Tools, Vision, Reasoning, JSON |
| `google/gemini-3.1-pro-preview` | `google` | 1M | $2.00 | $12.00 | Tools, Vision, Reasoning, JSON |
| `google/gemini-3.1-pro-preview-customtools` | `google` | 1M | $2.00 | $12.00 | Tools, Vision, Reasoning, JSON |
| `moonshotai/kimi-k3:batch` | `moonshotai` | 1M | $2.28 | $11.40 | Tools, Vision, Reasoning, JSON |
| `moonshotai/kimi-k3.1-pro:tee` | `moonshotai` | 1M | $2.70 | $13.50 | Tools, Vision, Reasoning, JSON |
| `~moonshotai/kimi-pro-latest:tee` | `moonshotai` | 1M | $2.70 | $13.50 | Tools, Vision, Reasoning, JSON |
| `xiaomi/mimo-v2.6-pro-ultraspeed` | `xiaomi` | 1M | $4.35 | $8.70 | Tools, Vision, Reasoning, JSON |
| `fireworks/ember-1` | `fireworks` | 1M | $3.00 | $15.00 | Tools, Vision, Reasoning, JSON |
| `google/gemini-4-neon` | `google` | 1M | $3.00 | $15.00 | Tools, Vision, Reasoning, JSON |
| `~google/gemini-neon-latest` | `google` | 1M | $3.00 | $15.00 | Tools, Vision, Reasoning, JSON |
| `google/gemini-4-argon` | `google` | 1M | $4.00 | $20.00 | Tools, Vision, Reasoning, JSON |
| `google/gemini-4-carbon` | `google` | 1M | $4.00 | $20.00 | Tools, Vision, Reasoning, JSON |
| `meta/muse-wonder` | `meta` | 1M | $4.00 | $20.00 | Tools, Vision, Reasoning, JSON |
| `~google/gemini-carbon-latest` | `google` | 1M | $4.00 | $20.00 | Tools, Vision, Reasoning, JSON |
| `~google/gemini-pro-latest` | `google` | 1M | $4.00 | $20.00 | Tools, Vision, Reasoning, JSON |
| `openai/gpt-4.1-nano` | `openai` | 1M | $0.1 | $0.4 | Tools, Vision, JSON |
| `openai/gpt-4.1-mini:batch` | `openai` | 1M | $0.2 | $0.8 | Tools, Vision, JSON |
| `openai/gpt-4.1-mini` | `openai` | 1M | $0.4 | $1.60 | Tools, Vision, JSON |
| `openai/gpt-4.1:batch` | `openai` | 1M | $1.00 | $4.00 | Tools, Vision, JSON |
| `openai/gpt-4.1` | `openai` | 1M | $2.00 | $8.00 | Tools, Vision, JSON |
| `writer/palmyra-x5` | `writer` | 1M | $0.6 | $6.00 | - |
| `thedrummer/unslopnemo-12b` | `thedrummer` | 1M | $0.4 | $0.4 | JSON |
| `baidu/ernie-5.5-flash-preview` | `baidu` | 1M | $0.28 | $1.13 | Tools, Reasoning, JSON |
| `qwen/qwen3.8-27b` | `qwen` | 1M | $0.04 | $2.30 | Tools, Vision, Reasoning, JSON |
| `baidu/ernie-light-dt-1.0-intl` | `baidu` | 1M | $1.13 | $3.94 | Tools, Reasoning, JSON |
| `nvidia/nemotron-3-ultra-550b-a55b:free` | `nvidia` | 1M | Free | Free | Tools, Reasoning |
| `nvidia/nemotron-3.5-lightning:free` | `nvidia` | 1M | Free | Free | Tools, Reasoning |
| `nvidia/nemotron-3.5-super-vl:free` | `nvidia` | 1M | Free | Free | Tools, Vision, Reasoning, JSON |
| `scaledown/toolcall:free` | `scaledown` | 1M | Free | Free | Tools |
| `scaledown/extract` | `scaledown` | 1M | $0.04 | Free | Vision |
| `scaledown/summarize` | `scaledown` | 1M | $0.04 | Free | Vision |
| `qwen/qwen3.7-flash` | `qwen` | 1M | $0.03 | $0.13 | Tools, Vision, Reasoning, JSON |
| `anthropic/claude-haiku-5.5:batch` | `anthropic` | 1M | $0.05 | $0.25 | Tools, Vision, Reasoning, JSON |
| `qwen/qwen3.5-flash-02-23` | `qwen` | 1M | $0.065 | $0.26 | Tools, Vision, Reasoning, JSON |
| `anthropic/claude-haiku-5.5` | `anthropic` | 1M | $0.1 | $0.5 | Tools, Vision, Reasoning, JSON |
| `~anthropic/claude-haiku-latest` | `anthropic` | 1M | $0.1 | $0.5 | Tools, Vision, Reasoning, JSON |
| `qwen/qwen3.8-flash` | `qwen` | 1M | $0.15 | $0.47 | Tools, Vision, Reasoning, JSON |
| `qwen/qwen3.8-omni-flash` | `qwen` | 1M | $0.15 | $0.47 | Tools, Vision, Reasoning, JSON |
| `qwen/qwen-plus` | `qwen` | 1M | $0.26 | $0.78 | Tools, JSON |
| `qwen/qwen3-coder-flash` | `qwen` | 1M | $0.195 | $0.975 | Tools, JSON |
| `qwen/qwen3.6-flash` | `qwen` | 1M | $0.1875 | $1.12 | Tools, Vision, Reasoning, JSON |
| `qwen/qwen3.7-plus` | `qwen` | 1M | $0.32 | $1.28 | Tools, Vision, Reasoning, JSON |
| `qwen/qwen3.5-plus-02-15` | `qwen` | 1M | $0.26 | $1.56 | Tools, Vision, Reasoning, JSON |
| `qwen/qwen3.5-plus-20260420` | `qwen` | 1M | $0.3 | $1.80 | Tools, Vision, Reasoning, JSON |
| `qwen/qwen3.6-plus` | `qwen` | 1M | $0.325 | $1.95 | Tools, Vision, Reasoning, JSON |
| `amazon/nova-2-lite-v1` | `amazon` | 1M | $0.33 | $2.75 | Tools, Vision, Reasoning |
| `x-ai/grok-4.3:batch` | `x-ai` | 1M | $1.00 | $2.00 | Tools, Vision, Reasoning, JSON |
| `x-ai/grok-4.3` | `x-ai` | 1M | $1.25 | $2.50 | Tools, Vision, Reasoning, JSON |
| `anthropic/claude-sonnet-5.5:batch` | `anthropic` | 1M | $1.00 | $5.00 | Tools, Vision, Reasoning, JSON |
| `anthropic/claude-sonnet-5.6:batch` | `anthropic` | 1M | $1.00 | $5.00 | Tools, Vision, Reasoning, JSON |
| `anthropic/claude-sonnet-5:batch` | `anthropic` | 1M | $1.00 | $5.00 | Tools, Vision, Reasoning, JSON |
| `qwen/qwen4-max` | `qwen` | 1M | $1.43 | $4.28 | Tools, Vision, Reasoning, JSON |
| `qwen/qwen3.7-max` | `qwen` | 1M | $1.48 | $4.42 | Tools, Reasoning, JSON |
| `z-ai/glm-5.3-prime` | `z-ai` | 1M | $1.68 | $5.28 | Tools, Reasoning, JSON |
| `anthropic/claude-sonnet-4.6:batch` | `anthropic` | 1M | $1.50 | $7.50 | Tools, Vision, Reasoning, JSON |
| `qwen/qwen3.8-2.4t-a95b` | `qwen` | 1M | $2.00 | $6.00 | Tools, Reasoning, JSON |
| `qwen/qwen3.8-max-0902` | `qwen` | 1M | $2.00 | $6.00 | Tools, Vision, Reasoning, JSON |
| `sakana/fugu-max` | `sakana` | 1M | $2.00 | $6.00 | Tools, Vision, Reasoning, JSON |
| `anthropic/claude-opus-5.5:batch` | `anthropic` | 1M | $2.00 | $10.00 | Tools, Vision, Reasoning, JSON |
| `anthropic/claude-opus-5.6:batch` | `anthropic` | 1M | $2.00 | $10.00 | Tools, Vision, Reasoning, JSON |
| `anthropic/claude-sonnet-5` | `anthropic` | 1M | $2.00 | $10.00 | Tools, Vision, Reasoning, JSON |
| `anthropic/claude-sonnet-5.5` | `anthropic` | 1M | $2.00 | $10.00 | Tools, Vision, Reasoning, JSON |
| `anthropic/claude-sonnet-5.6` | `anthropic` | 1M | $2.00 | $10.00 | Tools, Vision, Reasoning, JSON |
| `~anthropic/claude-sonnet-latest` | `anthropic` | 1M | $2.00 | $10.00 | Tools, Vision, Reasoning, JSON |
| `anthropic/claude-opus-4.6:batch` | `anthropic` | 1M | $2.50 | $12.50 | Tools, Vision, Reasoning, JSON |
| `anthropic/claude-opus-4.7:batch` | `anthropic` | 1M | $2.50 | $12.50 | Tools, Vision, Reasoning, JSON |
| `anthropic/claude-opus-4.8:batch` | `anthropic` | 1M | $2.50 | $12.50 | Tools, Vision, Reasoning, JSON |
| `anthropic/claude-opus-5:batch` | `anthropic` | 1M | $2.50 | $12.50 | Tools, Vision, Reasoning, JSON |
| `anthropic/claude-sonnet-4.5` | `anthropic` | 1M | $3.00 | $15.00 | Tools, Vision, Reasoning, JSON |
| `anthropic/claude-sonnet-4.6` | `anthropic` | 1M | $3.00 | $15.00 | Tools, Vision, Reasoning, JSON |
| `qwen/qwen3.8-max-prime` | `qwen` | 1M | $4.00 | $12.00 | Tools, Vision, Reasoning, JSON |
| `anthropic/claude-fable-5.2:batch` | `anthropic` | 1M | $4.00 | $20.00 | Tools, Vision, Reasoning, JSON |
| `anthropic/claude-opus-5.5` | `anthropic` | 1M | $4.00 | $20.00 | Tools, Vision, Reasoning, JSON |
| `anthropic/claude-opus-5.6` | `anthropic` | 1M | $4.00 | $20.00 | Tools, Vision, Reasoning, JSON |
| `~anthropic/claude-opus-latest` | `anthropic` | 1M | $4.00 | $20.00 | Tools, Vision, Reasoning, JSON |
| `anthropic/claude-fable-5.1:batch` | `anthropic` | 1M | $5.00 | $25.00 | Tools, Vision, Reasoning, JSON |
| `anthropic/claude-fable-5:batch` | `anthropic` | 1M | $5.00 | $25.00 | Tools, Vision, Reasoning, JSON |
| `anthropic/claude-opus-4.6` | `anthropic` | 1M | $5.00 | $25.00 | Tools, Vision, Reasoning, JSON |
| `anthropic/claude-opus-4.7` | `anthropic` | 1M | $5.00 | $25.00 | Tools, Vision, Reasoning, JSON |
| `anthropic/claude-opus-4.8` | `anthropic` | 1M | $5.00 | $25.00 | Tools, Vision, Reasoning, JSON |
| `anthropic/claude-opus-5` | `anthropic` | 1M | $5.00 | $25.00 | Tools, Vision, Reasoning, JSON |
| `sakana/fugu-ultra` | `sakana` | 1M | $5.00 | $30.00 | Tools, Vision, Reasoning, JSON |
| `sakana/fugu-ultra-v2` | `sakana` | 1M | $5.00 | $30.00 | Tools, Vision, Reasoning, JSON |
| `anthropic/claude-fable-5.2` | `anthropic` | 1M | $8.00 | $40.00 | Tools, Vision, Reasoning, JSON |
| `anthropic/claude-mythos-5.2` | `anthropic` | 1M | $8.00 | $40.00 | Tools, Vision, Reasoning, JSON |
| `~anthropic/claude-fable-latest` | `anthropic` | 1M | $8.00 | $40.00 | Tools, Vision, Reasoning, JSON |
| `anthropic/claude-fable-5` | `anthropic` | 1M | $10.00 | $50.00 | Tools, Vision, Reasoning, JSON |
| `anthropic/claude-fable-5.1` | `anthropic` | 1M | $10.00 | $50.00 | Tools, Vision, Reasoning, JSON |
| `anthropic/claude-mythos-5` | `anthropic` | 1M | $10.00 | $50.00 | Tools, Vision, Reasoning, JSON |
| `anthropic/claude-mythos-5.1` | `anthropic` | 1M | $10.00 | $50.00 | Tools, Vision, Reasoning, JSON |
| `upstage/solar-mini-4-5` | `upstage` | 524.3K | $0.03 | $0.12 | Tools, Reasoning, JSON |
| `upstage/solar-pro-4-contributor` | `upstage` | 524.3K | $0.09 | $0.36 | Tools, Reasoning, JSON |
| `upstage/solar-pro4` | `upstage` | 524.3K | $0.15 | $0.6 | Tools, Reasoning, JSON |
| `minimax/minimax-m3:batch` | `minimax` | 524.3K | $0.224 | $0.88 | Tools, Vision, Reasoning, JSON |
| `thinkingmachines/inkling-2-small:tee` | `thinkingmachines` | 524.3K | $0.3 | $1.00 | Tools, Vision, Reasoning, JSON |
| `thinkingmachines/inkling-small:batch` | `thinkingmachines` | 524.3K | $0.36 | $0.96 | Tools, Vision, Reasoning |
| `meta-llama/llama-4-maverick` | `meta-llama` | 524.3K | $0.35 | $1.00 | Tools, Vision, JSON |
| `x-ai/grok-4.6:batch` | `x-ai` | 500K | $1.60 | $4.80 | Tools, Vision, Reasoning, JSON |
| `x-ai/grok-4.7:batch` | `x-ai` | 500K | $1.60 | $4.80 | Tools, Vision, Reasoning, JSON |
| `x-ai/grok-4.5` | `x-ai` | 500K | $2.00 | $6.00 | Tools, Vision, Reasoning, JSON |
| `x-ai/grok-4.6` | `x-ai` | 500K | $2.00 | $6.00 | Tools, Vision, Reasoning, JSON |
| `x-ai/grok-4.7` | `x-ai` | 500K | $2.00 | $6.00 | Tools, Vision, Reasoning, JSON |
| `~x-ai/grok-latest` | `x-ai` | 500K | $2.00 | $6.00 | Tools, Vision, Reasoning, JSON |
| `openai/gpt-5-nano` | `openai` | 400K | $0.05 | $0.4 | Tools, Vision, Reasoning, JSON |
| `openai/gpt-5.4-nano:batch` | `openai` | 400K | $0.1 | $0.625 | Tools, Vision, Reasoning, JSON |
| `openai/gpt-5.4-nano` | `openai` | 400K | $0.2 | $1.25 | Tools, Vision, Reasoning, JSON |
| `openai/gpt-5-mini` | `openai` | 400K | $0.25 | $2.00 | Tools, Vision, Reasoning, JSON |
| `openai/gpt-5.1-codex-mini` | `openai` | 400K | $0.25 | $2.00 | Tools, Vision, Reasoning, JSON |
| `openai/gpt-5.4-mini:batch` | `openai` | 400K | $0.375 | $2.25 | Tools, Vision, Reasoning, JSON |
| `openai/gpt-5.4-mini` | `openai` | 400K | $0.75 | $4.50 | Tools, Vision, Reasoning, JSON |
| `~openai/gpt-mini-latest` | `openai` | 400K | $0.75 | $4.50 | Tools, Vision, Reasoning, JSON |
| `openai/gpt-5.1:batch` | `openai` | 400K | $0.625 | $5.00 | Tools, Vision, Reasoning, JSON |
| `openai/gpt-5.2:batch` | `openai` | 400K | $0.875 | $7.00 | Tools, Vision, Reasoning, JSON |
| `openai/gpt-5` | `openai` | 400K | $1.25 | $10.00 | Tools, Vision, Reasoning, JSON |
| `openai/gpt-5.1` | `openai` | 400K | $1.25 | $10.00 | Tools, Vision, Reasoning, JSON |
| `openai/gpt-5.1-codex` | `openai` | 400K | $1.25 | $10.00 | Tools, Vision, Reasoning, JSON |
| `openai/gpt-5.1-codex-max` | `openai` | 400K | $1.25 | $10.00 | Tools, Vision, Reasoning, JSON |
| `openai/gpt-5.2` | `openai` | 400K | $1.75 | $14.00 | Tools, Vision, Reasoning, JSON |
| `openai/gpt-5.2-codex` | `openai` | 400K | $1.75 | $14.00 | Tools, Vision, Reasoning, JSON |
| `openai/gpt-5.3-codex` | `openai` | 400K | $1.75 | $14.00 | Tools, Vision, Reasoning, JSON |
| `openai/gpt-chat-latest` | `openai` | 400K | $5.00 | $30.00 | Tools, Vision, JSON |
| `openai/gpt-5.6-cyber` | `openai` | 400K | $12.50 | $75.00 | Tools, Vision, Reasoning, JSON |
| `openai/gpt-5.2-pro:batch` | `openai` | 400K | $10.50 | $84.00 | Tools, Vision, Reasoning, JSON |
| `openai/gpt-5.2-pro` | `openai` | 400K | $21.00 | $168.00 | Tools, Vision, Reasoning, JSON |
| `amazon/nova-lite-v1` | `amazon` | 300K | $0.06 | $0.24 | Tools, Vision |
| `amazon/nova-pro-v1` | `amazon` | 300K | $0.8 | $3.20 | Tools, Vision |
| `openai/gpt-5.4-image-2` | `openai` | 272K | $8.00 | $15.00 | Vision, Reasoning, JSON |
| `google/gemma-4-26b-a4b-it:free` | `google` | 262.1K | Free | Free | Tools, Vision, Reasoning, JSON |
| `google/gemma-4-31b-it:free` | `google` | 262.1K | Free | Free | Tools, Vision, Reasoning, JSON |
| `liquid/lfm-3-1.7b:free` | `liquid` | 262.1K | Free | Free | Tools, Reasoning, JSON |
| `recursive/flint-v1.1:free` | `recursive` | 262.1K | Free | Free | Tools, Reasoning, JSON |
| `~recursive/flint-latest:free` | `recursive` | 262.1K | Free | Free | Tools, Reasoning, JSON |
| `nvidia/nemotron-3.5-lightning` | `nvidia` | 262.1K | $0.025 | $0.1 | Tools, Reasoning, JSON |
| `google/gemma-4-26b-a4b-it:tee` | `google` | 262.1K | $0.032 | $0.117 | Tools, Vision, Reasoning, JSON |
| `mistralai/ministral-8b-2512:batch` | `mistralai` | 262.1K | $0.075 | $0.075 | Tools, Vision, JSON |
| `google/gemma-4-31b-it` | `google` | 262.1K | $0.069 | $0.116 | Tools, Vision, Reasoning, JSON |
| `google/gemma-4-26b-a4b-it` | `google` | 262.1K | $0.0563 | $0.1688 | Tools, Vision, Reasoning, JSON |
| `prism-ml/ternary-bonsai-2-9b` | `prism-ml` | 262.1K | $0.08 | $0.13 | Tools, Vision, Reasoning, JSON |
| `qwen/qwen3.5-9b` | `qwen` | 262.1K | $0.085 | $0.125 | Tools, Vision, Reasoning, JSON |
| `thinkingmachines/inkling-2-mini:tee` | `thinkingmachines` | 262.1K | $0.06 | $0.24 | Tools, Vision, Reasoning, JSON |
| `liquid/lfm-3-1.7b` | `liquid` | 262.1K | $0.08 | $0.2 | Tools, Reasoning, JSON |
| `mistralai/mistral-small-2603:batch` | `mistralai` | 262.1K | $0.075 | $0.3 | Tools, Vision, Reasoning, JSON |
| `qwen/qwen3-30b-a3b-instruct-2507` | `qwen` | 262.1K | $0.09 | $0.3 | Tools, JSON |
| `google/gemma-4-31b-it:tee` | `google` | 262.1K | $0.095 | $0.29 | Tools, Vision, Reasoning, JSON |
| `mistralai/ministral-8b-2512` | `mistralai` | 262.1K | $0.15 | $0.15 | Tools, Vision, JSON |
| `qwen/qwen3-30b-a3b-instruct-2507:tee` | `qwen` | 262.1K | $0.1 | $0.32 | Tools, JSON |
| `nvidia/nemotron-3-super-120b-a12b` | `nvidia` | 262.1K | $0.075 | $0.4 | Tools, Reasoning, JSON |
| `bytedance-seed/seed-2.0-mini` | `bytedance-seed` | 262.1K | $0.1 | $0.4 | Tools, Vision, Reasoning, JSON |
| `prism-ml/ternary-bonsai-2-27b` | `prism-ml` | 262.1K | $0.075 | $0.5 | Tools, Vision, Reasoning, JSON |
| `mistralai/ministral-14b-2512` | `mistralai` | 262.1K | $0.2 | $0.2 | Tools, Vision, JSON |
| `mistralai/mistral-small-2603` | `mistralai` | 262.1K | $0.15 | $0.6 | Tools, Vision, Reasoning, JSON |
| `qwen/qwen3-coder-30b-a3b-instruct` | `qwen` | 262.1K | $0.15 | $0.6 | Tools, JSON |
| `qwen/qwen3-vl-30b-a3b-instruct` | `qwen` | 262.1K | $0.15 | $0.6 | Tools, Vision, JSON |
| `qwen/qwen3-coder-next:tee` | `qwen` | 262.1K | $0.11 | $0.8 | Tools, JSON |
| `qwen/qwen3-coder-next` | `qwen` | 262.1K | $0.12 | $0.8 | Tools, JSON |
| `qwen/qwen3-vl-30b-a3b-instruct:tee` | `qwen` | 262.1K | $0.17 | $0.65 | Tools, Vision, JSON |
| `qwen/qwen3-235b-a22b-2507` | `qwen` | 262.1K | $0.14 | $0.8 | Tools, JSON |
| `qwen/qwen3.6-35b-a3b` | `qwen` | 262.1K | $0.12 | $0.9 | Tools, Vision, Reasoning, JSON |
| `qwen/qwen3-next-80b-a3b-instruct` | `qwen` | 262.1K | $0.09 | $1.10 | Tools, JSON |
| `qwen/qwen3.8-27b:tee` | `qwen` | 262.1K | $0.04 | $1.25 | Tools, Vision, Reasoning, JSON |
| `qwen/qwen3.5-35b-a3b` | `qwen` | 262.1K | $0.14 | $1.00 | Tools, Vision, Reasoning, JSON |
| `mistralai/mistral-large-2512:batch` | `mistralai` | 262.1K | $0.25 | $0.75 | Tools, Vision, JSON |
| `qwen/qwen3-vl-8b-instruct` | `qwen` | 262.1K | $0.25 | $0.75 | Tools, Vision, JSON |
| `qwen/qwen3.7-plus:batch` | `qwen` | 262.1K | $0.23 | $0.92 | Tools, Vision, Reasoning, JSON |
| `inclusionai/ling-3.2-flash` | `inclusionai` | 262.1K | $0.3 | $0.9 | Tools, Vision, Reasoning, JSON |
| `qwen/qwen3-coder` | `qwen` | 262.1K | $0.3 | $1.00 | Tools, JSON |
| `motif-technologies/motif-3` | `motif-technologies` | 262.1K | $0.3 | $1.20 | Tools, Reasoning, JSON |
| `nvidia/nemotron-3-ultra-550b-a55b` | `nvidia` | 262.1K | $0.3 | $1.20 | Tools, Reasoning, JSON |
| `morph/morph-v3-large:batch` | `morph` | 262.1K | $0.45 | $0.95 | JSON |
| `qwen/qwen3.8-27b:batch` | `qwen` | 262.1K | $0.16 | $2.00 | Tools, Vision, Reasoning, JSON |
| `inclusionai/ling-3.2-air` | `inclusionai` | 262.1K | $0.5 | $1.00 | Tools, Vision, Reasoning |
| `qwen/qwen3-vl-235b-a22b-instruct` | `qwen` | 262.1K | $0.21 | $1.90 | Tools, Vision, JSON |
| `qwen/qwen3.5-27b:tee` | `qwen` | 262.1K | $0.225 | $1.88 | Tools, Vision, Reasoning, JSON |
| `bytedance-seed/seed-2.0-lite` | `bytedance-seed` | 262.1K | $0.25 | $2.00 | Tools, Vision, Reasoning, JSON |
| `qwen/qwen3.5-122b-a10b` | `qwen` | 262.1K | $0.26 | $2.08 | Tools, Vision, Reasoning, JSON |
| `mistralai/mistral-large-2512` | `mistralai` | 262.1K | $0.5 | $1.50 | Tools, Vision, JSON |
| `radixark/daisyrose-27b` | `radixark` | 262.1K | $0.2 | $2.50 | Tools, Vision, Reasoning, JSON |
| `qwen/qwen3.5-27b` | `qwen` | 262.1K | $0.26 | $2.60 | Tools, Vision, Reasoning, JSON |
| `aion-labs/aion-3.5-mini` | `aion-labs` | 262.1K | $0.7 | $1.40 | Tools, Reasoning, JSON |
| `morph/morph-v3-fast` | `morph` | 262.1K | $0.8 | $1.20 | JSON |
| `qwen/qwen3.6-27b:tee` | `qwen` | 262.1K | $0.31 | $3.04 | Tools, Vision, Reasoning, JSON |
| `bytedance-seed/seed-2-1-turbo` | `bytedance-seed` | 262.1K | $0.5 | $2.50 | Tools, Vision, Reasoning, JSON |
| `nex-agi/nex-ic` | `nex-agi` | 262.1K | $0.6 | $2.40 | Tools, Vision, Reasoning, JSON |
| `qwen/qwen3.6-27b` | `qwen` | 262.1K | $0.45 | $3.20 | Tools, Vision, Reasoning, JSON |
| `morph/morph-v3-large` | `morph` | 262.1K | $0.9 | $1.90 | JSON |
| `elorian/glimpse` | `elorian` | 262.1K | $0.6 | $3.00 | Tools, Vision, Reasoning, JSON |
| `moonshotai/kimi-k2.5` | `moonshotai` | 262.1K | $0.6 | $3.00 | Tools, Vision, Reasoning, JSON |
| `qwen/qwen3.5-397b-a17b` | `qwen` | 262.1K | $0.5 | $3.60 | Tools, Vision, Reasoning, JSON |
| `moonshotai/kimi-k2.6` | `moonshotai` | 262.1K | $0.65 | $3.41 | Tools, Vision, Reasoning, JSON |
| `moonshotai/kimi-k2.7-code` | `moonshotai` | 262.1K | $0.63 | $3.50 | Tools, Vision, Reasoning, JSON |
| `mistralai/mistral-medium-3-5:batch` | `mistralai` | 262.1K | $0.75 | $3.75 | Tools, Vision, Reasoning, JSON |
| `qwen/qwen3.8-max-0902:batch` | `qwen` | 262.1K | $1.15 | $3.45 | Tools, Vision, Reasoning, JSON |
| `sakana/sakana-namazu` | `sakana` | 262.1K | $1.90 | $6.00 | Tools, Vision, Reasoning, JSON |
| `mistralai/mistral-medium-3-5` | `mistralai` | 262.1K | $1.50 | $7.50 | Tools, Vision, Reasoning, JSON |
| `aion-labs/aion-3.5` | `aion-labs` | 262.1K | $3.00 | $6.00 | Tools, Reasoning, JSON |
| `kt/midm-k-3.0-pro` | `kt` | 261.8K | $0.2 | $0.8 | Tools, Reasoning, JSON |
| `nvidia/nemotron-3-nano-omni-30b-a3b-reasoning:free` | `nvidia` | 256K | Free | Free | Tools, Vision, Reasoning |
| `mistralai/codestral-2508:batch` | `mistralai` | 256K | $0.15 | $0.45 | Tools, JSON |
| `stepfun/step-3.7-flash` | `stepfun` | 256K | $0.2 | $1.15 | Tools, Vision, Reasoning, JSON |
| `mistralai/codestral-2508` | `mistralai` | 256K | $0.3 | $0.9 | Tools, JSON |
| `relace/relace-apply-3` | `relace` | 256K | $0.85 | $1.25 | - |
| `relace/relace-search` | `relace` | 256K | $1.00 | $3.00 | Tools, JSON |
| `cohere/command-a` | `cohere` | 256K | $2.50 | $10.00 | Tools, JSON |
| `z-ai/glm-5` | `z-ai` | 204.8K | $0.6 | $1.92 | Tools, Reasoning, JSON |
| `z-ai/glm-5.1` | `z-ai` | 204.8K | $1.95 | $6.20 | Tools, Reasoning, JSON |
| `z-ai/glm-4.7` | `z-ai` | 202.8K | $0.4 | $1.75 | Tools, Reasoning, JSON |
| `z-ai/glm-4.6` | `z-ai` | 202.8K | $0.5 | $2.00 | Tools, Reasoning, JSON |
| `z-ai/glm-5v-turbo` | `z-ai` | 202.8K | $1.20 | $4.00 | Tools, Vision, Reasoning, JSON |
| `z-ai/glm-5.1:tee` | `z-ai` | 202.8K | $1.95 | $6.20 | Tools, Reasoning, JSON |
| `openrouter/free` | `openrouter` | 200K | Free | Free | Tools, Vision, Reasoning, JSON |
| `anthropic/claude-haiku-4.5:batch` | `anthropic` | 200K | $0.5 | $2.50 | Tools, Vision, Reasoning, JSON |
| `anthropic/claude-haiku-4.5` | `anthropic` | 200K | $1.00 | $5.00 | Tools, Vision, Reasoning, JSON |
| `anthropic/claude-opus-4.5:batch` | `anthropic` | 200K | $2.50 | $12.50 | Tools, Vision, Reasoning, JSON |
| `perplexity/sonar-pro` | `perplexity` | 200K | $3.00 | $15.00 | Vision |
| `perplexity/sonar-pro-search` | `perplexity` | 200K | $3.00 | $15.00 | Vision, Reasoning, JSON |
| `anthropic/claude-opus-4.5` | `anthropic` | 200K | $5.00 | $25.00 | Tools, Vision, Reasoning, JSON |
| `anthropic/claude-opus-4.1:batch` | `anthropic` | 200K | $7.50 | $37.50 | Tools, Vision, Reasoning, JSON |
| `anthropic/claude-opus-4.1` | `anthropic` | 200K | $15.00 | $75.00 | Tools, Vision, Reasoning |

---

Generated automatically by `rateloom`. Machine-readable datasets are available at `data/models.json`, `data/models.csv`, and `data/models.db`.
