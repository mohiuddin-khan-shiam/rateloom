"""Command-line interface for rateloom."""

from __future__ import annotations

import argparse
import csv
import io
import json
import sys
from collections.abc import Sequence
from pathlib import Path

from rateloom import __version__
from rateloom.dashboard import write_dashboard
from rateloom.differ import diff_snapshots
from rateloom.estimator import (
    DEFAULT_CACHE_DISCOUNT,
    compare_models,
    estimate_many,
    filter_models,
)
from rateloom.fetcher import (
    DEFAULT_OPENROUTER_URL,
    DEFAULT_SOURCE_NAME,
    DEFAULT_TIMEOUT_SECONDS,
    FetchError,
    fetch_openrouter_models,
    load_models_from_file,
)
from rateloom.models import ModelSpec, ValidationError, utc_now_iso, validate_catalog
from rateloom.storage import (
    CSV_COLUMNS,
    load_snapshot,
    save_models_csv,
    save_models_json,
    save_models_sqlite,
    write_catalog_markdown,
)

DEFAULT_MODELS_JSON = Path("data/models.json")
DEFAULT_SITE_HTML = Path("site/index.html")
DEFAULT_CATALOG_MD = Path("CATALOG.md")


def _fmt_price(value: float) -> str:
    if value == 0.0:
        return "Free"
    if value < 0.01:
        return f"${value:.5f}"
    if value < 1.0:
        text = f"{value:.4f}".rstrip("0")
        decimals = len(text.split(".")[1])
        return f"${value:.2f}" if decimals <= 2 else f"${text}"
    return f"${value:.2f}"


def _fmt_usd(value: float) -> str:
    if value == 0.0:
        return "$0.00"
    if value < 0.0001:
        return f"${value:.7f}"
    if value < 0.01:
        return f"${value:.5f}"
    if value < 1.0:
        return f"${value:.4f}"
    return f"${value:,.2f}"


def _fmt_ctx(tokens: int) -> str:
    if tokens >= 1_000_000:
        return f"{tokens / 1_000_000:.1f}M".replace(".0M", "M")
    if tokens >= 1_000:
        return f"{tokens // 1_000}K"
    return str(tokens)


def _render_table(headers: Sequence[str], rows: Sequence[Sequence[str]]) -> str:
    widths = [len(h) for h in headers]
    for row in rows:
        for i, cell in enumerate(row):
            if len(cell) > widths[i]:
                widths[i] = len(cell)

    def _fmt_row(values: Sequence[str]) -> str:
        return "  ".join(val.ljust(widths[i]) for i, val in enumerate(values))

    lines = [_fmt_row(headers), _fmt_row(["-" * w for w in widths])]
    lines.extend(_fmt_row(row) for row in rows)
    return "\n".join(lines)


def _cmd_list(args: argparse.Namespace) -> int:
    snapshot = load_snapshot(Path(args.input))
    models = filter_models(
        snapshot.models,
        provider=args.provider,
        min_context=args.min_context,
        free_only=args.free,
        tools=args.tools,
        vision=args.vision,
        reasoning=args.reasoning,
        structured_output=args.structured,
        query=args.query,
    )

    sort_map = {
        "price": lambda m: (m.blended_price_per_m, m.prompt_price_per_m, m.id),
        "output": lambda m: (m.completion_price_per_m, m.prompt_price_per_m, m.id),
        "context": lambda m: (m.context_length, -m.blended_price_per_m, m.id),
        "name": lambda m: (m.name.lower(), m.id),
        "provider": lambda m: (m.provider, m.id),
    }
    models.sort(key=sort_map[args.sort], reverse=args.desc)
    if args.limit is not None:
        models = models[: args.limit]

    if args.format == "json":
        print(json.dumps([m.to_dict() for m in models], indent=2, ensure_ascii=False))
        return 0

    if args.format == "csv":
        buf = io.StringIO()
        writer = csv.DictWriter(buf, fieldnames=CSV_COLUMNS)
        writer.writeheader()
        for m in models:
            row = m.to_dict()
            row["blended_price_per_m"] = m.blended_price_per_m
            writer.writerow(row)
        print(buf.getvalue(), end="")
        return 0

    if not models:
        print("No models matched the specified filters.")
        return 0

    rows = [
        [
            m.id,
            m.provider,
            _fmt_ctx(m.context_length),
            _fmt_price(m.prompt_price_per_m),
            _fmt_price(m.completion_price_per_m),
            ",".join(m.capabilities()) or "-",
        ]
        for m in models
    ]
    print(_render_table(["MODEL ID", "PROVIDER", "CTX", "IN $/1M", "OUT $/1M", "CAPS"], rows))
    print(f"\nShowing {len(models)} model(s) from {args.input} ({snapshot.source}).")
    return 0


