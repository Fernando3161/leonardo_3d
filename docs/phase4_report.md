# Phase 4 Report

## Summary

Phase 4 adapted the validated Hunyuan3D-2mv baseline for Leonardo without
submitting a generation. The UI and API workflow variants use the canonical
`front`, `left`, `back`, and `right` source mapping and write GLBs with the
Leonardo-only `mesh/leonardo` prefix.

`GATE-4` passes. The API workflow is structurally validated against the live
ComfyUI node schemas, every required node and baseline input is present, UI
links match the 21-link canonical graph, and each tunable baseline parameter
has one documented API mutation path.

## Workflow files

- `workflows/leonardo_hunyuan3d_2mv_ui.json`
- `workflows/leonardo_hunyuan3d_2mv_api.json`
- `docs/workflow_mutation_paths.md`

The fixed input map is:

| View | LoadImage node | Conditioning input |
|---|---:|---|
| `front.png` | `2` | `front` |
| `left.png` | `3` | `left` |
| `back.png` | `4` | `back` |
| `right.png` | `5` | `right` |

## Validation evidence

- The graph contains exactly 16 expected nodes and 21 canonical links.
- The checkpoint is `hunyuan3d-dit-v2-mv_fp16.safetensors`.
- Baseline parameters match `config/baseline.yaml`.
- `SaveGLB` is fixed to `mesh/leonardo`.
- The live `/object_info` response contains each class and accepts every
  workflow input name used by the API workflow.
- The live checkpoint selector exposes the required checkpoint.
- `python -m unittest discover -s tests -v` passed all 9 tests.

## Dry-validation boundary

The installed ComfyUI server has no validation-only `/prompt` mode. Its
`POST /prompt` route validates a prompt and queues it immediately when valid,
so it was deliberately not called. `/queue` was checked after validation and
reported no running or pending prompts.

## Next phase

`PHASE-5` is now available. It has not been started.
