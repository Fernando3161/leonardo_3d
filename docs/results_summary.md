# Leonardo Hunyuan3D-2mv Results Summary

## Selected candidate

- File: `leonardo_v005_seed424242_st40_cfg7p5_lat3072_oct256_thr0p60.glb`
- Source batch: `outputs/run_20260824_1829/`
- Source job: `06_steps_steps_40`
- Prompt ID: `a39432f5-a730-4737-8d9c-fad7ca3e9ae0`
- Parameters: seed `424242`, steps `40`, CFG `7.5`, latent resolution `3072`, octree resolution `256`, threshold `0.60`.
- Source SHA-256: `2b60144a7cdcc6b72f00d34652d2e8e5183ac9f3b74e0170838eec5a681a1406`.
- Handoff copy: `outputs/selected/leonardo_v005_seed424242_st40_cfg7p5_lat3072_oct256_thr0p60.glb`.

## Preview comparison

The 40-step candidate was selected after reviewing fixed front, left, back,
right, and three-quarter renders for the baseline plus the nine submitted
variations. It gives the strongest readable profile: the cap has a coherent
volume, the nose projects clearly, the beard remains separated from the neck,
and the rectangular base is complete. The rear head and shoulder silhouette is
also complete and visually balanced enough for cleanup.

The contact sheet is at `outputs/run_20260824_1829/contact_sheet.png`.
Individual rendered views are stored under each batch's `previews/` directory.

## Rejected defects and follow-up

- `v001`, `v002`, `v003`, `v004`, `v006`, and `v007` were retained as valid comparison meshes but offered less convincing facial separation than `v005` at the fixed inspection angles.
- `v008` preserved a similar silhouette at octree `384`, but its substantially longer run did not provide a visually meaningful improvement over `v005` for the intended cleanup handoff.
- `v009` and `v010` remain usable comparisons, but their threshold changes did not improve the face, beard, shoulder, or base presentation enough to displace `v005`.
- The selected mesh still has dense, noisy tessellation rather than intentional low-poly planes. The eye region is only broadly suggested, the beard needs artistic cleanup, and the integral rectangular base should be assessed for removal or replacement.
- Automated inspection reports `177434` vertices, `358044` faces, `watertight=False`, and `winding_consistent=False`. It is therefore **not print-ready** and must not be called an STL or production-ready mesh.

## Blender cleanup suitability

`v005` is suitable as a Blender cleanup starting point because its intended
head, cap, beard, shoulders, and base are present and recognizable in the
consistent previews. Cleanup must include topology repair, normal/winding
repair, manifold validation, deliberate low-poly reduction, and any base or
pedestal redesign before export or slicer validation.

## Octree-density follow-up

The original selected `v005` handoff remains unchanged. A separate controlled
ComfyUI batch held its generation settings fixed and lowered only
`octree_resolution`:

| Octree | Mesh | Faces | Reduction from v005 | Review |
| --- | --- | ---: | ---: | --- |
| 192 | `v002` | 201474 | 43.7% | Closest visual match to v005. |
| 160 | `v003` | 140582 | 60.7% | Best lower-density trade-off; face and beard remain recognizable. |
| 128 | `v004` | 90888 | 74.6% | Strongest reduction, with visibly softer facial details. |

The comparison sheet is at `outputs/run_20260824_2332/contact_sheet.png`.
`v003` at octree `160` is recommended for the next review if lower polygon
count is preferred, but it has not replaced the Phase 7 handoff selection.

## High-octree follow-up

The visually preferred `v008` mesh at octree `384` was used as a fixed
reference for upper-range ComfyUI generation. Only octree resolution changed:

| Octree | Mesh | Faces | Review |
| --- | --- | ---: | --- |
| 384 | `v008` | 797530 | Visual reference. |
| 448 | `v002` | 1085486 | Same silhouette and features, with denser surface sampling. |
| 512 | `v003` | 1422876 | Smoothest high-resolution presentation; recommended when triangle count is acceptable. |

The high-octree comparison sheet is at
`outputs/run_20260824_2339/contact_sheet.png`. The `512` candidate has not
replaced the Phase 7 selected handoff automatically. It remains non-watertight
with inconsistent winding and is therefore not print-ready despite its more
finished appearance.

## Final Quality Sweep

The final twelve-job sweep is stored at `outputs/run_20260825_0001/`.
`leonardo_v003_seed424242_st20_cfg7p5_lat3072_oct512_thr0p60.glb` remains the
appearance winner. `leonardo_v008_seed424242_st20_cfg6p5_lat3072_oct512_thr0p60.glb`
is the lowest-defect generated candidate, with five measured open boundary
edges and total boundary length `0.035517`. See that run's `defect_report.md`,
`defect_metrics.json`, `contact_sheet.png`, `previews/`, and `defect_overlays/`
for the reproducible evidence.
