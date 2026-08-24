"""Inspect GLB topology defects without modifying the source mesh."""

from __future__ import annotations

from pathlib import Path

import numpy as np

from src.render_previews import load_mesh


def edge_incidence(faces: np.ndarray) -> tuple[np.ndarray, np.ndarray]:
    """Return unique undirected edges and the number of incident faces."""
    edges = np.concatenate((faces[:, (0, 1)], faces[:, (1, 2)], faces[:, (2, 0)]))
    edges.sort(axis=1)
    return np.unique(edges, axis=0, return_counts=True)


def boundary_edges(faces: np.ndarray) -> np.ndarray:
    """Return each undirected edge used by precisely one face."""
    edges, counts = edge_incidence(faces)
    return edges[counts == 1]


def inspect_mesh_quality(path: Path) -> dict[str, int | float | bool]:
    """Measure topology signals used for reproducible defect comparison."""
    mesh = load_mesh(path)
    vertices = np.asarray(mesh.vertices, dtype=np.float64)
    faces = np.asarray(mesh.faces, dtype=np.int64)
    unique_edges, counts = edge_incidence(faces)
    boundaries = unique_edges[counts == 1]
    nonmanifold = unique_edges[counts > 2]
    boundary_lengths = (
        np.linalg.norm(vertices[boundaries[:, 0]] - vertices[boundaries[:, 1]], axis=1)
        if len(boundaries)
        else np.array([], dtype=np.float64)
    )
    triangles = vertices[faces]
    areas = np.linalg.norm(
        np.cross(triangles[:, 1] - triangles[:, 0], triangles[:, 2] - triangles[:, 0]),
        axis=1,
    ) / 2.0
    face_count = len(faces)
    return {
        "vertices": len(vertices),
        "faces": face_count,
        "boundary_edges": len(boundaries),
        "boundary_length": round(float(boundary_lengths.sum()), 8),
        "max_boundary_edge": round(float(boundary_lengths.max()) if len(boundary_lengths) else 0.0, 8),
        "nonmanifold_edges": len(nonmanifold),
        "nonmanifold_edges_per_100k_faces": round((len(nonmanifold) / face_count) * 100_000, 4),
        "degenerate_faces": int((areas <= 1e-12).sum()),
        "watertight": bool(mesh.is_watertight),
        "winding_consistent": bool(mesh.is_winding_consistent),
    }
