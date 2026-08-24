"""Stage and run exactly one fixed Leonardo Hunyuan3D baseline."""

from __future__ import annotations

import argparse
import json
import logging
import shutil
import subprocess
import time
from datetime import datetime
from pathlib import Path
from typing import Any, Sequence

import trimesh
import yaml
import requests

from src.collect_outputs import copy_glb, find_glb_from_history
from src.comfy_client import ComfyClient
from src.launch_comfy import load_comfyui_root, project_root
from src.manifests import sha256_file, write_json, write_yaml
from src.naming import mesh_filename
from src.validate_workflow import validate_workflows


def create_run_directory(root: Path) -> Path:
    base = datetime.now().strftime("run_%Y%m%d_%H%M")
    for suffix in range(1, 100):
        name = base if suffix == 1 else f"{base}_{suffix:02d}"
        candidate = root / "outputs" / name
        try:
            candidate.mkdir(parents=True)
            return candidate
        except FileExistsError:
            continue
    raise RuntimeError("Could not allocate a unique run directory")


def stage_inputs(root: Path, sources: Sequence[str]) -> dict[str, dict[str, str]]:
    prepared = root / "data" / "inputs" / "prepared"
    staged = root / "data" / "comfy_input"
    staged.mkdir(parents=True, exist_ok=True)
    inventory: dict[str, dict[str, str]] = {}
    for view in sources:
        source = prepared / f"{view}.png"
        destination = staged / source.name
        if not source.is_file():
            raise FileNotFoundError(f"Missing prepared input: {source}")
        source_hash = sha256_file(source)
        shutil.copy2(source, destination)
        staged_hash = sha256_file(destination)
        if source_hash != staged_hash:
            raise RuntimeError(f"Staged input hash mismatch: {view}")
        inventory[view] = {"source": str(source), "staged": str(destination), "sha256": source_hash}
    return inventory


def validate_mesh(path: Path) -> dict[str, int]:
    scene = trimesh.load(path, force="scene")
    geometries = list(scene.geometry.values())
    vertices = sum(len(mesh.vertices) for mesh in geometries)
    faces = sum(len(mesh.faces) for mesh in geometries)
    if not geometries or vertices == 0 or faces == 0:
        raise RuntimeError(f"GLB has no non-empty mesh geometry: {path}")
    return {"geometry_count": len(geometries), "vertices": vertices, "faces": faces}


def external_metadata(root: Path) -> dict[str, Any]:
    comfy_root = load_comfyui_root(root)
    commit = subprocess.check_output(["git", "-C", str(comfy_root.parent), "rev-parse", "HEAD"], text=True).strip()
    model = comfy_root / "models" / "checkpoints" / "hunyuan3d-dit-v2-mv_fp16.safetensors"
    if not model.is_file():
        raise FileNotFoundError(f"Missing Hunyuan checkpoint: {model}")
    return {"root": str(comfy_root), "commit": commit, "model": str(model), "model_sha256": sha256_file(model)}


def runtime_metadata(api_url: str) -> dict[str, Any]:
    """Capture the live ComfyUI and CUDA state used for a submitted prompt."""
    response = requests.get(f"{api_url.rstrip('/')}/system_stats", timeout=30)
    response.raise_for_status()
    payload = response.json()
    return {"comfyui": payload.get("system", {}), "devices": payload.get("devices", [])}


def main(argv: Sequence[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Run exactly one fixed Leonardo baseline prompt.")
    parser.add_argument("--api-url", default="http://127.0.0.1:8188")
    parser.add_argument("--timeout-seconds", type=float, default=7200.0)
    args = parser.parse_args(argv)
    root = project_root()
    errors = validate_workflows(root, args.api_url)
    if errors:
        raise RuntimeError("Workflow validation failed: " + "; ".join(errors))
    with (root / "config" / "baseline.yaml").open(encoding="utf-8") as handle:
        baseline = yaml.safe_load(handle)
    run_dir = create_run_directory(root)
    for directory in ("submitted_workflows", "history", "logs", "meshes", "previews"):
        (run_dir / directory).mkdir()
    logging.basicConfig(filename=run_dir / "logs" / "run_baseline.log", level=logging.INFO, format="%(asctime)s %(levelname)s %(message)s")
    run_id = run_dir.name
    started_at = datetime.now().astimezone().isoformat(timespec="seconds")
    inputs = stage_inputs(root, baseline["sources"])
    engine = external_metadata(root)
    engine["runtime"] = runtime_metadata(args.api_url)
    workflow_path = root / "workflows" / "leonardo_hunyuan3d_2mv_api.json"
    prompt = json.loads(workflow_path.read_text(encoding="utf-8"))
    write_json(run_dir / "submitted_workflows" / workflow_path.name, prompt)
    manifest: dict[str, Any] = {"run_id": run_id, "batch_id": run_id, "timestamp": started_at, "status": "prepared", "inputs": inputs, "view_mapping": {view: f"{view}.png" for view in baseline["sources"]}, "engine": engine, "workflow": {"filename": workflow_path.name, "sha256": sha256_file(workflow_path)}, "parameters": baseline, "execution": {"prompt_id": None, "started_at": started_at, "ended_at": None, "duration_seconds": None}, "output": None}
    write_yaml(run_dir / "batch_manifest.yaml", manifest)
    client = ComfyClient(args.api_url)
    queued_at = time.monotonic()
    try:
        response = client.queue_prompt(prompt, run_id)
        prompt_id = str(response["prompt_id"])
        write_json(run_dir / "prompt_response.json", response)
        manifest["status"] = "queued"
        manifest["execution"]["prompt_id"] = prompt_id
        write_yaml(run_dir / "batch_manifest.yaml", manifest)
        history = client.poll_history(prompt_id, args.timeout_seconds)
        write_json(run_dir / "history" / f"{prompt_id}.json", history)
        status = history.get("status", {}).get("status_str")
        if status != "success":
            raise RuntimeError(f"ComfyUI history status was {status!r}: {history.get('status', {}).get('messages')}")
        source_glb = find_glb_from_history(history, root / "outputs" / "comfy")
        filename = mesh_filename(version=1, seed=baseline["seed"], steps=baseline["steps"], cfg=baseline["cfg"], latent_resolution=baseline["latent_resolution"], octree_resolution=baseline["octree_resolution"], threshold=baseline["threshold"])
        target_glb = copy_glb(source_glb, run_dir / "meshes" / filename)
        mesh_info = validate_mesh(target_glb)
        manifest["status"] = "success"
        manifest["execution"]["ended_at"] = datetime.now().astimezone().isoformat(timespec="seconds")
        manifest["execution"]["duration_seconds"] = round(time.monotonic() - queued_at, 3)
        manifest["output"] = {"comfy_glb": str(source_glb), "mesh": str(target_glb), "sha256": sha256_file(target_glb), "geometry": mesh_info}
        write_yaml(run_dir / "batch_manifest.yaml", manifest)
        logging.info("Baseline succeeded prompt_id=%s mesh=%s", prompt_id, target_glb)
        print(f"Baseline succeeded: {target_glb}")
        return 0
    except Exception as error:
        manifest["status"] = "failed"
        manifest["execution"]["ended_at"] = datetime.now().astimezone().isoformat(timespec="seconds")
        manifest["execution"]["duration_seconds"] = round(time.monotonic() - queued_at, 3)
        manifest["error"] = str(error)
        write_yaml(run_dir / "batch_manifest.yaml", manifest)
        logging.exception("Baseline failed")
        raise


if __name__ == "__main__":
    raise SystemExit(main())
