# Project Identity — `rateloom`

- **Name:** `rateloom`
- **Repository:** `https://github.com/mohiuddin-khan-shiam/rateloom`
- **Author:** S. M. Mohiuddin Khan Shiam
- **License:** MIT (`2026 S. M. Mohiuddin Khan Shiam`)
- **Version:** `0.1.0`
- **Tagline:** Living LLM API pricing, context-window, and capability diff tracker with an offline-first CLI cost estimator, SQLite/CSV/JSON datasets, and static dashboard.

## Design Principles

1. **Zero Mandatory Runtime Dependencies:** Pure Python 3.10+ standard library only (`urllib.request`, `json`, `csv`, `sqlite3`, `dataclasses`, `argparse`, `datetime`, `pathlib`, `html`, `re`, `decimal`, `statistics`).
2. **Offline-First & Reproducible:** Every CLI analysis command (`list`, `estimate`, `compare`, `diff`, `build-site`, `validate`) operates locally on `data/models.json` without API keys or network calls.
3. **Verifiable Data Provenance:** Every snapshot carries an explicit `source` and `generated_at` timestamp. Live fetches pull from OpenRouter's public unauthenticated `/api/v1/models` endpoint. Offline sample fixtures are always labeled `offline-sample-fixture` and never presented as live vendor pricing.
4. **No Empty Commits:** Scheduled sync automation preserves the existing timestamp when the catalog diff reports `has_changes=False` and commits only when model pricing, context windows, or capabilities actually change.
5. **Strict Quality Gates:** `pytest`, `ruff check`, `ruff format --check`, `mypy --strict`, and `rateloom validate` all run in CI.
