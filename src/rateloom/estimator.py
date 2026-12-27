"""Offline-first LLM API cost estimator, filter engine, and model comparator."""

from __future__ import annotations

from dataclasses import dataclass
from typing import Any

from rateloom.models import ModelSpec, normalize_provider_slug

DEFAULT_CACHE_DISCOUNT = 0.5
DAYS_PER_MONTH = 30.0
TOKENS_PER_MILLION = 1_000_000.0


@dataclass(frozen=True, slots=True)
class CostEstimate:
    """Computed request, daily, and 30-day monthly cost breakdown for a model."""

    model: ModelSpec
    prompt_tokens: int
    completion_tokens: int
    requests_per_day: float
    cache_hit_rate: float
    cache_discount: float
    prompt_cost_per_request: float
    completion_cost_per_request: float
    cost_per_request: float
    daily_cost: float
    monthly_cost: float

    def to_dict(self) -> dict[str, Any]:
        return {
            "id": self.model.id,
            "provider": self.model.provider,
            "name": self.model.name,
            "context_length": self.model.context_length,
            "prompt_price_per_m": self.model.prompt_price_per_m,
            "completion_price_per_m": self.model.completion_price_per_m,
            "prompt_tokens": self.prompt_tokens,
            "completion_tokens": self.completion_tokens,
            "requests_per_day": self.requests_per_day,
            "cache_hit_rate": self.cache_hit_rate,
            "cache_discount": self.cache_discount,
            "prompt_cost_per_request_usd": self.prompt_cost_per_request,
            "completion_cost_per_request_usd": self.completion_cost_per_request,
            "cost_per_request_usd": self.cost_per_request,
            "daily_cost_usd": self.daily_cost,
            "monthly_cost_usd": self.monthly_cost,
            "is_free": self.model.is_free,
        }


def filter_models(
    models: list[ModelSpec],
    *,
    provider: str | None = None,
    min_context: int | None = None,
    free_only: bool = False,
    tools: bool = False,
    vision: bool = False,
    reasoning: bool = False,
    structured_output: bool = False,
    query: str | None = None,
) -> list[ModelSpec]:
    """Filter models according to provider, context length, price tier, and capabilities."""
    provider_slug = normalize_provider_slug(provider) if provider else None
    needle = query.strip().lower() if query else None

    result: list[ModelSpec] = []
    for model in models:
        if provider_slug and model.provider != provider_slug:
            continue
        if min_context is not None and model.context_length < min_context:
            continue
        if free_only and not model.is_free:
            continue
        if tools and not model.supports_tools:
            continue
        if vision and not model.supports_vision:
            continue
        if reasoning and not model.supports_reasoning:
            continue
        if structured_output and not model.supports_structured_output:
            continue
        if needle and needle not in model.id.lower() and needle not in model.name.lower():
            continue
        result.append(model)
    return result


def estimate_model_cost(
    model: ModelSpec,
    prompt_tokens: int,
    completion_tokens: int,
    *,
    requests_per_day: float = 1.0,
    cache_hit_rate: float = 0.0,
    cache_discount: float = DEFAULT_CACHE_DISCOUNT,
) -> CostEstimate:
    """Compute single-request, daily, and 30-day monthly USD cost for a single model.

    When ``cache_hit_rate > 0``, ``cache_discount`` specifies the fractional discount
    applied to the cached share of prompt tokens (default 0.5 = 50% off prompt rate).
    """
    if prompt_tokens < 0:
        raise ValueError(f"prompt_tokens must be non-negative, got {prompt_tokens}")
    if completion_tokens < 0:
        raise ValueError(f"completion_tokens must be non-negative, got {completion_tokens}")
    if requests_per_day < 0:
        raise ValueError(f"requests_per_day must be non-negative, got {requests_per_day}")
    if not (0.0 <= cache_hit_rate <= 1.0):
        raise ValueError(f"cache_hit_rate must be between 0.0 and 1.0, got {cache_hit_rate}")
    if not (0.0 <= cache_discount <= 1.0):
        raise ValueError(f"cache_discount must be between 0.0 and 1.0, got {cache_discount}")

    effective_prompt_factor = 1.0 - (cache_hit_rate * cache_discount)
    prompt_cost = (
        (prompt_tokens / TOKENS_PER_MILLION) * model.prompt_price_per_m * effective_prompt_factor
    )
    completion_cost = (completion_tokens / TOKENS_PER_MILLION) * model.completion_price_per_m
    total_per_req = prompt_cost + completion_cost
    daily = total_per_req * requests_per_day
    monthly = daily * DAYS_PER_MONTH

    return CostEstimate(
        model=model,
        prompt_tokens=prompt_tokens,
        completion_tokens=completion_tokens,
        requests_per_day=requests_per_day,
        cache_hit_rate=cache_hit_rate,
        cache_discount=cache_discount,
        prompt_cost_per_request=round(prompt_cost, 8),
        completion_cost_per_request=round(completion_cost, 8),
        cost_per_request=round(total_per_req, 8),
        daily_cost=round(daily, 6),
        monthly_cost=round(monthly, 4),
    )


def estimate_many(
    models: list[ModelSpec],
    prompt_tokens: int,
    completion_tokens: int,
    *,
    requests_per_day: float = 1.0,
    cache_hit_rate: float = 0.0,
    cache_discount: float = DEFAULT_CACHE_DISCOUNT,
    model_ids: list[str] | None = None,
    top: int | None = None,
) -> tuple[list[CostEstimate], list[str]]:
    """Estimate and rank models by request cost.

    Returns ``(estimates, missing_ids)``.
    """
    missing: list[str] = []
    if model_ids:
        by_id = {m.id: m for m in models}
        selected: list[ModelSpec] = []
        for mid in model_ids:
            cleaned = mid.strip()
            if cleaned in by_id:
                selected.append(by_id[cleaned])
            else:
                missing.append(cleaned)
    else:
        selected = list(models)

    estimates = [
        estimate_model_cost(
            m,
            prompt_tokens,
            completion_tokens,
            requests_per_day=requests_per_day,
            cache_hit_rate=cache_hit_rate,
            cache_discount=cache_discount,
        )
        for m in selected
    ]
    estimates.sort(key=lambda e: (e.cost_per_request, -e.model.context_length, e.model.id))
    if top is not None and top >= 0:
        estimates = estimates[:top]
    return estimates, missing


def compare_models(
    models: list[ModelSpec],
    model_ids: list[str],
    *,
    prompt_tokens: int = 1000,
    completion_tokens: int = 500,
) -> tuple[list[CostEstimate], list[str]]:
    """Look up specific models by ID and compute side-by-side comparison estimates."""
    return estimate_many(
        models,
        prompt_tokens,
        completion_tokens,
        requests_per_day=1000.0,
        model_ids=model_ids,
    )
