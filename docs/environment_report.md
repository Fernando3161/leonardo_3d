# Environment Report

## PHASE-3 - Environment audit

- Generated: `2026-08-24T16:28:52+02:00`
- Endpoint: `http://127.0.0.1:8188`

## Checks

| Check | Status | Required | Detail |
|---|---|---|---|
| `local_python` | `PASS` | `True` | 3.10.11 at C:\Development\Repos\leonardo_3d\.venv\Scripts\python.exe |
| `local_direct_packages` | `PASS` | `True` | requests==2.34.2, PyYAML==6.0.3, Pillow==12.3.0, numpy==2.2.6, psutil==7.2.2, trimesh==5.0.0, matplotlib==3.10.9 |
| `comfyui_main` | `PASS` | `True` | C:\Development\Repos\aleksander_mosaik\ComfyUI\main.py |
| `comfyui_python` | `PASS` | `True` | C:\Development\Repos\aleksander_mosaik\ComfyUI\venv\Scripts\python.exe |
| `hunyuan_model` | `PASS` | `True` | C:\Development\Repos\aleksander_mosaik\ComfyUI\models\checkpoints\hunyuan3d-dit-v2-mv_fp16.safetensors |
| `cuda` | `PASS` | `True` | {"cuda_available": true, "cuda_version": "12.8", "gpu": "NVIDIA GeForce RTX 5070 Ti", "torch": "2.10.0+cu128", "vram_bytes": 17094475776} |
| `comfyui_git` | `PASS` | `True` | c72a93c3dbd267461917cc2681dd47c0e1321fda ## main...origin/main |
| `project_runtime_directories` | `PASS` | `True` | C:\Development\Repos\leonardo_3d\data\comfy_input, C:\Development\Repos\leonardo_3d\outputs\comfy, C:\Development\Repos\leonardo_3d\.cache\comfy_temp |
| `prepared_inputs` | `PASS` | `True` | all canonical inputs valid |
| `free_disk` | `PASS` | `True` | 78432546816 bytes free |
| `comfyui_api` | `PASS` | `True` | http://127.0.0.1:8188 responds |
| `project_runtime_arguments` | `PASS` | `True` | {"--input-directory": "C:\\Development\\Repos\\leonardo_3d\\data\\comfy_input", "--output-directory": "C:\\Development\\Repos\\leonardo_3d\\outputs\\comfy", "--temp-directory": "C:\\Development\\Repos\\leonardo_3d\\.cache\\comfy_temp"} |
| `required_nodes` | `PASS` | `True` | all required nodes present |
