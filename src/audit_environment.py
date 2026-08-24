"""Audit the local automation environment and external ComfyUI runtime."""

from __future__ import annotations

import argparse
import hashlib
import importlib.metadata
import json
import shutil
import subprocess
import sys
from dataclasses import asdict, dataclass
from datetime import datetime
from pathlib import Path
from typing import Any, Sequence

import psutil
import requests
from PIL import Image

from src.launch_comfy import load_comfyui_root, project_root, runtime_directories

EXPECTED_MODEL = "hunyuan3d-dit-v2-mv_fp16.safetensors"
EXPECTED_MODEL_SHA256 = (
    "d36f5881bcdc56726b73e517cd444c13c60732431622da7268145355c8d38e9c"
)
REQUIRED_NODES = (
    "ImageOnlyCheckpointLoader",
    "LoadImage",
    "CLIPVisionEncode",
    "Hunyuan3Dv2ConditioningMultiView",
    "ModelSamplingAuraFlow",
    "EmptyLatentHunyuan3Dv2",
    "KSampler",
    "VAEDecodeHunyuan3D",
    "VoxelToMesh",
    "SaveGLB",
)
DIRECT_PACKAGES = ("requests", "PyYAML", "Pillow", "numpy", "psutil", "trimesh", "matplotlib")


@dataclass(frozen=True)
class Check:
    name: str
    status: str
    required: bool
    detail: str
    remediation: str | None = None


def add_check(
    checks: list[Check],
    name: str,
    passed: bool,
    required: bool,
    detail: str,
    remediation: str | None = None,
) -> None:
    checks.append(Check(name, "PASS" if passed else ("FAIL" if required else "WARN"), required, detail, remediation))


def run_json_command(command: list[str]) -> dict[str, Any]:
    completed = subprocess.run(command, capture_output=True, text=True, check=False, timeout=30)
    if completed.returncode:
        raise RuntimeError(completed.stderr.strip() or completed.stdout.strip())
    return json.loads(completed.stdout)


def git_state(comfyui_root: Path) -> dict[str, str]:
    repository = comfyui_root.parent
    commit = subprocess.run(
        ["git", "-C", str(repository), "rev-parse", "HEAD"],
        capture_output=True,
        text=True,
        check=True,
    ).stdout.strip()
    status = subprocess.run(
        ["git", "-C", str(repository), "status", "--short", "--branch"],
        capture_output=True,
        text=True,
        check=True,
    ).stdout.strip()
    return {"repository": str(repository), "commit": commit, "status": status}


def image_inventory(root: Path) -> list[dict[str, Any]]:
    prepared = root / "data" / "inputs" / "prepared"
    inventory: list[dict[str, Any]] = []
    for filename in ("front.png", "left.png", "back.png", "right.png"):
        path = prepared / filename
        result: dict[str, Any] = {"filename": filename, "path": str(path), "exists": path.is_file()}
        if path.is_file():
            with Image.open(path) as image:
                alpha = image.getchannel("A") if "A" in image.getbands() else None
                result.update(
                    {
                        "size": list(image.size),
                        "mode": image.mode,
                        "has_alpha": alpha is not None,
                        "bounds": list(alpha.getbbox()) if alpha and alpha.getbbox() else None,
                        "sha256": hashlib.sha256(path.read_bytes()).hexdigest(),
                    }
                )
        inventory.append(result)
    return inventory


