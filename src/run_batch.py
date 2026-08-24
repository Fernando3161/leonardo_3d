"""Plan and sequentially execute controlled one-factor Hunyuan experiments."""

from __future__ import annotations

import argparse
import copy
import csv
import io
import json
import logging
import time
from datetime import datetime
from pathlib import Path
from typing import Any, Sequence

import yaml

from src.collect_outputs import copy_glb, find_glb_from_history
from src.comfy_client import ComfyClient
from src.manifests import atomic_write_text, sha256_file, write_json, write_yaml
from src.mesh_quality import inspect_mesh_quality
from src.naming import mesh_filename
from src.run_baseline import create_run_directory, external_metadata, runtime_metadata, stage_inputs, validate_mesh
from src.validate_workflow import MUTATION_PATHS, validate_workflows


def read_yaml(path: Path) -> dict[str, Any]:
    with path.open(encoding="utf-8") as handle:
        return yaml.safe_load(handle)


def plan_jobs(baseline: dict[str, Any], experiments: dict[str, Any]) -> list[dict[str, Any]]:
    jobs: list[dict[str, Any]] = []
    for family in experiments["families"]:
        parameter = family["parameter"]
        if parameter not in MUTATION_PATHS:
            raise ValueError(f"Unsupported experiment parameter: {parameter}")
        for value in family["values"]:
            parameters = copy.deepcopy(baseline)
            parameters[parameter] = value
            jobs.append({"family": family["id"], "parameter": parameter, "value": value, "parameters": parameters, "action": "reuse_baseline" if value == baseline[parameter] else "submit"})
    return jobs


def summary_text(jobs: list[dict[str, Any]]) -> str:
    return "\n".join(f"{job['family']}: {job['parameter']}={job['value']} -> {job['action']}" for job in jobs)


def write_summary(path: Path, rows: list[dict[str, Any]]) -> None:
    fields = ["job_id", "family", "parameter", "value", "action", "status", "duration_seconds", "prompt_id", "mesh_path", "error"]
    output = io.StringIO()
    writer = csv.DictWriter(output, fieldnames=fields)
    writer.writeheader()
    writer.writerows(rows)
    atomic_write_text(path, output.getvalue())


def mutate_prompt(prompt: dict[str, Any], parameters: dict[str, Any]) -> dict[str, Any]:
    mutated = copy.deepcopy(prompt)
    for parameter, (node_id, input_name) in MUTATION_PATHS.items():
        mutated[node_id]["inputs"][input_name] = parameters[parameter]
    return mutated


