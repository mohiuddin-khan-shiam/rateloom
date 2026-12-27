# Final Verification Report — `rateloom` v0.1.0

**Date:** 2026-12-27  
**Repository target:** `https://github.com/mohiuddin-khan-shiam/rateloom`  
**Local path:** `d:\Projects\Github\rateloom`  
**License:** MIT (`2026 S. M. Mohiuddin Khan Shiam`)

## 1. Architecture & Deliverables

- **Build system:** `hatchling>=1.24.0` with `src/rateloom/` layout, PEP 561 `py.typed`, Python `>=3.10`.
- **Runtime dependencies:** **0** (pure Python standard library).
- **Dev extras:** `pytest>=8.0.0`, `ruff>=0.4.0`, `mypy>=1.10.0`.
- **Core modules:**
  - `src/rateloom/models.py` — `ModelSpec`, `Snapshot`, `ValidationError`, `normalize_provider_slug`, `validate_catalog`
  - `src/rateloom/fetcher.py` — live OpenRouter `/api/v1/models` fetcher (Decimal precision, `-1` dynamic router sentinel skipping) + offline JSON loader
  - `src/rateloom/storage.py` — deterministic JSON, CSV, SQLite (`models` + append-on-change `price_history`), and tiered `CATALOG.md` exporters
  - `src/rateloom/differ.py` — snapshot diff engine (new, removed, price +/- % delta, context window, capabilities) with `has_changes=False` no-op safety
  - `src/rateloom/estimator.py` — single-request, daily, 30-day monthly estimator with optional cache hit-rate & discount, filtering, and side-by-side comparison
  - `src/rateloom/dashboard.py` — zero-CDN static dark/light HTML dashboard with XSS-safe JSON/HTML escaping, live filters, sorting, and inline monthly cost calculator
  - `src/rateloom/cli.py` — `list`, `estimate`, `compare`, `diff`, `sync`, `build-site`, `validate`, `--version`
- **Generated outputs:** `data/models.json`, `data/models.csv`, `data/models.db`, `CATALOG.md`, `site/index.html`.
- **Repository & CI files:** `PROJECT_IDENTITY.md`, `README.md`, `FINAL_REPORT.md`, `LICENSE`, `.gitignore`, `.editorconfig`, `CONTRIBUTING.md`, `CODE_OF_CONDUCT.md`, `SECURITY.md`, `CHANGELOG.md`, `ROADMAP.md`, `CITATION.cff`, `assets/logo.svg`, `.github/ISSUE_TEMPLATE/{bug_report.yml,feature_request.yml,config.yml}`, `.github/PULL_REQUEST_TEMPLATE.md`, `.github/dependabot.yml`, `.github/workflows/{ci.yml,daily-sync.yml,pages.yml}`.

## 2. Data Provenance Disclosure (Live Sync vs Offline Fixture)

- **PyPI network sync:** Initial `uv sync --extra dev` hit HTTP 403 inside the sandboxed environment; retry outside sandbox timed out awaiting approval. Installed cleanly using `uv sync --offline --extra dev --link-mode=copy` from cached wheels (`pytest==9.2.0`, `ruff==0.17.5`, `mypy==2.4.1`).
- **Live OpenRouter sync:** Running `rateloom sync --build-site --write-catalog` inside the sandbox returned `Error: HTTP error 403 fetching https://openrouter.ai/api/v1/models: Forbidden`.
- **Initial snapshot used:** Populated from the clearly labeled synthetic fixture `data/offline_sample_fixture.json` (`source: "offline-sample-fixture"`, 8 models across 7 providers, 2 free). Both `CATALOG.md` and `site/index.html` display explicit offline-fixture notices, and `README.md` documents how to pull live OpenRouter pricing with `rateloom sync --build-site --write-catalog` on a networked host or via `.github/workflows/daily-sync.yml` (`cron: "19 4 * * *"`).

## 3. Quality Gate Results (Executed Verbatim)

| Check | Command | Result |
| --- | --- | --- |
| Lint | `uv run --offline ruff check .` | `All checks passed!` |
| Format | `uv run --offline ruff format --check .` | `27 files already formatted` |
| Type Check | `uv run --offline mypy src` (`strict = true`) | `Success: no issues found in 9 source files` |
| Tests | `uv run --offline pytest -v` | `27 passed in 0.58s` |
| Validate | `uv run --offline rateloom validate --input data/models.json` | `VALID: data/models.json contains 8 models across 7 providers (2 free), source='offline-sample-fixture'.` |
| Version | `uv run --offline rateloom --version` | `rateloom 0.1.0` |

## 4. CLI Verification Summary

- `rateloom sync --from-file data/offline_sample_fixture.json --source-label offline-sample-fixture --out-dir data --build-site --site-out site/index.html --write-catalog --catalog-out CATALOG.md`  
  → `Synced 8 models from 'offline-sample-fixture' -> data\models.json, data\models.csv, data\models.db (8 history row(s) recorded).`
- Re-running `rateloom sync` with identical input  
  → `No catalog changes detected (8 models). Skipping data rewrite.` (preserves timestamp and prevents empty CI commits).
- `rateloom diff data/models.json data/offline_sample_fixture.json`  
  → `No changes detected between snapshots.`
- `rateloom compare openai/sample-mini anthropic/sample-frontier-sonnet openai/sample-reasoning-pro`  
  → Verified exact per-request cost formatting after fixing `_fmt_usd` precision for values `< $1.00`:

```text
MODEL ID                          PROVIDER   CTX   IN $/1M  OUT $/1M  BLENDED  CAPS                                      COST/REQ
--------------------------------  ---------  ----  -------  --------  -------  ----------------------------------------  --------
openai/sample-mini                openai     128K  $0.15    $0.60     $0.2625  tools,vision,structured_output            $0.00045
anthropic/sample-frontier-sonnet  anthropic  200K  $3.00    $15.00    $6.00    tools,vision,reasoning,structured_output  $0.0105
openai/sample-reasoning-pro       openai     200K  $15.00   $60.00    $26.25   tools,vision,reasoning,structured_output  $0.0450

Per-request estimate uses 1,000 prompt + 500 completion tokens.
```

- `rateloom estimate --prompt 2000 --completion 500 --requests-per-day 1000 --top 4`  
  → Ranked free models at `$0.00/mo`, `google/sample-flash-long` at `$12.00/mo`, and `openai/sample-mini` at `$18.00/mo` (30-day basis).
- `rateloom list --sort price`  
  → Listed all 8 models sorted by blended price ascending.

## 5. Known Limitations & Next Steps

1. Live OpenRouter API fetch could not run inside the offline sandbox; run `rateloom sync --build-site --write-catalog` with outbound HTTPS access (or enable GitHub Actions `Daily Sync`) to replace `offline-sample-fixture` with live pricing.
2. GitHub remote push was intentionally skipped per instructions.
