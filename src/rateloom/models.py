"""Canonical data models and validation for rateloom catalogs."""

from __future__ import annotations

import math
import re
from dataclasses import dataclass
from datetime import datetime, timezone
from typing import Any

SCHEMA_VERSION = "1.0.0"

_SLUG_RE = re.compile(r"[^a-z0-9]+")


class ValidationError(ValueError):
    """Raised when a model record or catalog fails validation."""


def normalize_provider_slug(provider: str) -> str:
    """Normalize a provider name or prefix into a lowercase hyphenated slug."""
    cleaned = _SLUG_RE.sub("-", provider.strip().lower()).strip("-")
    if not cleaned:
        raise ValidationError(f"Invalid empty provider slug derived from {provider!r}")
    return cleaned


def utc_now_iso() -> str:
    """Return the current UTC timestamp as an ISO-8601 string with second precision."""
    return datetime.now(timezone.utc).replace(microsecond=0).isoformat().replace("+00:00", "Z")


def round_price(value: float) -> float:
    """Round USD-per-1M-token prices cleanly to 6 decimal places without -0.0."""
    rounded = round(float(value), 6)
    return 0.0 if rounded == 0.0 else rounded


@dataclass(frozen=True, slots=True)
class ModelSpec:
    """Canonical representation of a single LLM API model entry."""

    id: str
    provider: str
    name: str
    context_length: int
    max_output_tokens: int | None
    prompt_price_per_m: float
    completion_price_per_m: float
    modality: str
    supports_tools: bool
    supports_vision: bool
    supports_reasoning: bool
    supports_structured_output: bool
    is_free: bool
    source: str
    updated_at: str

    def __post_init__(self) -> None:
        normalized_provider = normalize_provider_slug(self.provider)
        object.__setattr__(self, "provider", normalized_provider)
        object.__setattr__(self, "id", self.id.strip())
        object.__setattr__(self, "name", self.name.strip())
        object.__setattr__(self, "modality", self.modality.strip() or "text->text")
        object.__setattr__(self, "source", self.source.strip())
        object.__setattr__(self, "updated_at", self.updated_at.strip())
        object.__setattr__(self, "prompt_price_per_m", round_price(self.prompt_price_per_m))
        object.__setattr__(self, "completion_price_per_m", round_price(self.completion_price_per_m))
        self.validate()

    def validate(self) -> None:
        """Validate invariants on this model record."""
        if not self.id:
            raise ValidationError("Model id must be a non-empty string.")
        if not self.name:
            raise ValidationError(f"Model {self.id!r} must have a non-empty name.")
        if not self.source:
            raise ValidationError(f"Model {self.id!r} must specify a non-empty source.")
        if not self.updated_at:
            raise ValidationError(f"Model {self.id!r} must specify a non-empty updated_at.")
        if isinstance(self.context_length, bool) or self.context_length <= 0:
            raise ValidationError(
                f"Model {self.id!r} context_length must be a positive integer, "
                f"got {self.context_length!r}."
            )
        if self.max_output_tokens is not None and (
            isinstance(self.max_output_tokens, bool) or self.max_output_tokens <= 0
        ):
            raise ValidationError(
                f"Model {self.id!r} max_output_tokens must be a positive integer or None, "
                f"got {self.max_output_tokens!r}."
            )
        if not math.isfinite(self.prompt_price_per_m) or self.prompt_price_per_m < 0:
            raise ValidationError(
                f"Model {self.id!r} prompt_price_per_m must be finite and non-negative, "
                f"got {self.prompt_price_per_m!r}."
            )
        if not math.isfinite(self.completion_price_per_m) or self.completion_price_per_m < 0:
            raise ValidationError(
                f"Model {self.id!r} completion_price_per_m must be finite and non-negative, "
                f"got {self.completion_price_per_m!r}."
            )
        expected_free = self.prompt_price_per_m == 0.0 and self.completion_price_per_m == 0.0
        if self.is_free != expected_free:
            raise ValidationError(
                f"Model {self.id!r} has is_free={self.is_free} inconsistent with prices "
                f"(prompt={self.prompt_price_per_m}, completion={self.completion_price_per_m})."
            )

    @property
    def blended_price_per_m(self) -> float:
        """Weighted average price per 1M tokens assuming a 3:1 input:output ratio."""
        return round_price((3.0 * self.prompt_price_per_m + self.completion_price_per_m) / 4.0)

    def capabilities(self) -> tuple[str, ...]:
        """Return a sorted tuple of enabled capability tags."""
        tags: list[str] = []
        if self.supports_tools:
            tags.append("tools")
        if self.supports_vision:
            tags.append("vision")
        if self.supports_reasoning:
            tags.append("reasoning")
        if self.supports_structured_output:
            tags.append("structured_output")
        return tuple(tags)

    def to_dict(self) -> dict[str, Any]:
        """Serialize to a JSON-compatible dictionary."""
        return {
            "id": self.id,
            "provider": self.provider,
            "name": self.name,
            "context_length": self.context_length,
            "max_output_tokens": self.max_output_tokens,
            "prompt_price_per_m": self.prompt_price_per_m,
            "completion_price_per_m": self.completion_price_per_m,
            "modality": self.modality,
            "supports_tools": self.supports_tools,
            "supports_vision": self.supports_vision,
            "supports_reasoning": self.supports_reasoning,
            "supports_structured_output": self.supports_structured_output,
            "is_free": self.is_free,
            "source": self.source,
            "updated_at": self.updated_at,
        }

    @classmethod
    def from_dict(cls, data: dict[str, Any]) -> ModelSpec:
        """Deserialize and validate a ModelSpec from a canonical dictionary."""
        required_keys = (
            "id",
            "provider",
            "name",
            "context_length",
            "prompt_price_per_m",
            "completion_price_per_m",
            "source",
            "updated_at",
        )
        missing = [k for k in required_keys if k not in data]
        if missing:
            raise ValidationError(f"Missing required model fields: {', '.join(missing)}")

        try:
            prompt_price = float(data["prompt_price_per_m"])
            completion_price = float(data["completion_price_per_m"])
            context_length = int(data["context_length"])
            raw_max_out = data.get("max_output_tokens")
            max_output_tokens = int(raw_max_out) if raw_max_out is not None else None
        except (TypeError, ValueError) as exc:
            raise ValidationError(
                f"Invalid numeric field in model {data.get('id')!r}: {exc}"
            ) from exc

        is_free_raw = data.get("is_free")
        if is_free_raw is None:
            is_free = round_price(prompt_price) == 0.0 and round_price(completion_price) == 0.0
        else:
            is_free = bool(is_free_raw)

        return cls(
            id=str(data["id"]),
            provider=str(data["provider"]),
            name=str(data["name"]),
            context_length=context_length,
            max_output_tokens=max_output_tokens,
            prompt_price_per_m=prompt_price,
            completion_price_per_m=completion_price,
            modality=str(data.get("modality") or "text->text"),
            supports_tools=bool(data.get("supports_tools", False)),
            supports_vision=bool(data.get("supports_vision", False)),
            supports_reasoning=bool(data.get("supports_reasoning", False)),
            supports_structured_output=bool(data.get("supports_structured_output", False)),
            is_free=is_free,
            source=str(data["source"]),
            updated_at=str(data["updated_at"]),
        )


@dataclass(frozen=True, slots=True)
class Snapshot:
    """Versioned catalog snapshot with metadata and validated models."""

    schema_version: str
    generated_at: str
    source: str
    models: list[ModelSpec]

    def __post_init__(self) -> None:
        validate_catalog(self.models)

    def to_dict(self) -> dict[str, Any]:
        """Serialize snapshot to a canonical JSON-ready dict."""
        ordered = sorted(self.models, key=lambda m: (m.provider, m.id))
        return {
            "schema_version": self.schema_version,
            "generated_at": self.generated_at,
            "source": self.source,
            "model_count": len(ordered),
            "models": [m.to_dict() for m in ordered],
        }


def validate_catalog(models: list[ModelSpec]) -> None:
    """Validate every model and ensure there are no duplicate model IDs."""
    seen: set[str] = set()
    for model in models:
        model.validate()
        if model.id in seen:
            raise ValidationError(f"Duplicate model id detected: {model.id!r}")
        seen.add(model.id)