def main(argv: Sequence[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Plan or execute Leonardo controlled batches.")
    parser.add_argument("--execute", action="store_true", help="Queue the planned non-baseline jobs sequentially.")
    parser.add_argument("--continue-on-error", action="store_true")
    parser.add_argument("--api-url", default="http://127.0.0.1:8188")
    parser.add_argument("--timeout-seconds", type=float, default=7200.0)
    parser.add_argument(
        "--baseline-config",
        type=Path,
        default=Path("config/baseline.yaml"),
        help="Baseline parameter YAML, relative to the project root by default.",
    )
    parser.add_argument(
        "--experiments-config",
        type=Path,
        default=Path("config/experiments.yaml"),
        help="One-factor experiment YAML, relative to the project root by default.",
    )
    parser.add_argument(
        "--reference-mesh",
        type=Path,
        default=None,
        help="Existing mesh to record as the visual reference for this batch.",
    )
    args = parser.parse_args(argv)
    root = Path(__file__).resolve().parents[1]
    baseline_path = args.baseline_config if args.baseline_config.is_absolute() else root / args.baseline_config
    experiments_path = args.experiments_config if args.experiments_config.is_absolute() else root / args.experiments_config
    baseline = read_yaml(baseline_path)
    jobs = plan_jobs(baseline, read_yaml(experiments_path))
    print(summary_text(jobs))
    if not args.execute:
        print(f"Dry run: {sum(job['action'] == 'submit' for job in jobs)} prompts would be submitted.")
        return 0
    errors = validate_workflows(root, args.api_url)
    if errors:
        raise RuntimeError("Workflow validation failed: " + "; ".join(errors))
    default_reference_manifest = read_yaml(root / "outputs" / "run_20260824_1817" / "batch_manifest.yaml")
    reference_mesh = args.reference_mesh or Path(default_reference_manifest["output"]["mesh"])
    reference_mesh = reference_mesh if reference_mesh.is_absolute() else root / reference_mesh
    if not reference_mesh.is_file():
        raise FileNotFoundError(f"Reference mesh does not exist: {reference_mesh}")
    run_dir = create_run_directory(root)
    for directory in ("submitted_workflows", "history", "logs", "meshes", "previews", "job_manifests"):
        (run_dir / directory).mkdir()
    logging.basicConfig(filename=run_dir / "logs" / "run_batch.log", level=logging.INFO, format="%(asctime)s %(levelname)s %(message)s")
    inputs = stage_inputs(root, baseline["sources"])
    engine = external_metadata(root)
    engine["runtime"] = runtime_metadata(args.api_url)
    template_path = root / "workflows" / "leonardo_hunyuan3d_2mv_api.json"
    template = json.loads(template_path.read_text(encoding="utf-8"))
    batch_manifest: dict[str, Any] = {"run_id": run_dir.name, "batch_id": run_dir.name, "timestamp": datetime.now().astimezone().isoformat(timespec="seconds"), "status": "running", "baseline_parameters": baseline, "baseline_reference": {"run_id": reference_mesh.parents[1].name, "mesh": str(reference_mesh), "sha256": sha256_file(reference_mesh)}, "inputs": inputs, "engine": engine, "workflow": {"filename": template_path.name, "sha256": sha256_file(template_path)}, "jobs": jobs}
    write_yaml(run_dir / "batch_manifest.yaml", batch_manifest)
    rows: list[dict[str, Any]] = []
    client = ComfyClient(args.api_url)
    version = 2
    for index, job in enumerate(jobs, start=1):
        job_id = f"{index:02d}_{job['family']}_{job['parameter']}_{str(job['value']).replace('.', 'p')}"
        row = {"job_id": job_id, "family": job["family"], "parameter": job["parameter"], "value": job["value"], "action": job["action"], "status": "", "duration_seconds": "", "prompt_id": "", "mesh_path": "", "error": ""}
        if job["action"] == "reuse_baseline":
            row.update({"status": "REUSED_BASELINE", "mesh_path": str(reference_mesh)})
            rows.append(row)
            write_summary(run_dir / "batch_summary.csv", rows)
            continue
        prompt = mutate_prompt(template, job["parameters"])
        write_json(run_dir / "submitted_workflows" / f"{job_id}.json", prompt)
        started = time.monotonic()
        job_manifest: dict[str, Any] = {"job_id": job_id, "parameters": job["parameters"], "status": "prepared", "prompt_id": None}
        write_yaml(run_dir / "job_manifests" / f"{job_id}.yaml", job_manifest)
        try:
            response = client.queue_prompt(prompt, f"{run_dir.name}_{job_id}")
            prompt_id = str(response["prompt_id"])
            write_json(run_dir / "history" / f"{job_id}_response.json", response)
            job_manifest.update({"status": "queued", "prompt_id": prompt_id})
            write_yaml(run_dir / "job_manifests" / f"{job_id}.yaml", job_manifest)
            history = client.poll_history(prompt_id, args.timeout_seconds)
            write_json(run_dir / "history" / f"{job_id}_{prompt_id}.json", history)
            if history.get("status", {}).get("status_str") != "success":
                raise RuntimeError(str(history.get("status", {}).get("messages")))
            source = find_glb_from_history(history, root / "outputs" / "comfy")
            params = job["parameters"]
            mesh = copy_glb(source, run_dir / "meshes" / mesh_filename(version=version, seed=params["seed"], steps=params["steps"], cfg=params["cfg"], latent_resolution=params["latent_resolution"], octree_resolution=params["octree_resolution"], threshold=params["threshold"]))
            version += 1
            geometry = validate_mesh(mesh)
            quality = inspect_mesh_quality(mesh)
            duration = round(time.monotonic() - started, 3)
            job_manifest.update({"status": "success", "duration_seconds": duration, "output": {"comfy_glb": str(source), "mesh": str(mesh), "sha256": sha256_file(mesh), "geometry": geometry, "quality": quality}})
            write_yaml(run_dir / "job_manifests" / f"{job_id}.yaml", job_manifest)
            row.update({"status": "SUCCESS", "duration_seconds": duration, "prompt_id": prompt_id, "mesh_path": str(mesh)})
        except Exception as error:
            duration = round(time.monotonic() - started, 3)
            job_manifest.update({"status": "failed", "duration_seconds": duration, "error": str(error)})
            write_yaml(run_dir / "job_manifests" / f"{job_id}.yaml", job_manifest)
            row.update({"status": "FAILED", "duration_seconds": duration, "error": str(error)})
            rows.append(row)
            write_summary(run_dir / "batch_summary.csv", rows)
            if not args.continue_on_error:
                batch_manifest["status"] = "failed"
                batch_manifest["error"] = str(error)
                write_yaml(run_dir / "batch_manifest.yaml", batch_manifest)
                raise
        rows.append(row)
        write_summary(run_dir / "batch_summary.csv", rows)
    batch_manifest["status"] = "success" if all(row["status"] in ("SUCCESS", "REUSED_BASELINE") for row in rows) else "completed_with_failures"
    batch_manifest["rows"] = rows
    write_yaml(run_dir / "batch_manifest.yaml", batch_manifest)
    print(f"Batch completed: {run_dir}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
