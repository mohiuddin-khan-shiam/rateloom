"""Tests for the OpenRouter registry fetcher and offline payload transformer."""

from __future__ import annotations

import json
import urllib.error
from pathlib import Path
from typing import Any
from unittest.mock import patch

import pytest

from rateloom.fetcher import (
    FetchError,
    fetch_openrouter_models,
    load_models_from_file,
    transform_openrouter_payload,
)
from rateloom.models import ValidationError

SAMPLE_OPENROUTER_PAYLOAD: dict[str, Any] = {
    "data": [
        {
            "id": "openrouter/auto",
            "name": "Auto Router",
            "context_length": 200000,
            "pricing": {"prompt": "-1", "completion": "-1"},
        },
        {
            "id": "AcmeLabs/vision-pro",
            "name": "Acme Vision Pro",
            "context_length": 128000,
            "pricing": {"prompt": "0.0000025", "completion": "0.00001"},
            "architecture": {
                "modality": "text+image->text",
                "input_modalities": ["text", "image"],
                "output_modalities": ["text"],
            },
            "top_provider": {"max_completion_tokens": 16384},
            "supported_parameters": ["tools", "structured_outputs", "reasoning"],
        },
        {
            "id": "beta/free-chat:free",
            "name": "Beta Free Chat",
            "context_length": 32768,
            "pricing": {"prompt": "0", "completion": "0"},
            "architecture": {"modality": "text->text"},
            "supported_parameters": ["temperature"],
        },
        {
            "id": "AcmeLabs/vision-pro",
            "name": "Duplicate Ignored",
            "context_length": 128000,
            "pricing": {"prompt": "0.000001", "completion": "0.000001"},
        },
    ]
}


def test_transform_openrouter_payload_precision_and_caps() -> None:
    models = transform_openrouter_payload(
        SAMPLE_OPENROUTER_PAYLOAD,
        source="openrouter-api",
        updated_at="2026-12-27T12:00:00Z",
    )
    assert len(models) == 2
    acme, beta = models[0], models[1]
    assert acme.id == "AcmeLabs/vision-pro"
    assert acme.provider == "acmelabs"
    assert acme.prompt_price_per_m == 2.5
    assert acme.completion_price_per_m == 10.0
    assert acme.max_output_tokens == 16384
    assert acme.supports_tools is True
    assert acme.supports_vision is True
    assert acme.supports_reasoning is True
    assert acme.supports_structured_output is True
    assert acme.is_free is False

    assert beta.id == "beta/free-chat:free"
    assert beta.is_free is True
    assert beta.supports_tools is False
    assert beta.supports_vision is False


def test_transform_rejects_missing_data_key() -> None:
    with pytest.raises(ValidationError, match="data"):
        transform_openrouter_payload({"unexpected": []})


class _DummyResponse:
    def __init__(self, body: bytes, status: int = 200) -> None:
        self._body = body
        self.status = status

    def read(self) -> bytes:
        return self._body

    def __enter__(self) -> _DummyResponse:
        return self

    def __exit__(self, *args: object) -> None:
        return None


def test_fetch_openrouter_models_mocked_success() -> None:
    raw = json.dumps(SAMPLE_OPENROUTER_PAYLOAD).encode("utf-8")
    with patch("urllib.request.urlopen", return_value=_DummyResponse(raw)):
        models = fetch_openrouter_models(updated_at="2026-12-27T12:00:00Z")
    assert len(models) == 2
    assert models[0].source == "openrouter-api"


def test_fetch_openrouter_models_error_handling() -> None:
    with (
        patch(
            "urllib.request.urlopen",
            side_effect=urllib.error.URLError("connection refused"),
        ),
        pytest.raises(FetchError, match="Network error"),
    ):
        fetch_openrouter_models()

    with (
        patch("urllib.request.urlopen", return_value=_DummyResponse(b"not-json")),
        pytest.raises(FetchError, match="Invalid JSON"),
    ):
        fetch_openrouter_models()


def test_load_models_from_file_supports_raw_and_canonical(tmp_path: Path) -> None:
    raw_file = tmp_path / "raw.json"
    raw_file.write_text(json.dumps(SAMPLE_OPENROUTER_PAYLOAD), encoding="utf-8")
    from_raw = load_models_from_file(raw_file, updated_at="2026-12-27T00:00:00Z")
    assert len(from_raw) == 2

    list_file = tmp_path / "list.json"
    list_file.write_text(json.dumps([m.to_dict() for m in from_raw]), encoding="utf-8")
    from_list = load_models_from_file(list_file)
    assert len(from_list) == 2
