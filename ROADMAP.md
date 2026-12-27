# Roadmap

Planned improvements after `v0.1.0`:

## v0.2.0 — History & Multi-Source Normalization
- CLI `history <model-id>` command querying `price_history` in `data/models.db`.
- Optional secondary adapters (e.g., LiteLLM community JSON price table or direct vendor pricing snapshots) with explicit per-record `source` provenance.
- Per-provider price trend summaries in `CATALOG.md` and the static dashboard.

## v0.3.0 — Budget & Alerting Utilities
- `rateloom budget --monthly-usd N` recommender returning the highest-context or capability-matched models within a monthly spend ceiling.
- Exportable GitHub Release / RSS / JSON feed of daily catalog diffs.
- Historical sparklines rendered purely in inline SVG inside the static dashboard.
