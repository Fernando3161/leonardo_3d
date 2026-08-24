"""Stable filename helpers for generated mesh artifacts."""

from __future__ import annotations

from decimal import Decimal, InvalidOperation


def decimal_token(value: int | float | str, places: int | None = None) -> str:
    """Format a number for filenames, replacing a decimal point with ``p``."""
    try:
        decimal_value = Decimal(str(value))
    except InvalidOperation as error:
        raise ValueError(f"Invalid numeric value: {value!r}") from error

    if places is not None:
        if places < 0:
            raise ValueError("places must not be negative")
        decimal_value = decimal_value.quantize(Decimal(1).scaleb(-places))

    return format(decimal_value, "f").replace("-", "m").replace(".", "p")


def mesh_filename(
    *,
    version: int,
    seed: int,
    steps: int,
    cfg: int | float,
    latent_resolution: int,
    octree_resolution: int,
    threshold: int | float,
) -> str:
    """Return the canonical GLB name containing its comparison parameters."""
    if version < 1:
        raise ValueError("version must be at least 1")

    return (
        f"leonardo_v{version:03d}_seed{seed}_st{steps}_"
        f"cfg{decimal_token(cfg)}_lat{latent_resolution}_oct{octree_resolution}_"
        f"thr{decimal_token(threshold, places=2)}.glb"
    )
