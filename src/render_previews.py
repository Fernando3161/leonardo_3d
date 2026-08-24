"""Render high-contrast, repeatable inspection views for generated GLBs."""

from __future__ import annotations

import argparse
import logging
import math
from pathlib import Path

import numpy as np
import trimesh
from PIL import Image, ImageDraw


LOGGER = logging.getLogger(__name__)
IMAGE_SIZE = 900
MARGIN_RATIO = 0.07
BACKGROUND = (255, 255, 255)
LIGHT_DIRECTION = np.array((0.35, 0.70, 1.0), dtype=np.float64)
VIEW_ANGLES = {
    "front": 0.0,
    "left": 90.0,
    "back": 180.0,
    "right": -90.0,
    "three_quarter": -38.0,
}


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--mesh", type=Path, action="append", required=True)
    parser.add_argument("--output-dir", type=Path, required=True)
    return parser.parse_args()


def load_mesh(path: Path) -> trimesh.Trimesh:
    """Load a non-empty GLB as one mesh without altering its source file."""
    loaded = trimesh.load(path, force="mesh", process=False)
    if isinstance(loaded, trimesh.Scene):
        mesh = loaded.dump(concatenate=True)
    else:
        mesh = loaded
    if not isinstance(mesh, trimesh.Trimesh) or mesh.faces.size == 0:
        raise ValueError(f"Mesh has no renderable faces: {path}")
    return mesh


def normalized_geometry(mesh: trimesh.Trimesh) -> tuple[np.ndarray, np.ndarray]:
    """Place the tallest axis upright without dropping surface faces."""
    vertices = np.asarray(mesh.vertices, dtype=np.float64)
    faces = np.asarray(mesh.faces, dtype=np.int64)
    extents = vertices.max(axis=0) - vertices.min(axis=0)
    vertical_axis = int(np.argmax(extents))
    remaining_axes = [axis for axis in range(3) if axis != vertical_axis]
    horizontal_axes = sorted(remaining_axes, key=lambda axis: extents[axis], reverse=True)
    vertices = vertices[:, [horizontal_axes[0], vertical_axis, horizontal_axes[1]]]
    vertices -= (vertices.max(axis=0) + vertices.min(axis=0)) / 2.0
    scale = float(np.max(vertices.max(axis=0) - vertices.min(axis=0)))
    if scale <= 0:
        raise ValueError("Mesh has zero-size bounds.")
    return vertices / scale, faces


def camera_basis(angle_degrees: float) -> tuple[np.ndarray, np.ndarray, np.ndarray]:
    angle = math.radians(angle_degrees)
    forward = np.array((math.sin(angle), 0.0, math.cos(angle)), dtype=np.float64)
    forward /= np.linalg.norm(forward)
    up = np.array((0.0, 1.0, 0.0), dtype=np.float64)
    right = np.cross(up, forward)
    right /= np.linalg.norm(right)
    return right, up, forward


def project(vertices: np.ndarray, angle_degrees: float) -> tuple[np.ndarray, np.ndarray]:
    right, up, forward = camera_basis(angle_degrees)
    projected = np.column_stack((vertices @ right, vertices @ up, vertices @ forward))
    xy = projected[:, :2]
    xy_min, xy_max = xy.min(axis=0), xy.max(axis=0)
    extent = float(np.max(xy_max - xy_min))
    scale = IMAGE_SIZE * (1.0 - 2.0 * MARGIN_RATIO) / extent if extent else 1.0
    canvas = (xy - (xy_min + xy_max) / 2.0) * scale
    canvas[:, 0] += IMAGE_SIZE / 2.0
    canvas[:, 1] = IMAGE_SIZE / 2.0 - canvas[:, 1]
    return canvas, projected[:, 2]


def render_view(vertices: np.ndarray, faces: np.ndarray, angle_degrees: float) -> Image.Image:
    points, depth = project(vertices, angle_degrees)
    triangles = vertices[faces]
    normals = np.cross(triangles[:, 1] - triangles[:, 0], triangles[:, 2] - triangles[:, 0])
    lengths = np.linalg.norm(normals, axis=1, keepdims=True)
    normals = normals / np.maximum(lengths, 1e-12)
    light = LIGHT_DIRECTION / np.linalg.norm(LIGHT_DIRECTION)
    brightness = np.clip(normals @ light, -1.0, 1.0)
    # Ambient light keeps shadowed surfaces visible while preserving shape cues.
    shades = (100 + ((brightness + 1.0) / 2.0) * 135).round().astype(np.uint8)
    order = np.argsort(depth[faces].mean(axis=1))

    image = Image.new("RGB", (IMAGE_SIZE, IMAGE_SIZE), BACKGROUND)
    draw = ImageDraw.Draw(image)
    for face_index in order:
        shade = int(shades[face_index])
        draw.polygon([tuple(point) for point in points[faces[face_index]]], fill=(shade,) * 3)
    return image


def render_mesh(mesh_path: Path, output_dir: Path) -> list[Path]:
    """Render all required views beneath ``output_dir/<mesh-stem>``."""
    mesh = load_mesh(mesh_path)
    vertices, faces = normalized_geometry(mesh)
    mesh_output = output_dir / mesh_path.stem
    mesh_output.mkdir(parents=True, exist_ok=True)
    rendered: list[Path] = []
    for view_name, angle in VIEW_ANGLES.items():
        destination = mesh_output / f"{view_name}.png"
        render_view(vertices, faces, angle).save(destination, format="PNG")
        rendered.append(destination)
    LOGGER.info("Rendered %s view(s) for %s", len(rendered), mesh_path.name)
    return rendered


def main() -> int:
    logging.basicConfig(level=logging.INFO, format="%(levelname)s %(message)s")
    args = parse_args()
    for mesh_path in args.mesh:
        render_mesh(mesh_path, args.output_dir)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
