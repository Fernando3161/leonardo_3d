"""Validate Leonardo's Hunyuan3D-2mv workflows without submitting a prompt."""

from __future__ import annotations

import argparse
import json
import re
from pathlib import Path
from typing import Any, Sequence

import requests
import yaml

from src.launch_comfy import project_root

CHECKPOINT = "hunyuan3d-dit-v2-mv_fp16.safetensors"
REQUIRED_TYPES = {
    "1": "ImageOnlyCheckpointLoader", "2": "LoadImage", "3": "LoadImage",
    "4": "LoadImage", "5": "LoadImage", "6": "CLIPVisionEncode",
    "7": "CLIPVisionEncode", "8": "CLIPVisionEncode", "9": "CLIPVisionEncode",
    "10": "Hunyuan3Dv2ConditioningMultiView", "11": "ModelSamplingAuraFlow",
    "12": "EmptyLatentHunyuan3Dv2", "13": "KSampler",
    "14": "VAEDecodeHunyuan3D", "15": "VoxelToMesh", "16": "SaveGLB",
}
VIEW_NODES = {"front": "2", "left": "3", "back": "4", "right": "5"}
MUTATION_PATHS = {
    "auraflow_shift": ("11", "shift"), "latent_resolution": ("12", "resolution"),
    "latent_batch_size": ("12", "batch_size"), "seed": ("13", "seed"),
    "steps": ("13", "steps"), "cfg": ("13", "cfg"),
    "sampler": ("13", "sampler_name"), "scheduler": ("13", "scheduler"),
    "denoise": ("13", "denoise"), "num_chunks": ("14", "num_chunks"),
    "octree_resolution": ("14", "octree_resolution"),
    "mesh_algorithm": ("15", "algorithm"), "threshold": ("15", "threshold"),
}
EXPECTED_LINKS = {
    ("6", "clip_vision"): ("1", 1), ("7", "clip_vision"): ("1", 1),
    ("8", "clip_vision"): ("1", 1), ("9", "clip_vision"): ("1", 1),
    ("6", "image"): ("2", 0), ("7", "image"): ("3", 0),
    ("8", "image"): ("4", 0), ("9", "image"): ("5", 0),
    ("10", "front"): ("6", 0), ("10", "left"): ("7", 0),
    ("10", "back"): ("8", 0), ("10", "right"): ("9", 0),
    ("11", "model"): ("1", 0), ("13", "model"): ("11", 0),
    ("13", "positive"): ("10", 0), ("13", "negative"): ("10", 1),
    ("13", "latent_image"): ("12", 0), ("14", "samples"): ("13", 0),
    ("14", "vae"): ("1", 2), ("15", "voxel"): ("14", 0),
    ("16", "mesh"): ("15", 0),
}
EXPECTED_UI_LINKS = {
    (1, 1, 1, 6, 0), (2, 1, 1, 7, 0), (3, 1, 1, 8, 0), (4, 1, 1, 9, 0),
    (5, 2, 0, 6, 1), (6, 3, 0, 7, 1), (7, 4, 0, 8, 1), (8, 5, 0, 9, 1),
    (9, 6, 0, 10, 0), (10, 7, 0, 10, 1), (11, 8, 0, 10, 2), (12, 9, 0, 10, 3),
    (13, 1, 0, 11, 0), (14, 11, 0, 13, 0), (15, 10, 0, 13, 1),
    (16, 10, 1, 13, 2), (17, 12, 0, 13, 3), (18, 13, 0, 14, 0),
    (19, 1, 2, 14, 1), (20, 14, 0, 15, 0), (21, 15, 0, 16, 0),
}


def load_json(path: Path) -> Any:
    return json.loads(path.read_text(encoding="utf-8"))


def validate_api(api: dict[str, Any], baseline: dict[str, Any]) -> list[str]:
    errors: list[str] = []
    if set(api) != set(REQUIRED_TYPES):
        errors.append("API workflow node IDs do not match the canonical 16-node graph.")
    for node_id, node_type in REQUIRED_TYPES.items():
        if api.get(node_id, {}).get("class_type") != node_type:
            errors.append(f"Node {node_id} must be {node_type}.")
    workflow_text = json.dumps(api)
    if re.search(r"(?i)\b[a-z]:[\\/]", workflow_text):
        errors.append("API workflow contains an absolute path.")
    inputs = {node_id: node.get("inputs", {}) for node_id, node in api.items()}
    if inputs.get("1", {}).get("ckpt_name") != CHECKPOINT:
        errors.append("Incorrect ImageOnlyCheckpointLoader checkpoint.")
    for view, node_id in VIEW_NODES.items():
        if inputs.get(node_id, {}).get("image") != f"{view}.png":
            errors.append(f"{view} must map to {node_id}.inputs.image.")
    for node_id in ("6", "7", "8", "9"):
        if inputs.get(node_id, {}).get("crop") != "none":
            errors.append(f"Node {node_id} must use CLIP crop 'none'.")
    for (node_id, input_name), source in EXPECTED_LINKS.items():
        if inputs.get(node_id, {}).get(input_name) != list(source):
            errors.append(f"{node_id}.inputs.{input_name} has an invalid link.")
    for parameter, (node_id, input_name) in MUTATION_PATHS.items():
        if inputs.get(node_id, {}).get(input_name) != baseline.get(parameter):
            errors.append(f"Baseline {parameter} must map to {node_id}.inputs.{input_name}.")
    if inputs.get("16", {}).get("filename_prefix") != "mesh/leonardo":
        errors.append("SaveGLB must use the Leonardo output prefix.")
    return errors


