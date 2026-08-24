"""Create labeled, high-contrast comparison sheets from mesh preview folders."""

from __future__ import annotations

import argparse
import re
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont


VIEWS = ("front", "left", "back", "right", "three_quarter")
LABEL_PATTERN = re.compile(
    r"leonardo_(v\d+)_seed(\d+)_st(\d+)_cfg([\dpm]+)_lat(\d+)_oct(\d+)_thr([\dpm]+)$"
)
CELL_WIDTH = 290
CELL_HEIGHT = 255
HEADER_HEIGHT = 72
BACKGROUND = (28, 32, 31)
LABEL = (249, 245, 233)


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--preview-root", type=Path, required=True)
    parser.add_argument("--mesh", type=Path, action="append", required=True)
    parser.add_argument("--output", type=Path, required=True)
    return parser.parse_args()


def label_for_mesh(mesh_path: Path) -> str:
    match = LABEL_PATTERN.fullmatch(mesh_path.stem)
    if not match:
        return mesh_path.stem
    version, seed, steps, cfg, latent, octree, threshold = match.groups()
    return f"{version} | seed {seed} | st {steps} | cfg {cfg} | oct {octree} | thr {threshold}"


def text_size(draw: ImageDraw.ImageDraw, text: str, font: ImageFont.ImageFont) -> tuple[int, int]:
    bounding_box = draw.textbbox((0, 0), text, font=font)
    return bounding_box[2] - bounding_box[0], bounding_box[3] - bounding_box[1]


def build_contact_sheet(preview_root: Path, mesh_paths: list[Path], output: Path) -> Path:
    font = ImageFont.load_default()
    width = CELL_WIDTH * len(VIEWS)
    height = HEADER_HEIGHT + (CELL_HEIGHT * len(mesh_paths))
    canvas = Image.new("RGB", (width, height), BACKGROUND)
    draw = ImageDraw.Draw(canvas)
    for column, view in enumerate(VIEWS):
        label = view.replace("_", " ").upper()
        text_width, _ = text_size(draw, label, font)
        draw.text(((column * CELL_WIDTH) + (CELL_WIDTH - text_width) // 2, 11), label, fill=LABEL, font=font)

    for row, mesh_path in enumerate(mesh_paths):
        y = HEADER_HEIGHT + (row * CELL_HEIGHT)
        draw.rectangle((0, y, width, y + 18), fill=(70, 76, 70))
        draw.text((8, y + 3), label_for_mesh(mesh_path), fill=LABEL, font=font)
        preview_dir = preview_root / mesh_path.stem
        for column, view in enumerate(VIEWS):
            preview_path = preview_dir / f"{view}.png"
            if not preview_path.is_file():
                raise FileNotFoundError(f"Missing preview: {preview_path}")
            with Image.open(preview_path) as source:
                image = source.convert("RGB")
                image.thumbnail((CELL_WIDTH, CELL_HEIGHT - 22), Image.Resampling.LANCZOS)
                x = (column * CELL_WIDTH) + (CELL_WIDTH - image.width) // 2
                canvas.paste(image, (x, y + 20))
    output.parent.mkdir(parents=True, exist_ok=True)
    canvas.save(output, format="PNG")
    return output


def main() -> int:
    args = parse_args()
    build_contact_sheet(args.preview_root, args.mesh, args.output)
    print(f"Wrote contact sheet: {args.output}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
