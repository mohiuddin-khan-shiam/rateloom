"""Catalog snapshot diff engine for pricing, context, and capability changes."""

from __future__ import annotations

from dataclasses import dataclass
from typing import Any

from rateloom.models import ModelSpec, round_price


def _pct_delta(old: float, new: float) -> float | None:
    if old == 0.0:
        return None if new != 0.0 else 0.0
    return round(((new - old) / old) * 100.0, 2)


def _format_pct(pct: float | None, old: float, new: float) -> str:
    if pct is None:
        return "new charge" if old == 0.0 and new > 0.0 else "n/a"
    sign = "+" if pct > 0 else ""
    return f"{sign}{pct:.2f}%"


def _format_price(value: float) -> str:
    if value == 0.0:
        return "$0"
    if value < 0.01:
        return f"${value:.5f}"
    if value < 1.0:
        return f"${value:.4f}".rstrip("0").rstrip(".")
    return f"${value:.2f}"


@dataclass(frozen=True, slots=True)
class PriceChange:
    """Represents a prompt and/or completion price change for a single model."""

    model_id: str
    name: str
    provider: str
    old_prompt: float
    new_prompt: float
    prompt_delta: float
    prompt_pct: float | None
    old_completion: float
    new_completion: float
    completion_delta: float
    completion_pct: float | None
    direction: str  # "decrease", "increase", or "mixed"

    def to_dict(self) -> dict[str, Any]:
        return {
            "id": self.model_id,
            "name": self.name,
            "provider": self.provider,
            "old_prompt_price_per_m": self.old_prompt,
            "new_prompt_price_per_m": self.new_prompt,
            "prompt_delta": self.prompt_delta,
            "prompt_pct_change": self.prompt_pct,
            "old_completion_price_per_m": self.old_completion,
            "new_completion_price_per_m": self.new_completion,
            "completion_delta": self.completion_delta,
            "completion_pct_change": self.completion_pct,
            "direction": self.direction,
        }


@dataclass(frozen=True, slots=True)
class ContextChange:
    """Represents a context-window size change for a single model."""

    model_id: str
    name: str
    provider: str
    old_context: int
    new_context: int
    delta: int
    pct_change: float | None

    def to_dict(self) -> dict[str, Any]:
        return {
            "id": self.model_id,
            "name": self.name,
            "provider": self.provider,
            "old_context_length": self.old_context,
            "new_context_length": self.new_context,
            "delta": self.delta,
            "pct_change": self.pct_change,
        }


@dataclass(frozen=True, slots=True)
class CapabilityChange:
    """Represents added or removed capability flags on an existing model."""

    model_id: str
    name: str
    provider: str
    added: tuple[str, ...]
    removed: tuple[str, ...]

    def to_dict(self) -> dict[str, Any]:
        return {
            "id": self.model_id,
            "name": self.name,
            "provider": self.provider,
            "added": list(self.added),
            "removed": list(self.removed),
        }


