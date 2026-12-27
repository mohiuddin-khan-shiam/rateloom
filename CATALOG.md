# rateloom Model Catalog

> **Snapshot updated:** `2026-12-27T12:15:52Z`  
> **Data source:** `offline-sample-fixture`  
> **Models tracked:** 8 across 7 providers  

> **Notice:** This catalog was built from an **offline sample fixture** (`offline-sample-fixture`) for deterministic offline verification and does not represent live verified vendor pricing. Run `rateloom sync --build-site --write-catalog` with network access to pull live OpenRouter pricing.

Prices are normalized to **USD per 1,000,000 tokens**. Blended price assumes a 3:1 input-to-output token ratio (`(3 * input + output) / 4`). A model may appear in both a price/capability tier and **Long-Context (>= 200K)**.

## Summary

| Tier | Count | Criteria |
| --- | ---: | --- |
| Free | 2 | `$0` input and `$0` output |
| Budget | 4 | Non-free with blended price <= `$1.00/1M` |
| Frontier & Reasoning | 3 | Non-free reasoning-capable or blended > `$1.00/1M` |
| Long-Context | 3 | Context window >= `200K` tokens |

## Free Tier

| Model ID | Provider | Context | Input $/1M | Output $/1M | Capabilities |
| --- | --- | ---: | ---: | ---: | --- |
| `meta-llama/sample-instruct-free:free` | `meta-llama` | 131.1K | Free | Free | Tools |
| `qwen/sample-coder-free:free` | `qwen` | 32.8K | Free | Free | - |

## Budget Tier (Blended <= $1.00/1M)

| Model ID | Provider | Context | Input $/1M | Output $/1M | Capabilities |
| --- | --- | ---: | ---: | ---: | --- |
| `google/sample-flash-long` | `google` | 1M | $0.1 | $0.4 | Tools, Vision, JSON |
| `openai/sample-mini` | `openai` | 128K | $0.15 | $0.6 | Tools, Vision, JSON |
| `mistralai/sample-small-budget` | `mistralai` | 128K | $0.2 | $0.6 | Tools, JSON |
| `deepseek/sample-reasoner-r` | `deepseek` | 128K | $0.55 | $2.19 | Tools, Reasoning, JSON |

## Frontier & Reasoning Tier

| Model ID | Provider | Context | Input $/1M | Output $/1M | Capabilities |
| --- | --- | ---: | ---: | ---: | --- |
| `openai/sample-reasoning-pro` | `openai` | 200K | $15.00 | $60.00 | Tools, Vision, Reasoning, JSON |
| `anthropic/sample-frontier-sonnet` | `anthropic` | 200K | $3.00 | $15.00 | Tools, Vision, Reasoning, JSON |
| `deepseek/sample-reasoner-r` | `deepseek` | 128K | $0.55 | $2.19 | Tools, Reasoning, JSON |

## Long-Context Tier (>= 200K Tokens)

| Model ID | Provider | Context | Input $/1M | Output $/1M | Capabilities |
| --- | --- | ---: | ---: | ---: | --- |
| `google/sample-flash-long` | `google` | 1M | $0.1 | $0.4 | Tools, Vision, JSON |
| `anthropic/sample-frontier-sonnet` | `anthropic` | 200K | $3.00 | $15.00 | Tools, Vision, Reasoning, JSON |
| `openai/sample-reasoning-pro` | `openai` | 200K | $15.00 | $60.00 | Tools, Vision, Reasoning, JSON |

---

Generated automatically by `rateloom`. Machine-readable datasets are available at `data/models.json`, `data/models.csv`, and `data/models.db`.