def _cmd_estimate(args: argparse.Namespace) -> int:
    snapshot = load_snapshot(Path(args.input))
    candidates = filter_models(
        snapshot.models,
        provider=args.provider,
        min_context=args.min_context,
        free_only=args.free_only,
        tools=args.tools,
        vision=args.vision,
        reasoning=args.reasoning,
    )
    model_ids = [s.strip() for s in args.models.split(",") if s.strip()] if args.models else None
    estimates, missing = estimate_many(
        candidates if not model_ids else snapshot.models,
        args.prompt,
        args.completion,
        requests_per_day=args.requests_per_day,
        cache_hit_rate=args.cache_hit_rate,
        cache_discount=args.cache_discount,
        model_ids=model_ids,
        top=args.top,
    )
    if missing:
        print(f"Warning: model(s) not found: {', '.join(missing)}", file=sys.stderr)
    if not estimates:
        print("No matching models available for cost estimation.", file=sys.stderr)
        return 1

    if args.format == "json":
        print(json.dumps([e.to_dict() for e in estimates], indent=2, ensure_ascii=False))
        return 0

    rows = [
        [
            e.model.id,
            _fmt_ctx(e.model.context_length),
            _fmt_price(e.model.prompt_price_per_m),
            _fmt_price(e.model.completion_price_per_m),
            _fmt_usd(e.cost_per_request),
            _fmt_usd(e.daily_cost),
            _fmt_usd(e.monthly_cost),
        ]
        for e in estimates
    ]
    print(
        _render_table(
            ["MODEL ID", "CTX", "IN $/1M", "OUT $/1M", "COST/REQ", "DAILY", "MONTHLY (30d)"],
            rows,
        )
    )
    note = (
        f"\nWorkload: {args.prompt:,} prompt + {args.completion:,} completion tokens, "
        f"{args.requests_per_day:g} req/day"
    )
    if args.cache_hit_rate > 0:
        note += (
            f", cache hit rate {args.cache_hit_rate:.0%} "
            f"({args.cache_discount:.0%} prompt discount)"
        )
    print(note)
    return 0


def _cmd_compare(args: argparse.Namespace) -> int:
    snapshot = load_snapshot(Path(args.input))
    estimates, missing = compare_models(
        snapshot.models,
        args.model_ids,
        prompt_tokens=args.prompt,
        completion_tokens=args.completion,
    )
    if missing:
        print(f"Warning: model(s) not found: {', '.join(missing)}", file=sys.stderr)
    if not estimates:
        print("None of the requested models were found in the catalog.", file=sys.stderr)
        return 1

    if args.format == "json":
        print(json.dumps([e.to_dict() for e in estimates], indent=2, ensure_ascii=False))
        return 0

    rows = [
        [
            e.model.id,
            e.model.provider,
            _fmt_ctx(e.model.context_length),
            _fmt_price(e.model.prompt_price_per_m),
            _fmt_price(e.model.completion_price_per_m),
            _fmt_price(e.model.blended_price_per_m),
            ",".join(e.model.capabilities()) or "-",
            _fmt_usd(e.cost_per_request),
        ]
        for e in estimates
    ]
    print(
        _render_table(
            ["MODEL ID", "PROVIDER", "CTX", "IN $/1M", "OUT $/1M", "BLENDED", "CAPS", "COST/REQ"],
            rows,
        )
    )
    print(
        f"\nPer-request estimate uses {args.prompt:,} prompt + "
        f"{args.completion:,} completion tokens."
    )
    return 0


