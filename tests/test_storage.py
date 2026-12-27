"""Tests for JSON, CSV, SQLite, and Markdown catalog exporters."""

from __future__ import annotations

import csv
import sqlite3
from pathlib import Path

from rateloom.models import ModelSpec
from rateloom.storage import (
    CSV_COLUMNS,
    generate_catalog_markdown,
    load_snapshot,
    save_models_csv,
    save_models_json,
    save_models_sqlite,
)
from tests.conftest import make_model


def test_json_and_csv_roundtrip(tmp_path: Path, sample_models: list[ModelSpec]) -> None:
    json_path = tmp_path / "models.json"
    csv_path = tmp_path / "models.csv"

    save_models_json(
        sample_models,
        json_path,
        source="test-fixture",
        generated_at="2026-12-27T00:00:00Z",
    )
    loaded = load_snapshot(json_path)
    assert len(loaded.models) == 3
    assert loaded.source == "test-fixture"

    save_models_csv(sample_models, csv_path)
    with csv_path.open("r", encoding="utf-8", newline="") as handle:
        reader = csv.DictReader(handle)
        assert tuple(reader.fieldnames or ()) == CSV_COLUMNS
        rows = list(reader)
    assert len(rows) == 3
    assert [r["id"] for r in rows] == [
        "acme/budget-flash",
        "beta/free-mini",
        "gamma/reasoner-pro",
    ]


def test_sqlite_append_only_history(tmp_path: Path, sample_models: list[ModelSpec]) -> None:
    db_path = tmp_path / "models.db"
    first_added = save_models_sqlite(sample_models, db_path, recorded_at="2026-12-27T00:00:00Z")
    assert first_added == 3

    # Identical sync must not append duplicate history rows.
    second_added = save_models_sqlite(sample_models, db_path, recorded_at="2026-12-28T00:00:00Z")
    assert second_added == 0

    # Price change on one model must append exactly one history row.
    updated = [
        make_model(
            "acme/budget-flash",
            provider="acme",
            name="Acme Budget Flash",
            context_length=256_000,
            prompt_price_per_m=0.05,
            completion_price_per_m=0.20,
            supports_vision=True,
            modality="text+image->text",
        ),
        sample_models[0],
        sample_models[2],
    ]
    third_added = save_models_sqlite(updated, db_path, recorded_at="2026-12-29T00:00:00Z")
    assert third_added == 1

    conn = sqlite3.connect(str(db_path))
    try:
        model_count = conn.execute("SELECT COUNT(*) FROM models").fetchone()[0]
        hist_count = conn.execute("SELECT COUNT(*) FROM price_history").fetchone()[0]
    finally:
        conn.close()

    assert model_count == 3
    assert hist_count == 4


def test_catalog_markdown_tiers_and_fixture_notice(sample_models: list[ModelSpec]) -> None:
    md = generate_catalog_markdown(
        sample_models,
        generated_at="2026-12-27T00:00:00Z",
        source="offline-sample-fixture",
    )
    assert "offline sample fixture" in md.lower()
    assert "## Free Tier" in md
    assert "## Budget Tier" in md
    assert "## Frontier & Reasoning Tier" in md
    assert "## Long-Context Tier" in md
    assert "`beta/free-mini`" in md
    assert "`acme/budget-flash`" in md
    assert "`gamma/reasoner-pro`" in md
