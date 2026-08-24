"""Small deterministic helpers used to plan one-factor experiment families."""

from __future__ import annotations

from collections.abc import Iterable, Mapping
from typing import Any


def expand_one_factor(
    baseline: Mapping[str, Any], parameter: str, values: Iterable[Any]
) -> list[dict[str, Any]]:
    """Return ordered copies of a baseline with exactly one parameter changed."""
    if parameter not in baseline:
        raise ValueError(f"Baseline does not define parameter: {parameter}")

    expanded_values = list(values)
    if not expanded_values:
        raise ValueError("At least one parameter value is required")

    return [{**baseline, parameter: value} for value in expanded_values]
