"""Exporters and snapshot persistence for JSON, CSV, SQLite, and Markdown catalogs."""

from __future__ import annotations

import csv
import json
import sqlite3
from pathlib import Path

from rateloom.models import SCHEMA_VERSION, ModelSpec, Snapshot, ValidationError, utc_now_iso

CSV_COLUMNS = (
    "id",
    "provider",
    "name",
    "context_length",
    "max_output_tokens",
    "prompt_price_per_m",
    "completion_price_per_m",
    "blended_price_per_m",
    "modality",
    "supports_tools",
    "supports_vision",
    "supports_reasoning",
    "supports_structured_output",
    "is_free",
    "source",
    "updated_at",
)

SQLITE_SCHEMA = """
CREATE TABLE IF NOT EXISTS models (
    id TEXT PRIMARY KEY,
    provider TEXT NOT NULL,
    name TEXT NOT NULL,
    context_length INTEGER NOT NULL CHECK (context_length > 0),
    max_output_tokens INTEGER CHECK (max_output_tokens IS NULL OR max_output_tokens > 0),
    prompt_price_per_m REAL NOT NULL CHECK (prompt_price_per_m >= 0),
    completion_price_per_m REAL NOT NULL CHECK (completion_price_per_m >= 0),
    blended_price_per_m REAL NOT NULL CHECK (blended_price_per_m >= 0),
    modality TEXT NOT NULL,
    supports_tools INTEGER NOT NULL CHECK (supports_tools IN (0, 1)),
    supports_vision INTEGER NOT NULL CHECK (supports_vision IN (0, 1)),
    supports_reasoning INTEGER NOT NULL CHECK (supports_reasoning IN (0, 1)),
    supports_structured_output INTEGER NOT NULL CHECK (supports_structured_output IN (0, 1)),
    is_free INTEGER NOT NULL CHECK (is_free IN (0, 1)),
    source TEXT NOT NULL,
    updated_at TEXT NOT NULL
);

CREATE TABLE IF NOT EXISTS price_history (
    history_id INTEGER PRIMARY KEY AUTOINCREMENT,
    model_id TEXT NOT NULL,
    recorded_at TEXT NOT NULL,
    prompt_price_per_m REAL NOT NULL CHECK (prompt_price_per_m >= 0),
    completion_price_per_m REAL NOT NULL CHECK (completion_price_per_m >= 0),
    context_length INTEGER NOT NULL CHECK (context_length > 0),
    supports_tools INTEGER NOT NULL CHECK (supports_tools IN (0, 1)),
    supports_vision INTEGER NOT NULL CHECK (supports_vision IN (0, 1)),
    supports_reasoning INTEGER NOT NULL CHECK (supports_reasoning IN (0, 1)),
    supports_structured_output INTEGER NOT NULL CHECK (supports_structured_output IN (0, 1)),
    source TEXT NOT NULL
);

CREATE INDEX IF NOT EXISTS idx_models_provider ON models (provider);
CREATE INDEX IF NOT EXISTS idx_models_free ON models (is_free);
CREATE INDEX IF NOT EXISTS idx_history_model_id ON price_history (model_id, recorded_at);
"""


def _sort_models(models: list[ModelSpec]) -> list[ModelSpec]:
    return sorted(models, key=lambda m: (m.provider, m.id))


def load_snapshot(path: Path) -> Snapshot:
    """Load and validate a canonical rateloom snapshot JSON file."""
    data = json.loads(path.read_text(encoding="utf-8"))
    if isinstance(data, list):
        models = [ModelSpec.from_dict(item) for item in data]
        return Snapshot(
            schema_version=SCHEMA_VERSION,
            generated_at=models[0].updated_at if models else utc_now_iso(),
            source=models[0].source if models else "unknown",
            models=models,
        )
    if not isinstance(data, dict) or not isinstance(data.get("models"), list):
        raise ValidationError(f"Snapshot file {path} must contain a JSON object with 'models'.")
    models = [ModelSpec.from_dict(item) for item in data["models"]]
    return Snapshot(
        schema_version=str(data.get("schema_version") or SCHEMA_VERSION),
        generated_at=str(data.get("generated_at") or utc_now_iso()),
        source=str(data.get("source") or "unknown"),
        models=models,
    )


def save_models_json(
    models: list[ModelSpec],
    path: Path,
    *,
    source: str = "openrouter-api",
    generated_at: str | None = None,
) -> Snapshot:
    """Write a canonical validated snapshot JSON file."""
    snapshot = Snapshot(
        schema_version=SCHEMA_VERSION,
        generated_at=generated_at or utc_now_iso(),
        source=source,
        models=_sort_models(models),
    )
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(
        json.dumps(snapshot.to_dict(), indent=2, ensure_ascii=False) + "\n", encoding="utf-8"
    )
    return snapshot


