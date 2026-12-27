"""Tests for the static zero-CDN HTML dashboard generator."""

from __future__ import annotations

from pathlib import Path

from rateloom.dashboard import render_dashboard_html, write_dashboard
from rateloom.models import ModelSpec
from tests.conftest import make_model


def test_dashboard_is_self_contained_and_zero_cdn(
    tmp_path: Path, sample_models: list[ModelSpec]
) -> None:
    out_file = tmp_path / "site" / "index.html"
    write_dashboard(
        sample_models,
        out_file,
        generated_at="2026-12-27T00:00:00Z",
        source="openrouter-api",
        diff_summary="+1 added, -0 removed",
    )
    html_text = out_file.read_text(encoding="utf-8")
    assert "<!DOCTYPE html>" in html_text
    assert 'data-theme="dark"' in html_text
    assert "themeToggle" in html_text
    assert "calcPrompt" in html_text
    assert "cdn." not in html_text.lower()
    assert "fonts.googleapis.com" not in html_text.lower()
    assert "unpkg.com" not in html_text.lower()
    assert "offline sample fixture" not in html_text.lower()
    assert "+1 added, -0 removed" in html_text


def test_dashboard_escapes_html_and_script_injection() -> None:
    malicious = make_model(
        "evil/model",
        provider="evil",
        name="</script><script>alert('xss')</script>",
    )
    html_text = render_dashboard_html(
        [malicious],
        generated_at="2026-12-27T00:00:00Z",
        source="offline-sample-fixture",
    )
    assert "</script><script>alert('xss')</script>" not in html_text
    assert "\\u003c/script\\u003e" in html_text
    assert "Offline sample fixture" in html_text
