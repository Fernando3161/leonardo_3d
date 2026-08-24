"""Render red overlays for the open boundary edges of a GLB mesh."""

from __future__ import annotations

import argparse
import logging
from pathlib import Path

from PIL import ImageDraw

from src.mesh_quality import boundary_edges
from src.render_previews import VIEW_ANGLES, load_mesh, normalized_geometry, project, render_view


LOGGER = logging.getLogger(__name__)
BOUNDARY_COLOR = (220, 35, 30)
BOUNDARY_WIDTH = 4


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--mesh", type=Path, required=True)
    parser.add_argument("--output-dir", type=Path, required=True)
    return parser.parse_args()


def render_boundary_overlays(mesh_path: Path, output_dir: Path) -> tuple[list[Path], int]:
    """Render inspection views with open mesh boundaries marked in red."""
    mesh = load_mesh(mesh_path)
    vertices, faces = normalized_geometry(mesh)
    boundaries = boundary_edges(faces)
    mesh_output = output_dir / mesh_path.stem
    mesh_output.mkdir(parents=True, exist_ok=True)
    rendered: list[Path] = []
    for view_name, angle in VIEW_ANGLES.items():
        image = render_view(vertices, faces, angle)
        points, _ = project(vertices, angle)
        draw = ImageDraw.Draw(image)
        for start, end in boundaries:
            draw.line((tuple(points[start]), tuple(points[end])), fill=BOUNDARY_COLOR, width=BOUNDARY_WIDTH)
        destination = mesh_output / f"boundary_{view_name}.png"
        image.save(destination, format="PNG")
        rendered.append(destination)
    LOGGER.info("Rendered %s boundary overlays with %s open edge(s)", len(rendered), len(boundaries))
    return rendered, len(boundaries)


def render_review_assets(
    mesh_path: Path,
    preview_dir: Path,
    overlay_dir: Path,
) -> tuple[list[Path], list[Path], int]:
    """Render normal previews and red boundary overlays from one mesh traversal."""
    mesh = load_mesh(mesh_path)
    vertices, faces = normalized_geometry(mesh)
    boundaries = boundary_edges(faces)
    preview_output = preview_dir / mesh_path.stem
    overlay_output = overlay_dir / mesh_path.stem
    preview_output.mkdir(parents=True, exist_ok=True)
    overlay_output.mkdir(parents=True, exist_ok=True)
    previews: list[Path] = []
    overlays: list[Path] = []
    for view_name, angle in VIEW_ANGLES.items():
        image = render_view(vertices, faces, angle)
        preview_path = preview_output / f"{view_name}.png"
        image.save(preview_path, format="PNG")
        previews.append(preview_path)
        overlay = image.copy()
        points, _ = project(vertices, angle)
        draw = ImageDraw.Draw(overlay)
        for start, end in boundaries:
            draw.line((tuple(points[start]), tuple(points[end])), fill=BOUNDARY_COLOR, width=BOUNDARY_WIDTH)
        overlay_path = overlay_output / f"boundary_{view_name}.png"
        overlay.save(overlay_path, format="PNG")
        overlays.append(overlay_path)
    LOGGER.info("Rendered %s previews and overlays with %s open edge(s)", len(previews), len(boundaries))
    return previews, overlays, len(boundaries)


def main() -> int:
    logging.basicConfig(level=logging.INFO, format="%(levelname)s %(message)s")
    args = parse_args()
    _, count = render_boundary_overlays(args.mesh, args.output_dir)
    print(f"Open boundary edges: {count}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
