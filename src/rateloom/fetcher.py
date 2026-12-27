"""Live OpenRouter registry fetcher and offline payload transformer."""

from __future__ import annotations

import json
import urllib.error
import urllib.request
from decimal import Decimal, InvalidOperation
from pathlib import Path
from typing import Any

from rateloom import __version__
from rateloom.models import (
    ModelSpec,
    ValidationError,
    normalize_provider_slug,
    round_price,
    utc_now_iso,
)

DEFAULT_OPENROUTER_URL = "https://openrouter.ai/api/v1/models"
DEFAULT_SOURCE_NAME = "openrouter-api"
DEFAULT_USER_AGENT = f"rateloom/{__version__} (+https://github.com/mohiuddin-khan-shiam/rateloom)"
DEFAULT_TIMEOUT_SECONDS = 30.0

_MILLION = Decimal("1000000")
_REASONING_PARAMS = frozenset({"reasoning", "include_reasoning", "reasoning_effort"})
_STRUCTURED_PARAMS = frozenset({"structured_outputs", "response_format"})
_TOOL_PARAMS = frozenset({"tools", "tool_choice"})


class FetchError(RuntimeError):
    """Raised when fetching or decoding a remote model registry fails."""


def _parse_price_per_million(raw: Any) -> float | None:
    """Convert a per-token price string/number to USD per 1M tokens.

    Returns None when the upstream value is missing or negative (e.g. dynamic
    routing pseudo-models such as ``openrouter/auto`` that publish ``-1``).
    """
    if raw is None or raw == "":
        return 0.0
    try:
        per_token = Decimal(str(raw).strip())
    except (InvalidOperation, ValueError) as exc:
        raise ValidationError(f"Unparseable price value: {raw!r}") from exc
    if not per_token.is_finite():
        raise ValidationError(f"Non-finite price value: {raw!r}")
    if per_token < 0:
        return None
    return round_price(float(per_token * _MILLION))


def _extract_provider(model_id: str, raw: dict[str, Any]) -> str:
    if "/" in model_id:
        return normalize_provider_slug(model_id.split("/", 1)[0])
    if raw.get("owned_by"):
        return normalize_provider_slug(str(raw["owned_by"]))
    return "unknown"


def _detect_vision(raw: dict[str, Any], modality: str) -> bool:
    arch = raw.get("architecture") or {}
    input_modalities = arch.get("input_modalities") or []
    if isinstance(input_modalities, list) and any(
        str(item).lower() in {"image", "vision"} for item in input_modalities
    ):
        return True
    mod_lower = modality.lower()
    input_side = mod_lower.split("->", 1)[0] if "->" in mod_lower else mod_lower
    return "image" in input_side or "vision" in input_side


def _detect_reasoning(model_id: str, supported_params: set[str], raw: dict[str, Any]) -> bool:
    if supported_params & _REASONING_PARAMS:
        return True
    lower_id = model_id.lower()
    name = str(raw.get("name") or "").lower()
    return any(token in lower_id or token in name for token in ("deepseek-r1", "qwq", "thinking"))


def _format_modality(raw: dict[str, Any]) -> str:
    arch = raw.get("architecture") or {}
    modality = arch.get("modality")
    if isinstance(modality, str) and modality.strip():
        return modality.strip()
    in_mods = arch.get("input_modalities")
    out_mods = arch.get("output_modalities")
    if isinstance(in_mods, list) and isinstance(out_mods, list) and in_mods and out_mods:
        return f"{'+'.join(str(m) for m in in_mods)}->{'+'.join(str(m) for m in out_mods)}"
    return "text->text"


