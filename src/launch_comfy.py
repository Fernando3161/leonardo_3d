"""Launch the external ComfyUI runtime with Leonardo-owned runtime paths."""

from __future__ import annotations

import argparse
import subprocess
import sys
from pathlib import Path
from typing import Sequence

import yaml


def project_root() -> Path:
    """Return the repository root without depending on the current directory."""
    return Path(__file__).resolve().parents[1]


def load_comfyui_root(root: Path) -> Path:
    """Read the external ComfyUI root from local-only configuration."""
    config_path = root / "config" / "local_paths.yaml"
    if not config_path.is_file():
        raise FileNotFoundError(
            f"Missing local configuration: {config_path}. "
            "Copy config/local_paths.example.yaml and set comfyui_root."
        )

    with config_path.open("r", encoding="utf-8") as handle:
        data = yaml.safe_load(handle) or {}

    configured_path = data.get("comfyui_root")
    if not configured_path:
        raise ValueError(f"Missing comfyui_root in {config_path}")
    return Path(str(configured_path)).expanduser().resolve()


def runtime_directories(root: Path) -> tuple[Path, Path, Path]:
    """Create and return project-owned input, output, and temporary paths."""
    directories = (
        root / "data" / "comfy_input",
        root / "outputs" / "comfy",
        root / ".cache" / "comfy_temp",
    )
    for directory in directories:
        directory.mkdir(parents=True, exist_ok=True)
    return directories


def build_command(comfyui_root: Path, root: Path, cache_none: bool) -> list[str]:
    """Build the exact external-runtime command without executing it."""
    main_py = comfyui_root / "main.py"
    python_exe = comfyui_root / "venv" / "Scripts" / "python.exe"
    if not main_py.is_file():
        raise FileNotFoundError(f"ComfyUI entry point not found: {main_py}")
    if not python_exe.is_file():
        raise FileNotFoundError(f"ComfyUI interpreter not found: {python_exe}")

    input_dir, output_dir, temp_dir = runtime_directories(root)
    command = [
        str(python_exe),
        str(main_py),
        "--listen",
        "127.0.0.1",
        "--port",
        "8188",
        "--disable-auto-launch",
        "--input-directory",
        str(input_dir),
        "--output-directory",
        str(output_dir),
        "--temp-directory",
        str(temp_dir),
    ]
    if cache_none:
        command.append("--cache-none")
    return command


def parse_args(argv: Sequence[str] | None = None) -> argparse.Namespace:
    parser = argparse.ArgumentParser(
        description="Launch external ComfyUI using Leonardo-owned runtime directories."
    )
    parser.add_argument(
        "--cache-none",
        action="store_true",
        help="Disable ComfyUI node-result caching for reproducible batch runs.",
    )
    parser.add_argument(
        "--detach",
        action="store_true",
        help="Start ComfyUI in the background and write its PID and log under .cache/.",
    )
    return parser.parse_args(argv)


def main(argv: Sequence[str] | None = None) -> int:
    args = parse_args(argv)
    root = project_root()
    comfyui_root = load_comfyui_root(root)
    command = build_command(comfyui_root, root, args.cache_none)

    print(f"ComfyUI root: {comfyui_root}")
    print(f"Endpoint: http://127.0.0.1:8188")
    print(f"Project input: {root / 'data' / 'comfy_input'}")
    print(f"Project output: {root / 'outputs' / 'comfy'}")
    print(f"Project temp: {root / '.cache' / 'comfy_temp'}")

    if not args.detach:
        return subprocess.run(command, cwd=comfyui_root, check=False).returncode

    cache_dir = root / ".cache"
    cache_dir.mkdir(exist_ok=True)
    log_path = cache_dir / "comfyui.log"
    pid_path = cache_dir / "comfyui.pid"
    with log_path.open("a", encoding="utf-8") as log_file:
        process = subprocess.Popen(
            command,
            cwd=comfyui_root,
            stdout=log_file,
            stderr=subprocess.STDOUT,
            creationflags=getattr(subprocess, "CREATE_NEW_PROCESS_GROUP", 0),
        )
    pid_path.write_text(f"{process.pid}\n", encoding="ascii")
    print(f"ComfyUI started in the background with PID {process.pid}.")
    print(f"Log: {log_path}")
    return 0


if __name__ == "__main__":
    try:
        raise SystemExit(main())
    except Exception as error:
        print(f"ERROR: {error}", file=sys.stderr)
        raise SystemExit(1)