def audit(args: argparse.Namespace) -> tuple[dict[str, Any], list[Check]]:
    root = project_root()
    checks: list[Check] = []
    report: dict[str, Any] = {
        "generated_at": datetime.now().astimezone().isoformat(timespec="seconds"),
        "project_root": str(root),
        "endpoint": args.api_url.rstrip("/"),
        "checks": [],
    }

    local_python = Path(sys.executable)
    add_check(checks, "local_python", local_python.is_file(), True, f"{sys.version.split()[0]} at {local_python}")
    packages: dict[str, str] = {}
    for package in DIRECT_PACKAGES:
        try:
            packages[package] = importlib.metadata.version(package)
        except importlib.metadata.PackageNotFoundError:
            packages[package] = "MISSING"
    missing_packages = [name for name, version in packages.items() if version == "MISSING"]
    add_check(
        checks,
        "local_direct_packages",
        not missing_packages,
        True,
        ", ".join(f"{name}=={version}" for name, version in packages.items()),
        "Run .venv\\Scripts\\python.exe -m pip install -r requirements.txt" if missing_packages else None,
    )
    report["local_python"] = {"executable": str(local_python), "version": sys.version.split()[0], "packages": packages}

    try:
        comfyui_root = load_comfyui_root(root)
        main_py = comfyui_root / "main.py"
        comfy_python = comfyui_root / "venv" / "Scripts" / "python.exe"
        model_path = comfyui_root / "models" / "checkpoints" / EXPECTED_MODEL
        report["comfyui"] = {
            "root": str(comfyui_root),
            "main_py": str(main_py),
            "python": str(comfy_python),
            "model_path": str(model_path),
        }
        add_check(checks, "comfyui_main", main_py.is_file(), True, str(main_py))
        add_check(checks, "comfyui_python", comfy_python.is_file(), True, str(comfy_python))
        add_check(checks, "hunyuan_model", model_path.is_file(), True, str(model_path))
        if model_path.is_file():
            report["comfyui"]["model_size_bytes"] = model_path.stat().st_size
            if args.hash_model:
                digest = hashlib.sha256(model_path.read_bytes()).hexdigest()
                report["comfyui"]["model_sha256"] = digest
                add_check(
                    checks,
                    "hunyuan_model_hash",
                    digest == EXPECTED_MODEL_SHA256,
                    True,
                    digest,
                    "Verify the installed model before replacing anything." if digest != EXPECTED_MODEL_SHA256 else None,
                )
        if comfy_python.is_file():
            try:
                torch_info = run_json_command(
                    [
                        str(comfy_python),
                        "-c",
                        "import json, torch; available=torch.cuda.is_available(); "
                        "properties=torch.cuda.get_device_properties(0) if available else None; "
                        "print(json.dumps({'torch':torch.__version__, 'cuda_available':available, "
                        "'cuda_version':torch.version.cuda, 'gpu':torch.cuda.get_device_name(0) if available else None, "
                        "'vram_bytes':properties.total_memory if properties else None}))",
                    ]
                )
                report["comfyui"]["torch"] = torch_info
                add_check(checks, "cuda", bool(torch_info["cuda_available"]), True, json.dumps(torch_info, sort_keys=True))
            except (RuntimeError, subprocess.SubprocessError, json.JSONDecodeError) as error:
                add_check(checks, "cuda", False, True, str(error), "Run the external ComfyUI interpreter torch check.")
        try:
            state = git_state(comfyui_root)
            report["comfyui"]["git"] = state
            add_check(checks, "comfyui_git", True, True, f"{state['commit']} {state['status']}")
        except (subprocess.SubprocessError, FileNotFoundError) as error:
            add_check(checks, "comfyui_git", False, True, str(error))
    except (FileNotFoundError, ValueError) as error:
        add_check(checks, "comfyui_configuration", False, True, str(error))
        comfyui_root = None

    runtime_paths = runtime_directories(root)
    writable: list[str] = []
    for directory in runtime_paths:
        probe = directory / ".write_probe"
        probe.write_text("ok\n", encoding="ascii")
        probe.unlink()
        writable.append(str(directory))
    report["runtime_directories"] = writable
    add_check(checks, "project_runtime_directories", True, True, ", ".join(writable))

    inputs = image_inventory(root)
    report["prepared_inputs"] = inputs
    invalid_inputs = [item["filename"] for item in inputs if not item.get("exists") or item.get("size") != [1024, 1024] or not item.get("has_alpha") or not item.get("bounds")]
    add_check(checks, "prepared_inputs", not invalid_inputs, True, "all canonical inputs valid" if not invalid_inputs else ", ".join(invalid_inputs))

    disk = shutil.disk_usage(root)
    report["free_disk_bytes"] = disk.free
    add_check(checks, "free_disk", disk.free > 0, True, f"{disk.free} bytes free")

    try:
        system_stats = requests.get(f"{args.api_url.rstrip('/')}/system_stats", timeout=args.timeout)
        system_stats.raise_for_status()
        object_info = requests.get(f"{args.api_url.rstrip('/')}/object_info", timeout=args.timeout)
        object_info.raise_for_status()
        node_types = set(object_info.json())
        missing_nodes = sorted(set(REQUIRED_NODES) - node_types)
        system_stats_payload = system_stats.json()
        command_args = system_stats_payload.get("system", {}).get("argv", [])
        expected_runtime_args = {
            "--input-directory": str(root / "data" / "comfy_input"),
            "--output-directory": str(root / "outputs" / "comfy"),
            "--temp-directory": str(root / ".cache" / "comfy_temp"),
        }
        reported_runtime_args = {
            option: command_args[command_args.index(option) + 1]
            for option in expected_runtime_args
            if option in command_args and command_args.index(option) + 1 < len(command_args)
        }
        runtime_args_match = reported_runtime_args == expected_runtime_args
        report["api"] = {
            "system_stats": system_stats_payload,
            "node_count": len(node_types),
            "missing_nodes": missing_nodes,
            "runtime_arguments": reported_runtime_args,
        }
        add_check(checks, "comfyui_api", True, True, f"{args.api_url.rstrip('/')} responds")
        add_check(
            checks,
            "project_runtime_arguments",
            runtime_args_match,
            True,
            json.dumps(reported_runtime_args, sort_keys=True),
            "Restart ComfyUI through launch_comfy.bat so it uses project-owned directories."
            if not runtime_args_match
            else None,
        )
        add_check(
            checks,
            "required_nodes",
            not missing_nodes,
            True,
            "all required nodes present" if not missing_nodes else ", ".join(missing_nodes),
            "Inspect the external ComfyUI installation; do not install or modify nodes automatically." if missing_nodes else None,
        )
    except requests.RequestException as error:
        report["api"] = {"error": str(error)}
        add_check(
            checks,
            "comfyui_api",
            False,
            args.require_api,
            str(error),
            "Start the server with launch_comfy.bat, then rerun the audit with --require-api.",
        )

    report["checks"] = [asdict(check) for check in checks]
    return report, checks