@dataclass(frozen=True, slots=True)
class CatalogDiff:
    """Structured diff comparing two catalog snapshots."""

    added: list[ModelSpec]
    removed: list[ModelSpec]
    price_changes: list[PriceChange]
    context_changes: list[ContextChange]
    capability_changes: list[CapabilityChange]

    @property
    def has_changes(self) -> bool:
        return bool(
            self.added
            or self.removed
            or self.price_changes
            or self.context_changes
            or self.capability_changes
        )

    def summary_counts(self) -> dict[str, int]:
        return {
            "added": len(self.added),
            "removed": len(self.removed),
            "price_changes": len(self.price_changes),
            "context_changes": len(self.context_changes),
            "capability_changes": len(self.capability_changes),
        }

    def to_dict(self) -> dict[str, Any]:
        return {
            "has_changes": self.has_changes,
            "summary": self.summary_counts(),
            "added": [m.to_dict() for m in self.added],
            "removed": [m.to_dict() for m in self.removed],
            "price_changes": [c.to_dict() for c in self.price_changes],
            "context_changes": [c.to_dict() for c in self.context_changes],
            "capability_changes": [c.to_dict() for c in self.capability_changes],
        }

    def to_markdown(self, *, heading: str = "## Catalog Diff") -> str:
        if not self.has_changes:
            return f"{heading}\n\nNo pricing, context-window, or capability changes detected.\n"

        counts = self.summary_counts()
        lines = [
            heading,
            "",
            (
                f"- **Added:** {counts['added']} | **Removed:** {counts['removed']} | "
                f"**Price changes:** {counts['price_changes']} | "
                f"**Context changes:** {counts['context_changes']} | "
                f"**Capability changes:** {counts['capability_changes']}"
            ),
            "",
        ]

        if self.added:
            lines.extend(["### New Models", ""])
            for m in self.added:
                lines.append(
                    f"- `{m.id}` ({m.context_length:,} ctx, "
                    f"{_format_price(m.prompt_price_per_m)} in / "
                    f"{_format_price(m.completion_price_per_m)} out per 1M)"
                )
            lines.append("")

        if self.removed:
            lines.extend(["### Removed / Deprecated Models", ""])
            for m in self.removed:
                lines.append(f"- `{m.id}` ({m.provider})")
            lines.append("")

        if self.price_changes:
            lines.extend(
                [
                    "### Price Changes (USD per 1M Tokens)",
                    "",
                    "| Model | Input | Output | Direction |",
                    "| --- | --- | --- | --- |",
                ]
            )
            for pc in self.price_changes:
                in_str = (
                    f"{_format_price(pc.old_prompt)} -> {_format_price(pc.new_prompt)} "
                    f"({_format_pct(pc.prompt_pct, pc.old_prompt, pc.new_prompt)})"
                    if pc.prompt_delta != 0.0
                    else f"{_format_price(pc.new_prompt)} (unchanged)"
                )
                out_str = (
                    f"{_format_price(pc.old_completion)} -> {_format_price(pc.new_completion)} "
                    f"({_format_pct(pc.completion_pct, pc.old_completion, pc.new_completion)})"
                    if pc.completion_delta != 0.0
                    else f"{_format_price(pc.new_completion)} (unchanged)"
                )
                lines.append(f"| `{pc.model_id}` | {in_str} | {out_str} | {pc.direction} |")
            lines.append("")

        if self.context_changes:
            lines.extend(["### Context-Window Changes", ""])
            for cc in self.context_changes:
                sign = "+" if cc.delta > 0 else ""
                pct_text = _format_pct(cc.pct_change, float(cc.old_context), float(cc.new_context))
                pct = f" ({pct_text})"
                lines.append(
                    f"- `{cc.model_id}`: {cc.old_context:,} -> {cc.new_context:,} "
                    f"({sign}{cc.delta:,}{pct})"
                )
            lines.append("")

        if self.capability_changes:
            lines.extend(["### Capability Changes", ""])
            for cap in self.capability_changes:
                parts: list[str] = []
                if cap.added:
                    parts.append(f"added: {', '.join(cap.added)}")
                if cap.removed:
                    parts.append(f"removed: {', '.join(cap.removed)}")
                lines.append(f"- `{cap.model_id}`: {'; '.join(parts)}")
            lines.append("")

        return "\n".join(lines)

    def to_terminal(self) -> str:
        if not self.has_changes:
            return "No changes detected between snapshots."

        counts = self.summary_counts()
        lines = [
            (
                f"Changes detected: +{counts['added']} added, -{counts['removed']} removed, "
                f"{counts['price_changes']} price, {counts['context_changes']} context, "
                f"{counts['capability_changes']} capability"
            )
        ]
        for m in self.added:
            lines.append(
                f"  [+model] {m.id} ({m.context_length:,} ctx, "
                f"{_format_price(m.prompt_price_per_m)}/"
                f"{_format_price(m.completion_price_per_m)} per 1M)"
            )
        for m in self.removed:
            lines.append(f"  [-model] {m.id}")
        for pc in self.price_changes:
            lines.append(
                f"  [price:{pc.direction}] {pc.model_id}: "
                f"in {_format_price(pc.old_prompt)}->{_format_price(pc.new_prompt)} "
                f"({_format_pct(pc.prompt_pct, pc.old_prompt, pc.new_prompt)}), "
                f"out {_format_price(pc.old_completion)}->{_format_price(pc.new_completion)} "
                f"({_format_pct(pc.completion_pct, pc.old_completion, pc.new_completion)})"
            )
        for cc in self.context_changes:
            lines.append(
                f"  [context] {cc.model_id}: {cc.old_context:,}->{cc.new_context:,} ({cc.delta:+,})"
            )
        for cap in self.capability_changes:
            parts: list[str] = []
            if cap.added:
                parts.append(f"+{','.join(cap.added)}")
            if cap.removed:
                parts.append(f"-{','.join(cap.removed)}")
            lines.append(f"  [caps] {cap.model_id}: {' '.join(parts)}")
        return "\n".join(lines)