def transform_openrouter_payload(
    payload: dict[str, Any],
    *,
    source: str = DEFAULT_SOURCE_NAME,
    updated_at: str | None = None,
) -> list[ModelSpec]:
    """Transform an OpenRouter ``/api/v1/models`` JSON payload into validated ModelSpecs."""
    raw_models = payload.get("data")
    if not isinstance(raw_models, list):
        raise ValidationError("OpenRouter payload must contain a 'data' list.")

    timestamp = updated_at or utc_now_iso()
    seen: set[str] = set()
    models: list[ModelSpec] = []

    for item in raw_models:
        if not isinstance(item, dict):
            continue
        model_id = str(item.get("id") or "").strip()
        if not model_id or model_id in seen:
            continue

        pricing = item.get("pricing") or {}
        if not isinstance(pricing, dict):
            pricing = {}

        prompt_price = _parse_price_per_million(pricing.get("prompt"))
        completion_price = _parse_price_per_million(pricing.get("completion"))
        if prompt_price is None or completion_price is None:
            # Dynamic/router pseudo-models use negative sentinel pricing (-1).
            continue

        top_provider = item.get("top_provider") or {}
        if not isinstance(top_provider, dict):
            top_provider = {}

        raw_ctx = item.get("context_length") or top_provider.get("context_length")
        if raw_ctx is None:
            continue
        try:
            context_length = int(raw_ctx)
        except (TypeError, ValueError):
            continue
        if context_length <= 0:
            continue

        raw_max_out = top_provider.get("max_completion_tokens") or item.get("max_completion_tokens")
        max_output_tokens: int | None = None
        if raw_max_out is not None:
            try:
                parsed_out = int(raw_max_out)
                if parsed_out > 0:
                    max_output_tokens = parsed_out
            except (TypeError, ValueError):
                max_output_tokens = None

        raw_params = item.get("supported_parameters") or []
        supported_params = (
            {str(p).strip().lower() for p in raw_params} if isinstance(raw_params, list) else set()
        )
        modality = _format_modality(item)
        name = str(item.get("name") or model_id).strip()
        is_free = prompt_price == 0.0 and completion_price == 0.0

        spec = ModelSpec(
            id=model_id,
            provider=_extract_provider(model_id, item),
            name=name,
            context_length=context_length,
            max_output_tokens=max_output_tokens,
            prompt_price_per_m=prompt_price,
            completion_price_per_m=completion_price,
            modality=modality,
            supports_tools=bool(supported_params & _TOOL_PARAMS),
            supports_vision=_detect_vision(item, modality),
            supports_reasoning=_detect_reasoning(model_id, supported_params, item),
            supports_structured_output=bool(supported_params & _STRUCTURED_PARAMS),
            is_free=is_free,
            source=source,
            updated_at=timestamp,
        )
        models.append(spec)
        seen.add(model_id)

    models.sort(key=lambda m: (m.provider, m.id))
    return models


def fetch_openrouter_models(
    url: str = DEFAULT_OPENROUTER_URL,
    *,
    timeout: float = DEFAULT_TIMEOUT_SECONDS,
    user_agent: str = DEFAULT_USER_AGENT,
    updated_at: str | None = None,
) -> list[ModelSpec]:
    """Fetch live model pricing metadata from OpenRouter's public models endpoint."""
    request = urllib.request.Request(
        url,
        headers={
            "Accept": "application/json",
            "User-Agent": user_agent,
        },
        method="GET",
    )
    try:
        with urllib.request.urlopen(request, timeout=timeout) as response:
            status = getattr(response, "status", 200)
            if status >= 400:
                raise FetchError(f"OpenRouter API returned HTTP {status} for {url}")
            body = response.read().decode("utf-8")
    except urllib.error.HTTPError as exc:
        raise FetchError(f"HTTP error {exc.code} fetching {url}: {exc.reason}") from exc
    except urllib.error.URLError as exc:
        raise FetchError(f"Network error fetching {url}: {exc.reason}") from exc
    except TimeoutError as exc:
        raise FetchError(f"Timed out after {timeout}s fetching {url}") from exc
    except UnicodeDecodeError as exc:
        raise FetchError(f"Failed to decode UTF-8 response from {url}: {exc}") from exc

    try:
        payload = json.loads(body)
    except json.JSONDecodeError as exc:
        raise FetchError(f"Invalid JSON received from {url}: {exc}") from exc

    if not isinstance(payload, dict):
        raise FetchError(f"Expected JSON object from {url}, got {type(payload).__name__}")

    return transform_openrouter_payload(payload, source=DEFAULT_SOURCE_NAME, updated_at=updated_at)


def load_models_from_file(
    path: Path,
    *,
    source: str | None = None,
    updated_at: str | None = None,
) -> list[ModelSpec]:
    """Load models from either a canonical rateloom snapshot, raw OpenRouter payload, or list."""
    raw_text = path.read_text(encoding="utf-8")
    payload = json.loads(raw_text)

    if isinstance(payload, list):
        return [ModelSpec.from_dict(item) for item in payload]

    if not isinstance(payload, dict):
        raise ValidationError(f"Unsupported JSON root type in {path}: {type(payload).__name__}")

    if "data" in payload and isinstance(payload["data"], list):
        return transform_openrouter_payload(
            payload,
            source=source or f"file:{path.name}",
            updated_at=updated_at,
        )

    if "models" in payload and isinstance(payload["models"], list):
        return [ModelSpec.from_dict(item) for item in payload["models"]]

    raise ValidationError(
        f"Unrecognized JSON schema in {path}; expected 'models', 'data', or a JSON array."
    )
