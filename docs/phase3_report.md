# Phase 3 Report

## Summary

Phase 3 implemented and verified the two-environment ComfyUI system. The
project launcher starts the existing external ComfyUI interpreter while routing
all Leonardo runtime input, output, and temporary files into this repository.

`GATE-3` passes. ComfyUI responds at `http://127.0.0.1:8188`; `/system_stats`
and `/object_info` both returned HTTP 200; all required Hunyuan3D-2mv node
classes and the required checkpoint are present; and the external repository
remains unchanged.

## Runtime evidence

- External ComfyUI commit: `c72a93c3dbd267461917cc2681dd47c0e1321fda`
- ComfyUI version: `0.17.0`
- External Python: `3.10.11`
- PyTorch: `2.10.0+cu128`
- CUDA: `12.8`, available
- GPU: `NVIDIA GeForce RTX 5070 Ti`
- Total VRAM: `17094475776` bytes
- Hunyuan checkpoint: `hunyuan3d-dit-v2-mv_fp16.safetensors`, present
- Required node classes: all 10 present through `/object_info`
- Reported node classes: `690`

## Deliverables

- `src/launch_comfy.py`
- `launch_comfy.bat`
- `src/audit_environment.py`
- `docs/environment_report.md`
- `docs/environment_report.json`
- `tests/test_launch_comfy.py`

The launcher supports normal foreground use through `launch_comfy.bat` and a
documented `--detach` mode for automation. Both modes use the external
ComfyUI interpreter and never activate, install into, or modify its virtual
environment.

## Verification

| Check | Result |
|---|---|
| Live `/system_stats` | PASS, HTTP 200 |
| Live `/object_info` | PASS, HTTP 200 |
| Required node classes | PASS, 10 of 10 present |
| Model and external interpreter | PASS |
| Project-owned runtime arguments | PASS |
| CUDA and GPU availability | PASS |
| External Git state after launch | PASS, unchanged |
| Local tests | PASS, 7 tests |
| `pip check` | PASS |

## Current service

ComfyUI remains available at `http://127.0.0.1:8188` after verification. It
was started through the Leonardo launcher with PID `18428`; its project-local
PID and log files are under `.cache/`.

## Next phase

`PHASE-4` is now available. It has not been started.