def _cmd_diff(args: argparse.Namespace) -> int:
    old_snap = load_snapshot(Path(args.old))
    new_snap = load_snapshot(Path(args.new))
    diff = diff_snapshots(old_snap.models, new_snap.models)

    if args.format == "json":
        print(json.dumps(diff.to_dict(), indent=2, ensure_ascii=False))
    elif args.format == "markdown":
        print(diff.to_markdown(), end="")
    else:
        print(diff.to_terminal())
    return 0


def _cmd_sync(args: argparse.Namespace) -> int:
    out_dir = Path(args.out_dir)
    json_path = out_dir / "models.json"
    csv_path = out_dir / "models.csv"
    db_path = out_dir / "models.db"
    now = utc_now_iso()

    previous_models: list[ModelSpec] = []
    if json_path.exists():
        previous_models = load_snapshot(json_path).models

    if args.from_file:
        source_path = Path(args.from_file)
        if not source_path.exists():
            print(f"Error: input file not found: {source_path}", file=sys.stderr)
            return 1
        models = load_models_from_file(source_path, updated_at=now)
        source_label = args.source_label or f"file:{source_path.name}"
    else:
        models = fetch_openrouter_models(args.url, timeout=args.timeout, updated_at=now)
        source_label = args.source_label or DEFAULT_SOURCE_NAME

    validate_catalog(models)
    diff = diff_snapshots(previous_models, models) if previous_models else None
    has_previous = bool(previous_models)

    # Preserve existing generated_at timestamp when data has not changed so scheduled
    # automation does not produce empty/timestamp-only commits.
    effective_generated_at = now
    if has_previous and diff is not None and not diff.has_changes:
        existing_snap = load_snapshot(json_path)
        if existing_snap.source == source_label:
            print(f"No catalog changes detected ({len(models)} models). Skipping data rewrite.")
            if args.diff_out:
                diff_path = Path(args.diff_out)
                diff_path.parent.mkdir(parents=True, exist_ok=True)
                diff_path.write_text(diff.to_markdown(), encoding="utf-8")
            if args.build_site and not Path(args.site_out).exists():
                write_dashboard(
                    existing_snap.models,
                    Path(args.site_out),
                    generated_at=existing_snap.generated_at,
                    source=existing_snap.source,
                )
            if args.write_catalog and not Path(args.catalog_out).exists():
                write_catalog_markdown(
                    existing_snap.models,
                    Path(args.catalog_out),
                    generated_at=existing_snap.generated_at,
                    source=existing_snap.source,
                )
            return 0
        effective_generated_at = now

    save_models_json(models, json_path, source=source_label, generated_at=effective_generated_at)
    save_models_csv(models, csv_path)
    history_added = save_models_sqlite(models, db_path, recorded_at=effective_generated_at)

    diff_summary: str | None = None
    if diff is not None:
        counts = diff.summary_counts()
        diff_summary = (
            f"+{counts['added']} added, -{counts['removed']} removed, "
            f"{counts['price_changes']} price changes, "
            f"{counts['context_changes']} context changes, "
            f"{counts['capability_changes']} capability changes"
        )
        if args.diff_out:
            diff_path = Path(args.diff_out)
            diff_path.parent.mkdir(parents=True, exist_ok=True)
            diff_path.write_text(diff.to_markdown(), encoding="utf-8")

    if args.write_catalog:
        write_catalog_markdown(
            models,
            Path(args.catalog_out),
            generated_at=effective_generated_at,
            source=source_label,
        )

    if args.build_site:
        write_dashboard(
            models,
            Path(args.site_out),
            generated_at=effective_generated_at,
            source=source_label,
            diff_summary=diff_summary,
        )

    print(
        f"Synced {len(models)} models from '{source_label}' -> "
        f"{json_path}, {csv_path}, {db_path} ({history_added} history row(s) recorded)."
    )
    if diff is not None:
        print(diff.to_terminal())
    return 0


