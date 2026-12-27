# Changelog

All notable changes to `rateloom` are documented in this file.

The format follows [Keep a Changelog](https://keepachangelog.com/en/1.1.0/), and this project adheres to [Semantic Versioning](https://semver.org/spec/v2.0.0.html).

## [0.1.0] - 2026-12-27

### Added

- Canonical `ModelSpec` and `Snapshot` data models with strict validation (`src/rateloom/models.py`).
- Live unauthenticated OpenRouter `/api/v1/models` fetcher and offline JSON transformer (`src/rateloom/fetcher.py`).
- JSON, CSV, SQLite (`models` + append-on-change `price_history`), and tiered `CATALOG.md` exporters (`src/rateloom/storage.py`).
- Structured catalog diff engine detecting new models, removed models, price changes with percentage deltas, context-window changes, and capability changes (`src/rateloom/differ.py`).
- Offline-first cost estimator, filter engine, and model comparator (`src/rateloom/estimator.py`).
- Zero-CDN static dark/light HTML dashboard generator with instant search, filters, sorting, and inline cost calculator (`src/rateloom/dashboard.py`).
- Full CLI covering `list`, `estimate`, `compare`, `diff`, `sync`, `build-site`, `validate`, and `--version` (`src/rateloom/cli.py`).
- Automated CI, daily no-op-safe sync workflow, and GitHub Pages deployment workflow.
- Full test suite covering validation, parsing, diffs, math, exporters, XSS escaping, mocked network fetch, and CLI execution.