def save_models_csv(models: list[ModelSpec], path: Path) -> None:
    """Export validated models to a deterministic UTF-8 CSV file."""
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("w", encoding="utf-8", newline="") as handle:
        writer = csv.DictWriter(handle, fieldnames=CSV_COLUMNS)
        writer.writeheader()
        for model in _sort_models(models):
            row = model.to_dict()
            row["blended_price_per_m"] = model.blended_price_per_m
            writer.writerow(row)


def save_models_sqlite(
    models: list[ModelSpec],
    path: Path,
    *,
    recorded_at: str | None = None,
) -> int:
    """Persist models into SQLite (`models` + append-on-change `price_history`).

    Returns the number of new rows appended to ``price_history``.
    """
    timestamp = recorded_at or utc_now_iso()
    ordered = _sort_models(models)
    path.parent.mkdir(parents=True, exist_ok=True)

    history_added = 0
    conn = sqlite3.connect(str(path))
    try:
        conn.executescript(SQLITE_SCHEMA)
        existing_latest: dict[str, tuple[float, float, int, int, int, int, int]] = {}
        for row in conn.execute(
            """
            SELECT model_id, prompt_price_per_m, completion_price_per_m, context_length,
                   supports_tools, supports_vision, supports_reasoning, supports_structured_output
            FROM price_history
            WHERE history_id IN (
                SELECT MAX(history_id) FROM price_history GROUP BY model_id
            )
            """
        ):
            existing_latest[row[0]] = (
                float(row[1]),
                float(row[2]),
                int(row[3]),
                int(row[4]),
                int(row[5]),
                int(row[6]),
                int(row[7]),
            )

        with conn:
            conn.execute("DELETE FROM models")
            conn.executemany(
                """
                INSERT INTO models (
                    id, provider, name, context_length, max_output_tokens,
                    prompt_price_per_m, completion_price_per_m, blended_price_per_m,
                    modality, supports_tools, supports_vision, supports_reasoning,
                    supports_structured_output, is_free, source, updated_at
                ) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
                """,
                [
                    (
                        m.id,
                        m.provider,
                        m.name,
                        m.context_length,
                        m.max_output_tokens,
                        m.prompt_price_per_m,
                        m.completion_price_per_m,
                        m.blended_price_per_m,
                        m.modality,
                        int(m.supports_tools),
                        int(m.supports_vision),
                        int(m.supports_reasoning),
                        int(m.supports_structured_output),
                        int(m.is_free),
                        m.source,
                        m.updated_at,
                    )
                    for m in ordered
                ],
            )

            history_rows: list[tuple[object, ...]] = []
            for m in ordered:
                signature = (
                    m.prompt_price_per_m,
                    m.completion_price_per_m,
                    m.context_length,
                    int(m.supports_tools),
                    int(m.supports_vision),
                    int(m.supports_reasoning),
                    int(m.supports_structured_output),
                )
                if existing_latest.get(m.id) != signature:
                    history_rows.append(
                        (
                            m.id,
                            timestamp,
                            m.prompt_price_per_m,
                            m.completion_price_per_m,
                            m.context_length,
                            int(m.supports_tools),
                            int(m.supports_vision),
                            int(m.supports_reasoning),
                            int(m.supports_structured_output),
                            m.source,
                        )
                    )

            if history_rows:
                conn.executemany(
                    """
                    INSERT INTO price_history (
                        model_id, recorded_at, prompt_price_per_m, completion_price_per_m,
                        context_length, supports_tools, supports_vision, supports_reasoning,
                        supports_structured_output, source
                    ) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
                    """,
                    history_rows,
                )
                history_added = len(history_rows)
    finally:
        conn.close()

    return history_added


def _format_price(value: float) -> str:
    if value == 0.0:
        return "Free"
    if value < 0.01:
        return f"${value:.5f}"
    if value < 1.0:
        return f"${value:.4f}".rstrip("0").rstrip(".")
    return f"${value:.2f}"


def _format_context(tokens: int) -> str:
    if tokens >= 1_000_000:
        val = tokens / 1_000_000
        return f"{val:.1f}M".replace(".0M", "M")
    if tokens >= 1_000:
        val = tokens / 1_000
        return f"{val:.0f}K" if val.is_integer() else f"{val:.1f}K"
    return str(tokens)


def _format_caps(model: ModelSpec) -> str:
    labels: list[str] = []
    if model.supports_tools:
        labels.append("Tools")
    if model.supports_vision:
        labels.append("Vision")
    if model.supports_reasoning:
        labels.append("Reasoning")
    if model.supports_structured_output:
        labels.append("JSON")
    return ", ".join(labels) if labels else "-"