def _cmd_build_site(args: argparse.Namespace) -> int:
    snapshot = load_snapshot(Path(args.input))
    out_path = write_dashboard(
        snapshot.models,
        Path(args.out),
        generated_at=snapshot.generated_at,
        source=snapshot.source,
    )
    print(f"Built static dashboard with {len(snapshot.models)} models -> {out_path}")
    return 0


def _cmd_validate(args: argparse.Namespace) -> int:
    snapshot = load_snapshot(Path(args.input))
    validate_catalog(snapshot.models)
    providers = len({m.provider for m in snapshot.models})
    free_count = sum(1 for m in snapshot.models if m.is_free)
    print(
        f"VALID: {args.input} contains {len(snapshot.models)} models "
        f"across {providers} providers ({free_count} free), source='{snapshot.source}'."
    )
    return 0


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        prog="rateloom",
        description=(
            "Living LLM API pricing, context-window, and capability diff tracker "
            "with an offline-first CLI cost estimator."
        ),
    )
    parser.add_argument("--version", action="version", version=f"rateloom {__version__}")
    subparsers = parser.add_subparsers(dest="command", required=True)

    # list
    p_list = subparsers.add_parser("list", help="List and filter models in the catalog.")
    p_list.add_argument("--input", default=str(DEFAULT_MODELS_JSON), help="Path to models JSON.")
    p_list.add_argument("--provider", help="Filter by provider slug (e.g. openai, anthropic).")
    p_list.add_argument("--min-context", type=int, help="Minimum context window in tokens.")
    p_list.add_argument("--free", action="store_true", help="Show free ($0/$0) models only.")
    p_list.add_argument("--tools", action="store_true", help="Require tool/function calling.")
    p_list.add_argument("--vision", action="store_true", help="Require image/vision input.")
    p_list.add_argument("--reasoning", action="store_true", help="Require reasoning support.")
    p_list.add_argument("--structured", action="store_true", help="Require structured JSON output.")
    p_list.add_argument("--query", help="Substring search across model ID and name.")
    p_list.add_argument(
        "--sort",
        choices=("price", "output", "context", "name", "provider"),
        default="price",
        help="Sort order (default: price).",
    )
    p_list.add_argument("--desc", action="store_true", help="Sort descending.")
    p_list.add_argument("--limit", type=int, help="Limit number of rows returned.")
    p_list.add_argument(
        "--format",
        choices=("table", "json", "csv"),
        default="table",
        help="Output format.",
    )
    p_list.set_defaults(func=_cmd_list)

    # estimate
    p_est = subparsers.add_parser("estimate", help="Estimate request, daily, and monthly API cost.")
    p_est.add_argument("--input", default=str(DEFAULT_MODELS_JSON), help="Path to models JSON.")
    p_est.add_argument("--prompt", type=int, required=True, help="Prompt tokens per request.")
    p_est.add_argument("--completion", type=int, required=True, help="Output tokens per request.")
    p_est.add_argument(
        "--requests-per-day",
        type=float,
        default=1.0,
        help="Expected requests per day (default: 1).",
    )
    p_est.add_argument(
        "--cache-hit-rate",
        type=float,
        default=0.0,
        help="Fraction of prompt tokens served from cache (0.0 to 1.0).",
    )
    p_est.add_argument(
        "--cache-discount",
        type=float,
        default=DEFAULT_CACHE_DISCOUNT,
        help=f"Fractional discount on cached prompt tokens (default: {DEFAULT_CACHE_DISCOUNT}).",
    )
    p_est.add_argument("--models", help="Comma-separated model IDs to estimate.")
    p_est.add_argument("--top", type=int, help="Show only the cheapest K matching models.")
    p_est.add_argument("--provider", help="Filter by provider slug.")
    p_est.add_argument("--min-context", type=int, help="Minimum context window in tokens.")
    p_est.add_argument("--free-only", action="store_true", help="Only include free models.")
    p_est.add_argument("--tools", action="store_true", help="Require tool/function calling.")
    p_est.add_argument("--vision", action="store_true", help="Require vision input.")
    p_est.add_argument("--reasoning", action="store_true", help="Require reasoning support.")
    p_est.add_argument("--format", choices=("table", "json"), default="table")
    p_est.set_defaults(func=_cmd_estimate)

    # compare
    p_cmp = subparsers.add_parser("compare", help="Compare specific model IDs side by side.")
    p_cmp.add_argument("model_ids", nargs="+", help="Model IDs to compare.")
    p_cmp.add_argument("--input", default=str(DEFAULT_MODELS_JSON), help="Path to models JSON.")
    p_cmp.add_argument("--prompt", type=int, default=1000, help="Prompt tokens for cost column.")
    p_cmp.add_argument("--completion", type=int, default=500, help="Output tokens for cost column.")
    p_cmp.add_argument("--format", choices=("table", "json"), default="table")
    p_cmp.set_defaults(func=_cmd_compare)

    # diff
    p_diff = subparsers.add_parser("diff", help="Diff two catalog snapshots.")
    p_diff.add_argument("old", help="Path to previous models JSON snapshot.")
    p_diff.add_argument("new", help="Path to newer models JSON snapshot.")
    p_diff.add_argument(
        "--format",
        choices=("terminal", "json", "markdown"),
        default="terminal",
    )
    p_diff.set_defaults(func=_cmd_diff)

    # sync
    p_sync = subparsers.add_parser(
        "sync", help="Fetch or load models and update exported datasets."
    )
    p_sync.add_argument("--from-file", help="Load raw OpenRouter JSON or snapshot from local file.")
    p_sync.add_argument("--source-label", help="Override snapshot source label metadata.")
    p_sync.add_argument("--url", default=DEFAULT_OPENROUTER_URL, help="Registry API URL.")
    p_sync.add_argument("--timeout", type=float, default=DEFAULT_TIMEOUT_SECONDS)
    p_sync.add_argument("--out-dir", default="data", help="Output directory for JSON/CSV/SQLite.")
    p_sync.add_argument("--build-site", action="store_true", help="Rebuild static HTML dashboard.")
    p_sync.add_argument("--site-out", default=str(DEFAULT_SITE_HTML), help="Dashboard output path.")
    p_sync.add_argument("--write-catalog", action="store_true", help="Rebuild CATALOG.md.")
    p_sync.add_argument("--catalog-out", default=str(DEFAULT_CATALOG_MD), help="CATALOG.md path.")
    p_sync.add_argument("--diff-out", help="Optional path to write Markdown diff snippet.")
    p_sync.set_defaults(func=_cmd_sync)

    # build-site
    p_site = subparsers.add_parser("build-site", help="Generate static HTML dashboard.")
    p_site.add_argument("--input", default=str(DEFAULT_MODELS_JSON), help="Path to models JSON.")
    p_site.add_argument("--out", default=str(DEFAULT_SITE_HTML), help="Dashboard output HTML path.")
    p_site.set_defaults(func=_cmd_build_site)

    # validate
    p_val = subparsers.add_parser("validate", help="Validate a catalog JSON snapshot.")
    p_val.add_argument("--input", default=str(DEFAULT_MODELS_JSON), help="Path to models JSON.")
    p_val.set_defaults(func=_cmd_validate)

    return parser


def main(argv: Sequence[str] | None = None) -> int:
    parser = build_parser()
    args = parser.parse_args(argv)
    try:
        return int(args.func(args))
    except (
        FetchError,
        ValidationError,
        ValueError,
        FileNotFoundError,
        json.JSONDecodeError,
    ) as exc:
        print(f"Error: {exc}", file=sys.stderr)
        return 1
