"""Shared synthetic test fixtures for rateloom."""

from __future__ import annotations

import pytest

from rateloom.models import ModelSpec


def make_model(
    model_id: str = "acme/alpha-1",
    *,
    provider: str = "acme",
    name: str = "Acme Alpha 1",
    context_length: int = 128_000,
    max_output_tokens: int | None = 8_192,
    prompt_price_per_m: float = 0.50,
    completion_price_per_m: float = 1.50,
    modality: str = "text->text",
    supports_tools: bool = True,
    supports_vision: bool = False,
    supports_reasoning: bool = False,
    supports_structured_output: bool = True,
    source: str = "test-fixture",
    updated_at: str = "2026-12-27T00:00:00Z",
) -> ModelSpec:
    is_free = prompt_price_per_m == 0.0 and completion_price_per_m == 0.0
    return ModelSpec(
        id=model_id,
        provider=provider,
        name=name,
        context_length=context_length,
        max_output_tokens=max_output_tokens,
        prompt_price_per_m=prompt_price_per_m,
        completion_price_per_m=completion_price_per_m,
        modality=modality,
        supports_tools=supports_tools,
        supports_vision=supports_vision,
        supports_reasoning=supports_reasoning,
        supports_structured_output=supports_structured_output,
        is_free=is_free,
        source=source,
        updated_at=updated_at,
    )


@pytest.fixture()
def sample_models() -> list[ModelSpec]:
    """Return a deterministic list of synthetic models covering all tiers."""
    return [
        make_model(
            "beta/free-mini",
            provider="beta",
            name="Beta Free Mini",
            context_length=32_000,
            prompt_price_per_m=0.0,
            completion_price_per_m=0.0,
            supports_tools=False,
            supports_structured_output=False,
        ),
        make_model(
            "acme/budget-flash",
            provider="acme",
            name="Acme Budget Flash",
            context_length=256_000,
            prompt_price_per_m=0.10,
            completion_price_per_m=0.40,
            supports_tools=True,
            supports_vision=True,
            supports_reasoning=False,
            supports_structured_output=True,
            modality="text+image->text",
        ),
        make_model(
            "gamma/reasoner-pro",
            provider="gamma",
            name="Gamma Reasoner Pro",
            context_length=200_000,
            prompt_price_per_m=3.00,
            completion_price_per_m=15.00,
            supports_tools=True,
            supports_vision=True,
            supports_reasoning=True,
            supports_structured_output=True,
            modality="text+image->text",
        ),
    ]
