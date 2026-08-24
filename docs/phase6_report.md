# Phase 6 Report

## Summary

Phase 6 executed controlled one-factor Hunyuan3D-2mv comparisons against the
accepted Phase 5 baseline. All requested comparisons have an explicit record:
nine new prompts succeeded and five baseline-matching values reuse the accepted
baseline rather than generating redundant duplicates.

`GATE-6` passes. `batch_summary.csv` accounts for all 14 requested comparisons,
nine unique generated GLBs have parameter-rich filenames matching their job
manifests, no output was overwritten, and the external ComfyUI repository
remains unchanged.

## Batch result

- Batch: `run_20260824_1829`
- Submitted prompts: 9, all successful
- Reused accepted baseline records: 5
- Generated meshes: 9
- Families: seeds, steps, CFG, octree resolution, threshold
- Queue mode: sequential, with stop-on-first-error enabled

The summary and job provenance are in
`outputs/run_20260824_1829/batch_summary.csv` and
`outputs/run_20260824_1829/job_manifests/`.

## Controlled results

| Family | New values generated | Baseline reference |
|---|---|---|
| Seed | `1357911`, `2468022` | `424242` |
| Steps | `30`, `40` | `20` |
| CFG | `6.0`, `9.0` | `7.5` |
| Octree | `384` | `256` |
| Threshold | `0.50`, `0.70` | `0.60` |

Each generated GLB loads with non-empty geometry. The batch manifest records
the external ComfyUI commit, model hash, workflow hash, live GPU state, staged
input hashes, and the accepted baseline reference.

## Next phase

`PHASE-7` is now available. It has not been started.
