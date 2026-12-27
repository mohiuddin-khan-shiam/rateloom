"""End-to-end tests for the rateloom CLI."""

from __future__ import annotations

import json
from pathlib import Path

import pytest

from rateloom import __version__
from rateloom.cli import main
from rateloom.models import ModelSpec
from rateloom.storage import load_snapshot, save_models_json
from tests.conftest import make_model


def test_cli_version(capsys: pytest.CaptureFixture[str]) -> None:
    with pytest.raises(SystemExit) as exc:
        main(["--version"])
    assert exc.value.code == 0
    assert __version__ in capsys.readouterr().out


def test_cli_sync_noop_and_commands(
    tmp_path: Path,
    sample_models: list[ModelSpec],
    capsys: pytest.CaptureFixture[str],
) -> None:
    input_file = tmp_path / "seed.json"
    save_models_json(
        sample_models,
        input_file,
        source="offline-sample-fixture",
        generated_at="2026-12-27T00:00:00Z",
    )
    out_dir = tmp_path / "data"
    site_out = tmp_path / "site" / "index.html"
    catalog_out = tmp_path / "CATALOG.md"

    rc = main(
        [
            "sync",
            "--from-file",
            str(input_file),
            "--source-label",
            "offline-sample-fixture",
            "--out-dir",
            str(out_dir),
            "--build-site",
            "--site-out",
            str(site_out),
            "--write-catalog",
            "--catalog-out",
            str(catalog_out),
        ]
    )
    assert rc == 0
    assert (out_dir / "models.json").exists()
    assert (out_dir / "models.csv").exists()
    assert (out_dir / "models.db").exists()
    assert site_out.exists()
    assert catalog_out.exists()
    first_ts = load_snapshot(out_dir / "models.json").generated_at
    capsys.readouterr()

    # Re-running sync with identical input should skip rewriting and keep timestamp.
    rc2 = main(
        [
            "sync",
            "--from-file",
            str(input_file),
            "--source-label",
            "offline-sample-fixture",
            "--out-dir",
            str(out_dir),
        ]
    )
    assert rc2 == 0
    assert "No catalog changes detected" in capsys.readouterr().out
    assert load_snapshot(out_dir / "models.json").generated_at == first_ts

    # validate
    assert main(["validate", "--input", str(out_dir / "models.json")]) == 0
    assert "VALID:" in capsys.readouterr().out

    # list (json + csv + table)
    assert main(["list", "--input", str(out_dir / "models.json"), "--format", "json"]) == 0
    listed = json.loads(capsys.readouterr().out)
    assert len(listed) == 3

    assert main(["list", "--input", str(out_dir / "models.json"), "--free", "--format", "csv"]) == 0
    csv_out = capsys.readouterr().out
    assert "beta/free-mini" in csv_out

    assert main(["list", "--input", str(out_dir / "models.json"), "--sort", "context"]) == 0
    assert "acme/budget-flash" in capsys.readouterr().out

    # estimate
    assert (
        main(
            [
                "estimate",
                "--input",
                str(out_dir / "models.json"),
                "--prompt",
                "1000",
                "--completion",
                "500",
                "--requests-per-day",
                "100",
                "--top",
                "2",
                "--format",
                "json",
            ]
        )
        == 0
    )
    est = json.loads(capsys.readouterr().out)
    assert len(est) == 2
    assert est[0]["id"] == "beta/free-mini"

    # compare
    assert (
        main(
            [
                "compare",
                "--input",
                str(out_dir / "models.json"),
                "acme/budget-flash",
                "gamma/reasoner-pro",
            ]
        )
        == 0
    )
    cmp_out = capsys.readouterr().out
    assert "acme/budget-flash" in cmp_out
    assert "gamma/reasoner-pro" in cmp_out

    # diff
    changed_file = tmp_path / "changed.json"
    changed_models = [
        sample_models[0],
        make_model(
            "acme/budget-flash",
            provider="acme",
            name="Acme Budget Flash",
            context_length=256_000,
            prompt_price_per_m=0.08,
            completion_price_per_m=0.32,
            supports_vision=True,
            modality="text+image->text",
        ),
        sample_models[2],
    ]
    save_models_json(changed_models, changed_file, source="offline-sample-fixture")

    assert main(["diff", str(out_dir / "models.json"), str(changed_file), "--format", "json"]) == 0
    diff_json = json.loads(capsys.readouterr().out)
    assert diff_json["has_changes"] is True
    assert diff_json["summary"]["price_changes"] == 1

    assert (
        main(["diff", str(out_dir / "models.json"), str(changed_file), "--format", "markdown"]) == 0
    )
    assert "### Price Changes" in capsys.readouterr().out
