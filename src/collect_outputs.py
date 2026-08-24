"""Collect a single GLB referenced by ComfyUI history into a run directory."""

from __future__ import annotations

import shutil
from pathlib import Path
from typing import Any


def find_glb_from_history(history: dict[str, Any], output_root: Path) -> Path:
    candidates: list[Path] = []
    for node_output in history.get("outputs", {}).values():
        for value in node_output.values():
            if not isinstance(value, list):
                continue
            for item in value:
                if isinstance(item, dict) and str(item.get("filename", "")).lower().endswith(".glb"):
                    candidates.append(output_root / str(item.get("subfolder", "")) / str(item["filename"]))
    existing = [path for path in candidates if path.is_file()]
    if len(existing) != 1:
        raise RuntimeError(f"Expected exactly one GLB in history, found {len(existing)}: {existing}")
    return existing[0]


def copy_glb(source: Path, destination: Path) -> Path:
    if destination.exists():
        raise FileExistsError(f"Refusing to overwrite mesh: {destination}")
    destination.parent.mkdir(parents=True, exist_ok=True)
    return Path(shutil.copy2(source, destination))
