"""Tests for cost estimation math, filtering, and model comparison."""

from __future__ import annotations

import pytest

from rateloom.estimator import compare_models, estimate_many, estimate_model_cost, filter_models
from rateloom.models import ModelSpec
from tests.conftest import make_model


def test_estimate_model_cost_math() -> None:
    model = make_model(prompt_price_per_m=2.0, completion_price_per_m=10.0)
    est = estimate_model_cost(
        model,
        prompt_tokens=10_000,
        completion_tokens=2_000,
        requests_per_day=100,
    )
    # Prompt: 0.01M * $2 = $0.02; Completion: 0.002M * $10 = $0.02; Total = $0.04/req
    assert est.prompt_cost_per_request == pytest.approx(0.02)
    assert est.completion_cost_per_request == pytest.approx(0.02)
    assert est.cost_per_request == pytest.approx(0.04)
    assert est.daily_cost == pytest.approx(4.0)
    assert est.monthly_cost == pytest.approx(120.0)


def test_estimate_model_cost_with_cache_discount() -> None:
    model = make_model(prompt_price_per_m=4.0, completion_price_per_m=0.0)
    est = estimate_model_cost(
        model,
        prompt_tokens=1_000_000,
        completion_tokens=0,
        requests_per_day=1,
        cache_hit_rate=0.5,
        cache_discount=0.5,
    )
    # Effective prompt factor = 1 - 0.25 = 0.75 -> $3.00
    assert est.cost_per_request == pytest.approx(3.0)
    assert est.monthly_cost == pytest.approx(90.0)


def test_estimate_validation_errors() -> None:
    model = make_model()
    with pytest.raises(ValueError, match="prompt_tokens"):
        estimate_model_cost(model, -1, 10)
    with pytest.raises(ValueError, match="cache_hit_rate"):
        estimate_model_cost(model, 100, 10, cache_hit_rate=1.5)
    with pytest.raises(ValueError, match="cache_discount"):
        estimate_model_cost(model, 100, 10, cache_discount=-0.1)


def test_filter_models_and_estimate_many(sample_models: list[ModelSpec]) -> None:
    assert [m.id for m in filter_models(sample_models, free_only=True)] == ["beta/free-mini"]
    assert [m.id for m in filter_models(sample_models, provider="ACME")] == ["acme/budget-flash"]
    assert [m.id for m in filter_models(sample_models, min_context=200_000, vision=True)] == [
        "acme/budget-flash",
        "gamma/reasoner-pro",
    ]
    assert [m.id for m in filter_models(sample_models, reasoning=True)] == ["gamma/reasoner-pro"]
    assert [m.id for m in filter_models(sample_models, query="flash")] == ["acme/budget-flash"]

    estimates, missing = estimate_many(sample_models, 1000, 500, top=2)
    assert missing == []
    assert [e.model.id for e in estimates] == ["beta/free-mini", "acme/budget-flash"]

    cmp_res, cmp_missing = compare_models(sample_models, ["gamma/reasoner-pro", "missing/id"])
    assert [e.model.id for e in cmp_res] == ["gamma/reasoner-pro"]
    assert cmp_missing == ["missing/id"]
