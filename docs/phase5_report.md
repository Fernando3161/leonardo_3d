# Phase 5 Report

## Summary

Phase 5 submitted exactly one fixed Hunyuan3D-2mv baseline and collected the
result as a traceable GLB. The output is a generated candidate only; it is not
an STL and no print-readiness claim is made.

`GATE-5` passes. The GLB exists inside the timestamped batch directory, loads
successfully with `trimesh`, contains non-empty geometry, and has a complete
manifest linking it to its inputs, workflow, model, ComfyUI commit, and
baseline parameters.

## Baseline result

- Run and batch ID: `run_20260824_1817`
- Prompt ID: `82055c29-002b-401f-8d4d-0121ad1cac80`
- Execution status: `success`
- Queue-to-history duration: `40.297` seconds
- Mesh: `leonardo_v001_seed424242_st20_cfg7p5_lat3072_oct256_thr0p60.glb`
- Mesh SHA256: `8cfc53b3df45ce3a5e8fd8feb9663e89207e22658acc39de00523f873460046a`
- Geometry: 1 mesh, 176,651 vertices, 356,294 faces

## Provenance

- ComfyUI commit: `c72a93c3dbd267461917cc2681dd47c0e1321fda`
- Model: `hunyuan3d-dit-v2-mv_fp16.safetensors`
- Model SHA256: `d36f5881bcdc56726b73e517cd444c13c60732431622da7268145355c8d38e9c`
- Workflow SHA256: `5adf2c61488123e78aa9a70c532ea15d9d034f0edba7119aa968c528e5c14f22`
- GPU: `NVIDIA GeForce RTX 5070 Ti`
- PyTorch/CUDA: `2.10.0+cu128` / `12.8`

The manifest records the four canonical staged input hashes and the fixed
baseline settings: seed 424242, 20 steps, CFG 7.5, Euler/normal, latent 3072,
octree 256, surface net, and threshold 0.6.

## Batch contents

- `batch_manifest.yaml`
- `prompt_response.json`
- `submitted_workflows/leonardo_hunyuan3d_2mv_api.json`
- `history/82055c29-002b-401f-8d4d-0121ad1cac80.json`
- `logs/run_baseline.log`
- `meshes/leonardo_v001_seed424242_st20_cfg7p5_lat3072_oct256_thr0p60.glb`

## Next phase

`PHASE-6` is now available. It has not been started.