def validate_ui(ui: dict[str, Any], api: dict[str, Any]) -> list[str]:
    errors: list[str] = []
    nodes = {str(node.get("id")): node for node in ui.get("nodes", [])}
    if set(nodes) != set(REQUIRED_TYPES):
        errors.append("UI workflow node IDs do not match the API workflow.")
        return errors
    for node_id, node_type in REQUIRED_TYPES.items():
        if nodes[node_id].get("type") != node_type:
            errors.append(f"UI node {node_id} must be {node_type}.")
    widget_values = {
        "1": [api["1"]["inputs"]["ckpt_name"]],
        "2": ["front.png", "image"], "3": ["left.png", "image"],
        "4": ["back.png", "image"], "5": ["right.png", "image"],
        "6": ["none"], "7": ["none"], "8": ["none"], "9": ["none"],
        "10": [], "11": [api["11"]["inputs"]["shift"]],
        "12": [api["12"]["inputs"]["resolution"], api["12"]["inputs"]["batch_size"]],
        "13": [api["13"]["inputs"][key] for key in ("seed", "control_after_generate", "steps", "cfg", "sampler_name", "scheduler", "denoise") if key in api["13"]["inputs"]],
        "14": [api["14"]["inputs"]["num_chunks"], api["14"]["inputs"]["octree_resolution"]],
        "15": [api["15"]["inputs"]["algorithm"], api["15"]["inputs"]["threshold"]],
        "16": [api["16"]["inputs"]["filename_prefix"]],
    }
    widget_values["13"] = [api["13"]["inputs"]["seed"], "fixed", api["13"]["inputs"]["steps"], api["13"]["inputs"]["cfg"], api["13"]["inputs"]["sampler_name"], api["13"]["inputs"]["scheduler"], api["13"]["inputs"]["denoise"]]
    for node_id, expected in widget_values.items():
        if nodes[node_id].get("widgets_values") != expected:
            errors.append(f"UI node {node_id} widgets do not match API settings.")
    links = {tuple(link) for link in ui.get("links", [])}
    link_routes = {link[:5] for link in links}
    if link_routes != EXPECTED_UI_LINKS or ui.get("last_link_id") != 21:
        errors.append("UI workflow links do not match the canonical 21-link graph.")
    for link_id, source_node, source_slot, target_node, target_slot in EXPECTED_UI_LINKS:
        source_outputs = nodes[str(source_node)].get("outputs", [])
        target_inputs = nodes[str(target_node)].get("inputs", [])
        if link_id not in (source_outputs[source_slot].get("links") or []):
            errors.append(f"UI link {link_id} is absent from source node {source_node}.")
        if target_inputs[target_slot].get("link") != link_id:
            errors.append(f"UI link {link_id} is absent from target node {target_node}.")
    return errors


def validate_live(api: dict[str, Any], api_url: str) -> list[str]:
    try:
        object_info = requests.get(f"{api_url.rstrip('/')}/object_info", timeout=15).json()
    except requests.RequestException as error:
        return [f"Unable to query live ComfyUI node schemas: {error}"]
    errors: list[str] = []
    for node in api.values():
        node_type = node["class_type"]
        schema = object_info.get(node_type)
        if schema is None:
            errors.append(f"Live ComfyUI is missing node class {node_type}.")
            continue
        allowed = set(schema.get("input", {}).get("required", {})) | set(schema.get("input", {}).get("optional", {}))
        unknown = sorted(set(node["inputs"]) - allowed)
        if unknown:
            errors.append(f"{node_type} has unknown live inputs: {', '.join(unknown)}.")
    checkpoint_options = object_info["ImageOnlyCheckpointLoader"]["input"]["required"]["ckpt_name"][0]
    if CHECKPOINT not in checkpoint_options:
        errors.append("Live ComfyUI does not expose the required Hunyuan checkpoint.")
    return errors


def validate_workflows(root: Path, live_api_url: str | None = None) -> list[str]:
    workflows = root / "workflows"
    api = load_json(workflows / "leonardo_hunyuan3d_2mv_api.json")
    ui = load_json(workflows / "leonardo_hunyuan3d_2mv_ui.json")
    with (root / "config" / "baseline.yaml").open(encoding="utf-8") as handle:
        baseline = yaml.safe_load(handle)
    errors = validate_api(api, baseline) + validate_ui(ui, api)
    mutation_doc = (root / "docs" / "workflow_mutation_paths.md").read_text(encoding="utf-8")
    for parameter, (node_id, input_name) in MUTATION_PATHS.items():
        path = f"{node_id}.inputs.{input_name}"
        if mutation_doc.count(path) != 1:
            errors.append(f"Mutation path {path} must be documented exactly once.")
    if live_api_url:
        errors.extend(validate_live(api, live_api_url))
    return errors


def main(argv: Sequence[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Validate Leonardo Hunyuan3D-2mv workflows without queueing them.")
    parser.add_argument("--api-url", default="", help="Optional live ComfyUI URL for node-schema validation.")
    args = parser.parse_args(argv)
    errors = validate_workflows(project_root(), args.api_url or None)
    if errors:
        print("Workflow validation failed:")
        for error in errors:
            print(f"- {error}")
        return 1
    print("Workflow validation passed. No prompt was submitted.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
