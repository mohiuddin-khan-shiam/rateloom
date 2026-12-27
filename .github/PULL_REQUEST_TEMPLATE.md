## Summary

Describe what changed and why.

## Checklist

- [ ] Keeps zero mandatory third-party runtime dependencies (stdlib only).
- [ ] Added or updated tests in `tests/`.
- [ ] `uv run pytest` passes.
- [ ] `uv run ruff check .` and `uv run ruff format --check .` pass.
- [ ] `uv run mypy src` passes.
- [ ] `uv run rateloom validate --input data/models.json` passes.
- [ ] Updated docs (`README.md`, `CHANGELOG.md`) if user-facing behavior changed.
