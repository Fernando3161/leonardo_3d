# Phase 1 Report

## Summary

Phase 1 established the external runtime and input baseline for the Leonardo reconstruction project on 2026-08-24.

The verified external runtime is:

- Alexander repository root: `C:/Development/Repos/aleksander_mosaik`
- ComfyUI root: `C:/Development/Repos/aleksander_mosaik/ComfyUI`
- ComfyUI entry point: `C:/Development/Repos/aleksander_mosaik/ComfyUI/main.py`
- ComfyUI interpreter: `C:/Development/Repos/aleksander_mosaik/ComfyUI/venv/Scripts/python.exe`
- Verified checkpoint: `hunyuan3d-dit-v2-mv_fp16.safetensors`

The four prepared Leonardo inputs already present in this repository were validated and visually confirmed as the canonical:

- `front`
- `left`
- `back`
- `right`

`GATE-1` passes because the external ComfyUI root, its interpreter, `main.py`, model directory, and the four prepared images are all unambiguously identified.

## Evidence

### External runtime

- Alexander repo Git state: `main...origin/main`
- Alexander repo commit: `c72a93c3dbd267461917cc2681dd47c0e1321fda`
- ComfyUI Python version: `Python 3.10.11`
- Model path: `C:/Development/Repos/aleksander_mosaik/ComfyUI/models/checkpoints/hunyuan3d-dit-v2-mv_fp16.safetensors`
- Model size: `4928151562` bytes
- Model sha256: `d36f5881bcdc56726b73e517cd444c13c60732431622da7268145355c8d38e9c`

### Reference assets

- Alexander launcher inspected: `C:/Development/Repos/aleksander_mosaik/launch.bat`
- Odysseus workflow references inspected:
  - `C:/Development/Repos/oddyseus_3d/workflows/odysseus_hunyuan3d_2mv_baseline.json`
  - `C:/Development/Repos/oddyseus_3d/workflows/odysseus_hunyuan3d_2mv_baseline_api.json`
- Odysseus script references inspected:
  - `C:/Development/Repos/oddyseus_3d/scripts/launch_comfy.py`
  - `C:/Development/Repos/oddyseus_3d/scripts/run_baseline.py`
  - `C:/Development/Repos/oddyseus_3d/scripts/validate_stage4_workflow.py`

### Prepared inputs

| File | Size | Mode | Bounds | Non-transparent pixels | SHA256 |
|---|---:|---|---|---:|---|
| `front.png` | `1024x1024` | `RGBA` | `(262, 62, 761, 962)` | `328786` | `4d1c83b57ddab6f3af9d7ab3e1308a60b8ed6150f0785cd6ad989839d917154f` |
| `left.png` | `1024x1024` | `RGBA` | `(258, 62, 765, 962)` | `330042` | `ae1e0a3faf19d222b8c7c3683f3c3bb916b0ee408c478de1bda2d33d05f07c24` |
| `back.png` | `1024x1024` | `RGBA` | `(222, 62, 802, 962)` | `341549` | `eacac6f234e4ab6fc282f2b86e30995c8da4d455b8d86ea3398457f636b91168` |
| `right.png` | `1024x1024` | `RGBA` | `(288, 62, 736, 962)` | `306994` | `d419d17e42e20652ed45aa2560201755317b6d009d98c802ee4dd694a93939bf` |

## Deliverables created

- `config/local_paths.example.yaml`
- `config/local_paths.yaml` (local only)
- `docs/STATUS.md`
- `docs/phase1_report.md`
- `docs/phase1_report.pdf`
- `.gitignore` update for `config/local_paths.yaml`

## PDF compilation

- Pandoc version: `3.10.2`
- Output: `docs/phase1_report.pdf`
- Validation: PDF header `%PDF-1.4` and end marker `%%EOF` are present.

## Warnings

- `data/inputs/raw/` is not present yet, so no original seller photographs were inventoried.
- `ComfyUI/` is nested inside the Alexander repository and is not a standalone Git checkout in this local setup.

## Next phase

`PHASE-2` is now the next available phase. It has not been started.
