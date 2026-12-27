# rateloom

<p align="center">
  <img src="assets/logo.svg" alt="rateloom logo" width="96" height="96">
</p>

<p align="center">
  <strong>Living LLM API pricing, context-window, and capability diff tracker with an offline-first CLI cost estimator, SQLite/CSV/JSON datasets, and zero-CDN static dashboard.</strong>
</p>

<p align="center">
  <a href="https://github.com/mohiuddin-khan-shiam/rateloom/actions/workflows/ci.yml"><img src="https://github.com/mohiuddin-khan-shiam/rateloom/actions/workflows/ci.yml/badge.svg" alt="CI"></a>
  <a href="https://github.com/mohiuddin-khan-shiam/rateloom/actions/workflows/daily-sync.yml"><img src="https://github.com/mohiuddin-khan-shiam/rateloom/actions/workflows/daily-sync.yml/badge.svg" alt="Daily Sync"></a>
  <a href="https://github.com/mohiuddin-khan-shiam/rateloom/blob/main/LICENSE"><img src="https://img.shields.io/badge/license-MIT-blue.svg" alt="MIT License"></a>
  <img src="https://img.shields.io/badge/python-3.10%2B-3776ab.svg" alt="Python 3.10+">
  <img src="https://img.shields.io/badge/runtime%20deps-0%20(stdlib)-34d399.svg" alt="Zero Runtime Dependencies">
</p>

---

## Why `rateloom`?

LLM API prices, context windows, and tool/vision/reasoning flags change frequently. `rateloom` turns public registry snapshots into:

- **Canonical validated datasets** in `data/models.json`, `data/models.csv`, and `data/models.db` (SQLite with `models` and append-on-change `price_history` tables).
- **Tiered Markdown catalog** (`CATALOG.md`) grouped into Free, Budget, Frontier & Reasoning, and Long-Context (`>= 200K`).
- **Offline-first CLI cost estimator & comparator** with zero mandatory third-party runtime dependencies.
- **Snapshot diff engine** detecting added/removed models, price changes with percentage deltas, context-window changes, and capability changes—skipping rewrites when nothing changed so automated daily commits stay noise-free.
- **Zero-CDN static dashboard** (`site/index.html`) with dark/light theme toggle, instant client-side search, provider/capability filters, sortable columns, and an inline monthly cost calculator.

> **Data Provenance Notice:** The bundled initial snapshot in `data/models.json` carries `source: "offline-sample-fixture"` because network access was unavailable during the offline build environment. It is strictly a clearly labeled synthetic fixture for local testing and verification—**not** live verified vendor pricing. Run `rateloom sync --build-site --write-catalog` on a networked machine (or let the scheduled GitHub Actions `Daily Sync` workflow run) to populate live pricing from OpenRouter's public unauthenticated API (`https://openrouter.ai/api/v1/models`).

---

## Installation

Requires Python 3.10+. Zero mandatory runtime dependencies.

```bash
git clone https://github.com/mohiuddin-khan-shiam/rateloom.git
cd rateloom
uv sync --extra dev
```

Or install directly with `pip`:

```bash
pip install .
```

---

## Quick Start

```bash
# Check installed version
rateloom --version

# Validate the local snapshot
rateloom validate --input data/models.json

# Filter and sort models offline
rateloom list --free
rateloom list --vision --tools --min-context 128000 --sort price
rateloom list --provider openai --format csv

# Estimate single-request, daily, and 30-day monthly cost
rateloom estimate --prompt 2000 --completion 500 --requests-per-day 1000 --top 5
rateloom estimate --prompt 10000 --completion 1000 --requests-per-day 500 --cache-hit-rate 0.5

# Compare specific model IDs side by side
rateloom compare openai/gpt-example anthropic/claude-example

# Diff two snapshots (terminal, JSON, or Markdown)
rateloom diff old_models.json new_models.json --format markdown

# Sync live pricing from OpenRouter (no API key required)
rateloom sync --out-dir data --build-site --write-catalog

# Offline sync from a local OpenRouter JSON dump or canonical snapshot
rateloom sync --from-file data/offline_sample_fixture.json --out-dir data --build-site --write-catalog

# Rebuild only the static dashboard
rateloom build-site --input data/models.json --out site/index.html
```

---

## Dataset Schema

Every record in `data/models.json`, `data/models.csv`, and `data/models.db` conforms to the canonical `ModelSpec` schema:

| Field | Type | Description |
| --- | --- | --- |
| `id` | `string` | Unique model identifier (e.g. `provider/model-name`) |
| `provider` | `string` | Normalized lowercase provider slug |
| `name` | `string` | Human-readable display name |
| `context_length` | `int` | Maximum context window in tokens (`> 0`) |
| `max_output_tokens` | `int \| null` | Maximum completion tokens if published |
| `prompt_price_per_m` | `float` | Input cost in USD per 1M tokens (`>= 0`) |
| `completion_price_per_m` | `float` | Output cost in USD per 1M tokens (`>= 0`) |
| `blended_price_per_m` | `float` | Derived 3:1 weighted average: `(3 * input + output) / 4` (CSV/SQLite) |
| `modality` | `string` | Input/output modality string (e.g. `text+image->text`) |
| `supports_tools` | `bool` | Tool / function calling support |
| `supports_vision` | `bool` | Image / vision input support |
| `supports_reasoning` | `bool` | Reasoning / thinking token parameter support |
| `supports_structured_output` | `bool` | Structured JSON output support |
| `is_free` | `bool` | `true` iff both input and output prices are `0.0` |
| `source` | `string` | Explicit provenance label (`openrouter-api`, `offline-sample-fixture`, etc.) |
| `updated_at` | `string` | ISO-8601 UTC timestamp |

In `data/models.db`, the `price_history` table appends a new row **only** when a model is first observed or its price, context window, or capability flags change.

### Cache Hit Rate Note

When `--cache-hit-rate` is greater than `0`, `rateloom` applies `--cache-discount` (default `0.5`, i.e., an illustrative 50% discount on the cached share of prompt tokens). Pass `--cache-discount` explicitly if you want to model a specific provider's cached-input discount.

---

## Development & Quality Gates

```bash
uv run pytest
uv run ruff check .
uv run ruff format --check .
uv run mypy src
uv run rateloom validate --input data/models.json
```

---

## License

MIT License &copy; 2026 S. M. Mohiuddin Khan Shiam. See [LICENSE](LICENSE).