def render_markdown(report: dict[str, Any], checks: list[Check]) -> str:
    lines = ["# Environment Report", "", "## PHASE-3 - Environment audit", ""]
    lines.extend([f"- Generated: `{report['generated_at']}`", f"- Endpoint: `{report['endpoint']}`", "", "## Checks", ""])
    lines.extend(["| Check | Status | Required | Detail |", "|---|---|---|---|"])
    for check in checks:
        detail = check.detail.replace("|", "\\|")
        lines.append(f"| `{check.name}` | `{check.status}` | `{check.required}` | {detail} |")
    remediation = [check for check in checks if check.remediation]
    if remediation:
        lines.extend(["", "## Remediation", ""])
        lines.extend(f"- `{check.name}`: {check.remediation}" for check in remediation)
    return "\n".join(lines) + "\n"


def write_reports(root: Path, report: dict[str, Any], checks: list[Check]) -> None:
    docs_dir = root / "docs"
    docs_dir.mkdir(exist_ok=True)
    markdown_path = docs_dir / "environment_report.md"
    json_path = docs_dir / "environment_report.json"
    markdown_path.write_text(render_markdown(report, checks), encoding="utf-8")
    json_path.write_text(json.dumps(report, indent=2, sort_keys=True) + "\n", encoding="utf-8")


def parse_args(argv: Sequence[str] | None = None) -> argparse.Namespace:
    parser = argparse.ArgumentParser(description="Audit Leonardo's two-environment ComfyUI setup.")
    parser.add_argument("--api-url", default="http://127.0.0.1:8188")
    parser.add_argument("--timeout", type=float, default=15.0)
    parser.add_argument("--require-api", action="store_true", help="Treat an unavailable ComfyUI API as a required failure.")
    parser.add_argument("--hash-model", action="store_true", help="Calculate the full SHA256 of the installed checkpoint.")
    return parser.parse_args(argv)


def main(argv: Sequence[str] | None = None) -> int:
    args = parse_args(argv)
    report, checks = audit(args)
    write_reports(project_root(), report, checks)
    for check in checks:
        print(f"{check.status}: {check.name} - {check.detail}")
    return 1 if any(check.required and check.status == "FAIL" for check in checks) else 0


if __name__ == "__main__":
    raise SystemExit(main())
