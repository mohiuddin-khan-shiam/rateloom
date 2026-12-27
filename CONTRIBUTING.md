# Contributing to rateloom

Thank you for contributing to `rateloom`!

## Development Setup

```bash
git clone https://github.com/mohiuddin-khan-shiam/rateloom.git
cd rateloom
uv sync --extra dev
```

## Quality Checks

Before opening a pull request, make sure all checks pass:

```bash
uv run pytest
uv run ruff check .
uv run ruff format --check .
uv run mypy src
uv run rateloom validate --input data/models.json
```

## Ground Rules

- Keep runtime dependencies at **zero** (Python 3.10+ standard library only).
- Never fabricate pricing, benchmarks, or live API outputs in tests or docs. Use clearly labeled synthetic fixtures under `tests/`.
- Add unit tests for every new parser rule, diff edge case, exporter column, or CLI option.
- Preserve deterministic output ordering so automated daily sync commits stay minimal and readable.