def _escape_md(text: str) -> str:
    return text.replace("|", "\\|").replace("\n", " ").strip()


def _markdown_table(models: list[ModelSpec]) -> list[str]:
    if not models:
        return ["_No models in this tier._", ""]
    lines = [
        "| Model ID | Provider | Context | Input $/1M | Output $/1M | Capabilities |",
        "| --- | --- | ---: | ---: | ---: | --- |",
    ]
    for m in models:
        lines.append(
            f"| `{_escape_md(m.id)}` | `{_escape_md(m.provider)}` | "
            f"{_format_context(m.context_length)} | {_format_price(m.prompt_price_per_m)} | "
            f"{_format_price(m.completion_price_per_m)} | {_format_caps(m)} |"
        )
    lines.append("")
    return lines


def generate_catalog_markdown(
    models: list[ModelSpec],
    *,
    generated_at: str,
    source: str,
) -> str:
    """Render CATALOG.md grouped by Free, Budget, Frontier/Reasoning, and Long-Context tiers."""
    ordered = _sort_models(models)
    providers = sorted({m.provider for m in ordered})

    free_tier = sorted(
        [m for m in ordered if m.is_free],
        key=lambda m: (-m.context_length, m.id),
    )
    budget_tier = sorted(
        [m for m in ordered if not m.is_free and m.blended_price_per_m <= 1.0],
        key=lambda m: (m.blended_price_per_m, -m.context_length, m.id),
    )
    frontier_tier = sorted(
        [
            m
            for m in ordered
            if not m.is_free and (m.supports_reasoning or m.blended_price_per_m > 1.0)
        ],
        key=lambda m: (-m.blended_price_per_m, m.id),
    )
    long_context_tier = sorted(
        [m for m in ordered if m.context_length >= 200_000],
        key=lambda m: (-m.context_length, m.blended_price_per_m, m.id),
    )

    lines: list[str] = [
        "# rateloom Model Catalog",
        "",
        f"> **Snapshot updated:** `{generated_at}`  ",
        f"> **Data source:** `{source}`  ",
        f"> **Models tracked:** {len(ordered)} across {len(providers)} providers  ",
        "",
    ]

    if "offline-sample-fixture" in source:
        lines.extend(
            [
                "> **Notice:** This catalog was built from an **offline sample fixture** "
                "(`offline-sample-fixture`) for deterministic offline verification and does not "
                "represent live verified vendor pricing. Run `rateloom sync --build-site "
                "--write-catalog` with network access to pull live OpenRouter pricing.",
                "",
            ]
        )

    lines.extend(
        [
            "Prices are normalized to **USD per 1,000,000 tokens**. Blended price assumes a "
            "3:1 input-to-output token ratio (`(3 * input + output) / 4`). A model may appear "
            "in both a price/capability tier and **Long-Context (>= 200K)**.",
            "",
            "## Summary",
            "",
            "| Tier | Count | Criteria |",
            "| --- | ---: | --- |",
            f"| Free | {len(free_tier)} | `$0` input and `$0` output |",
            f"| Budget | {len(budget_tier)} | Non-free with blended price <= `$1.00/1M` |",
            f"| Frontier & Reasoning | {len(frontier_tier)} | "
            "Non-free reasoning-capable or blended > `$1.00/1M` |",
            f"| Long-Context | {len(long_context_tier)} | Context window >= `200K` tokens |",
            "",
            "## Free Tier",
            "",
        ]
    )
    lines.extend(_markdown_table(free_tier))

    lines.extend(["## Budget Tier (Blended <= $1.00/1M)", ""])
    lines.extend(_markdown_table(budget_tier))

    lines.extend(["## Frontier & Reasoning Tier", ""])
    lines.extend(_markdown_table(frontier_tier))

    lines.extend(["## Long-Context Tier (>= 200K Tokens)", ""])
    lines.extend(_markdown_table(long_context_tier))

    lines.extend(
        [
            "---",
            "",
            "Generated automatically by `rateloom`. Machine-readable datasets are available at "
            "`data/models.json`, `data/models.csv`, and `data/models.db`.",
            "",
        ]
    )
    return "\n".join(lines)


def write_catalog_markdown(
    models: list[ModelSpec],
    path: Path,
    *,
    generated_at: str,
    source: str,
) -> None:
    """Write CATALOG.md to disk."""
    path.parent.mkdir(parents=True, exist_ok=True)
    content = generate_catalog_markdown(models, generated_at=generated_at, source=source)
    path.write_text(content, encoding="utf-8")
