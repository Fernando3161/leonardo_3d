# Phase 7 Report: Preview, Compare, and Select

## Outcome

`PASS WITH WARNINGS` - all generated candidates have consistent inspection
previews, a clearly identified GLB was copied to the selected handoff folder,
and the selection remains traceable. The selected mesh is intentionally not
claimed to be print-ready because topology inspection found it non-watertight
with inconsistent winding.

## Deliverables

- Added `src/render_previews.py`, which renders high-contrast fixed front,
  left, back, right, and three-quarter PNGs from GLB inputs using local project
  dependencies only.
- Added `src/build_contact_sheet.py`, which labels each comparison row with its
  version and key generation parameters.
- Rendered five previews for each of the ten candidate meshes. Per-batch
  previews are in `outputs/run_20260824_1817/previews/` and
  `outputs/run_20260824_1829/previews/`.
- Wrote the combined comparison sheet to
  `outputs/run_20260824_1829/contact_sheet.png`.
- Selected `leonardo_v005_seed424242_st40_cfg7p5_lat3072_oct256_thr0p60.glb`
  from batch `run_20260824_1829`, job `06_steps_steps_40`, and copied it to
  `outputs/selected/` without changing the source GLB.
- Recorded the comparative review, rejected-candidate observations, source
  traceability, and Blender cleanup recommendation in `docs/results_summary.md`.

## Selection evidence

The selected mesh uses seed `424242`, 40 steps, CFG `7.5`, latent resolution
`3072`, octree resolution `256`, and threshold `0.60`. Its prompt ID is
`a39432f5-a730-4737-8d9c-fad7ca3e9ae0`; its SHA-256 is
`2b60144a7cdcc6b72f00d34652d2e8e5183ac9f3b74e0170838eec5a681a1406`.
The batch manifest preserves the four input hashes, workflow/model hashes,
ComfyUI commit, GPU/CUDA metadata, submitted workflow, API response, and
history for the selection.

## Verification

- The local unit suite passed: 11 tests.
- The renderer generated 5 required views for each of the 10 candidates.
- The contact sheet contains all 10 candidate rows and all 5 fixed views.
- `trimesh` loads the selected GLB with 177434 vertices and 358044 faces.
- Topology inspection reports `watertight=False` and
  `winding_consistent=False`; this is documented as a Blender cleanup
  requirement rather than a print-readiness claim.

## Next work

Phase 7 completes the project plan. Any Blender cleanup, manifold repair,
decimation, base redesign, STL conversion, or slicer validation requires a
separate follow-on plan.