def diff_snapshots(old_models: list[ModelSpec], new_models: list[ModelSpec]) -> CatalogDiff:
    """Compare two model lists and report additions, removals, prices, context, and caps."""
    old_map = {m.id: m for m in old_models}
    new_map = {m.id: m for m in new_models}

    added = sorted((new_map[mid] for mid in new_map.keys() - old_map.keys()), key=lambda m: m.id)
    removed = sorted((old_map[mid] for mid in old_map.keys() - new_map.keys()), key=lambda m: m.id)

    price_changes: list[PriceChange] = []
    context_changes: list[ContextChange] = []
    capability_changes: list[CapabilityChange] = []

    for mid in sorted(old_map.keys() & new_map.keys()):
        old_m = old_map[mid]
        new_m = new_map[mid]

        prompt_delta = round_price(new_m.prompt_price_per_m - old_m.prompt_price_per_m)
        completion_delta = round_price(new_m.completion_price_per_m - old_m.completion_price_per_m)
        if prompt_delta != 0.0 or completion_delta != 0.0:
            deltas = [d for d in (prompt_delta, completion_delta) if d != 0.0]
            if all(d < 0 for d in deltas):
                direction = "decrease"
            elif all(d > 0 for d in deltas):
                direction = "increase"
            else:
                direction = "mixed"

            price_changes.append(
                PriceChange(
                    model_id=mid,
                    name=new_m.name,
                    provider=new_m.provider,
                    old_prompt=old_m.prompt_price_per_m,
                    new_prompt=new_m.prompt_price_per_m,
                    prompt_delta=prompt_delta,
                    prompt_pct=_pct_delta(old_m.prompt_price_per_m, new_m.prompt_price_per_m),
                    old_completion=old_m.completion_price_per_m,
                    new_completion=new_m.completion_price_per_m,
                    completion_delta=completion_delta,
                    completion_pct=_pct_delta(
                        old_m.completion_price_per_m, new_m.completion_price_per_m
                    ),
                    direction=direction,
                )
            )

        if old_m.context_length != new_m.context_length:
            ctx_delta = new_m.context_length - old_m.context_length
            context_changes.append(
                ContextChange(
                    model_id=mid,
                    name=new_m.name,
                    provider=new_m.provider,
                    old_context=old_m.context_length,
                    new_context=new_m.context_length,
                    delta=ctx_delta,
                    pct_change=_pct_delta(float(old_m.context_length), float(new_m.context_length)),
                )
            )

        old_caps = set(old_m.capabilities())
        new_caps = set(new_m.capabilities())
        added_caps = tuple(sorted(new_caps - old_caps))
        removed_caps = tuple(sorted(old_caps - new_caps))
        if added_caps or removed_caps:
            capability_changes.append(
                CapabilityChange(
                    model_id=mid,
                    name=new_m.name,
                    provider=new_m.provider,
                    added=added_caps,
                    removed=removed_caps,
                )
            )

    return CatalogDiff(
        added=added,
        removed=removed,
        price_changes=price_changes,
        context_changes=context_changes,
        capability_changes=capability_changes,
    )
