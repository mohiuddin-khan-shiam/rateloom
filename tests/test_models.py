"""Tests for canonical data models and validation."""

from __future__ import annotations

import pytest

from rateloom.models import (
    ModelSpec,
    Snapshot,
    ValidationError,
    normalize_provider_slug,
    validate_catalog,
)
from tests.conftest import make_model


def test_normalize_provider_slug() -> None:
    assert normalize_provider_slug("OpenAI") == "openai"
    assert normalize_provider_slug("  Meta Llama_3  ") == "meta-llama-3"
    assert normalize_provider_slug("x-ai") == "x-ai"
    with pytest.raises(ValidationError):
        normalize_provider_slug("!!!")


def test_model_validation_rejects_negative_prices() -> None:
    with pytest.raises(ValidationError, match="prompt_price_per_m"):
        make_model(prompt_price_per_m=-0.01)

    with pytest.raises(ValidationError, match="completion_price_per_m"):
        make_model(completion_price_per_m=-1.0)


def test_model_validation_rejects_nan_and_inf() -> None:
    with pytest.raises(ValidationError, match="finite"):
        make_model(prompt_price_per_m=float("nan"))

    with pytest.raises(ValidationError, match="finite"):
        make_model(completion_price_per_m=float("inf"))


def test_model_validation_rejects_non_positive_context() -> None:
    with pytest.raises(ValidationError, match="context_length"):
        make_model(context_length=0)

    with pytest.raises(ValidationError, match="context_length"):
        make_model(context_length=-1024)

    with pytest.raises(ValidationError, match="max_output_tokens"):
        make_model(max_output_tokens=0)


def test_model_validation_rejects_inconsistent_is_free() -> None:
    with pytest.raises(ValidationError, match="is_free"):
        ModelSpec(
            id="acme/bad",
            provider="acme",
            name="Bad",
            context_length=4096,
            max_output_tokens=None,
            prompt_price_per_m=1.0,
            completion_price_per_m=2.0,
            modality="text->text",
            supports_tools=False,
            supports_vision=False,
            supports_reasoning=False,
            supports_structured_output=False,
            is_free=True,
            source="test",
            updated_at="2026-12-27T00:00:00Z",
        )


def test_validate_catalog_rejects_duplicate_ids() -> None:
    m1 = make_model("acme/dup")
    m2 = make_model("acme/dup", name="Duplicate")
    with pytest.raises(ValidationError, match="Duplicate model id"):
        validate_catalog([m1, m2])


def test_blended_price_and_roundtrip() -> None:
    model = make_model(prompt_price_per_m=2.0, completion_price_per_m=10.0)
    assert model.blended_price_per_m == 4.0
    restored = ModelSpec.from_dict(model.to_dict())
    assert restored == model


def test_from_dict_missing_required_field() -> None:
    with pytest.raises(ValidationError, match="Missing required model fields"):
        ModelSpec.from_dict({"id": "acme/incomplete"})


def test_snapshot_sorts_deterministically(sample_models: list[ModelSpec]) -> None:
    snap = Snapshot(
        schema_version="1.0.0",
        generated_at="2026-12-27T00:00:00Z",
        source="test-fixture",
        models=list(reversed(sample_models)),
    )
    payload = snap.to_dict()
    ids = [row["id"] for row in payload["models"]]
    assert ids == ["acme/budget-flash", "beta/free-mini", "gamma/reasoner-pro"]
    assert payload["model_count"] == 3
