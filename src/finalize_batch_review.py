"""Create previews, defect overlays, metrics, and a mini-report for one batch."""

from __future__ import annotations

import argparse
from pathlib import Path
from typing import Any

from src.build_contact_sheet import build_contact_sheet
from src.manifests import atomic_write_text, write_json
from src.mesh_quality import inspect_mesh_quality
from src.render_defect_overlay import render_review_assets


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--run-dir", type=Path, required=True)
    parser.add_argument("--reference-mesh", type=Path, required=True)
    parser.add_argument("--appearance-winner", default="Pending visual review")
    parser.add_argument("--skip-renders", action="store_true")
    return parser.parse_args()


def defect_key(record: dict[str, Any]) -> tuple[float, ...]:
    quality = record["quality"]
    return (
        quality["boundary_edges"],
        quality["boundary_length"],
        quality["nonmanifold_edges_per_100k_faces"],
        quality["degenerate_faces"],
    )


def report_text(records: list[dict[str, Any]], appearance_winner: str) -> str:
    submitted = [record for record in records if not record["is_reference"]]
    technical_winner = min(submitted, key=defect_key)
    rows = []
    for record in records:
        quality = record["quality"]
        rows.append(
            f"| `{record['mesh']}` | {quality['faces']} | {quality['boundary_edges']} | "
            f"{quality['boundary_length']:.6f} | {quality['nonmanifold_edges']} | "
            f"{quality['nonmanifold_edges_per_100k_faces']:.2f} | {quality['degenerate_faces']} | "
            f"{quality['watertight']} | {quality['winding_consistent']} |"
        )
    return "\n".join(
        [
            "# Batch Defect Mini-Report",
            "",
            "## Winners",
            "",
            f"- Appearance winner: `{appearance_winner}`.",
            f"- Lowest measurable defects: `{technical_winner['mesh']}`. Ranking prioritizes fewer open boundary edges, then shorter total boundary length, lower non-manifold edge rate, and fewer degenerate faces.",
            "",
            "## Measured Defects",
            "",
            "| Mesh | Faces | Open edges | Open length | Non-manifold edges | Non-manifold / 100k faces | Degenerate faces | Watertight | Winding consistent |",
            "| --- | ---: | ---: | ---: | ---: | ---: | ---: | --- | --- |",
            *rows,
            "",
            "Red overlay images mark open boundary edges only. Non-manifold edges and inconsistent winding are recorded numerically and require downstream mesh repair. No result in this batch is print-ready without repair and slicer validation.",
        ]
    )


def finalize_batch_review(
    run_dir: Path,
    reference_mesh: Path,
    appearance_winner: str,
    skip_renders: bool,
) -> Path:
    run_dir = run_dir.resolve()
    reference_mesh = reference_mesh.resolve()
    candidates = sorted((run_dir / "meshes").glob("*.glb"))
    if not candidates:
        raise FileNotFoundError(f"No GLBs found in {run_dir / 'meshes'}")
    all_meshes = [reference_mesh, *candidates]
    if not skip_renders:
        for mesh in all_meshes:
            render_review_assets(mesh, run_dir / "previews", run_dir / "defect_overlays")
        build_contact_sheet(run_dir / "previews", all_meshes, run_dir / "contact_sheet.png")
    records = [
        {"mesh": mesh.name, "path": str(mesh), "is_reference": mesh == reference_mesh, "quality": inspect_mesh_quality(mesh)}
        for mesh in all_meshes
    ]
    write_json(run_dir / "defect_metrics.json", {"records": records})
    report_path = run_dir / "defect_report.md"
    atomic_write_text(report_path, report_text(records, appearance_winner))
    return report_path


def main() -> int:
    args = parse_args()
    report = finalize_batch_review(args.run_dir, args.reference_mesh, args.appearance_winner, args.skip_renders)
    print(f"Wrote defect report: {report}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
