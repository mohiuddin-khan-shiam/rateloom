"""Tests for the catalog diff engine."""

from __future__ import annotations

from rateloom.differ import diff_snapshots
from rateloom.models import ModelSpec
from tests.conftest import make_model


def test_identical_snapshots_report_no_changes(sample_models: list[ModelSpec]) -> None:
    diff = diff_snapshots(sample_models, list(sample_models))
    assert diff.has_changes is False
    assert diff.summary_counts() == {
        "added": 0,
        "removed": 0,
        "price_changes": 0,
        "context_changes": 0,
        "capability_changes": 0,
    }
    assert "No changes" in diff.to_terminal()
    assert "No pricing, context-window, or capability changes" in diff.to_markdown()


def test_diff_detects_all_change_types() -> None:
    old = [
        make_model("acme/keep", prompt_price_per_m=2.0, completion_price_per_m=10.0),
        make_model("acme/drop"),
        make_model("acme/free-to-paid", prompt_price_per_m=0.0, completion_price_per_m=0.0),
        make_model(
            "acme/grow",
            context_length=64_000,
            supports_tools=False,
            supports_vision=False,
            supports_reasoning=False,
        ),
    ]
    new = [
        make_model("acme/keep", prompt_price_per_m=1.0, completion_price_per_m=5.0),
        make_model("acme/new-model"),
        make_model("acme/free-to-paid", prompt_price_per_m=0.25, completion_price_per_m=1.0),
        make_model(
            "acme/grow",
            context_length=128_000,
            supports_tools=True,
            supports_vision=True,
            supports_reasoning=True,
        ),
    ]

    diff = diff_snapshots(old, new)
    assert diff.has_changes is True
    assert [m.id for m in diff.added] == ["acme/new-model"]
    assert [m.id for m in diff.removed] == ["acme/drop"]

    by_id = {c.model_id: c for c in diff.price_changes}
    assert by_id["acme/keep"].direction == "decrease"
    assert by_id["acme/keep"].prompt_pct == -50.0
    assert by_id["acme/keep"].completion_pct == -50.0
    assert by_id["acme/free-to-paid"].direction == "increase"
    assert by_id["acme/free-to-paid"].prompt_pct is None

    assert len(diff.context_changes) == 1
    assert diff.context_changes[0].delta == 64_000
    assert diff.context_changes[0].pct_change == 100.0

    assert len(diff.capability_changes) == 1
    assert diff.capability_changes[0].added == ("reasoning", "tools", "vision")

    md = diff.to_markdown()
    assert "### New Models" in md
    assert "### Removed / Deprecated Models" in md
    assert "### Price Changes" in md
    assert "new charge" in md
    assert diff.to_dict()["has_changes"] is True
