# High-Octree Refinement Report

## Outcome

`PASS WITH WARNINGS` - two upper-range ComfyUI mesh extractions completed from
the visually preferred v008 settings. The original selected handoff remains
unchanged.

## Configuration

The fixed v008 reference used seed `424242`, steps `20`, CFG `7.5`, latent
resolution `3072`, threshold `0.60`, and surface-net meshing. Only
`octree_resolution` varied from reference `384` to `448` and `512`, the live
node schema maximum.

## Results

| Octree | GLB | Vertices | Faces | Duration | SHA-256 |
| ---: | --- | ---: | ---: | ---: | --- |
| 384 | `v008` reference | 397098 | 797530 | prior run | `b60d373a6e00d86b1e34decf700c099fbb2c3c257dffbf4643328284dbbf04e1` |
| 448 | `v002` | 540977 | 1085486 | 111.188 s | `f849985b560f15fda7d28cfb52b9045499e808bc1e24b08a03470f576e285884` |
| 512 | `v003` | 709172 | 1422876 | 156.578 s | `854df7a7fd472db538054577bfa47407f0a21b5edeba1a643efdb1a96cea680b` |

All required front, left, back, right, and three-quarter previews are in
`outputs/run_20260824_2339/previews/`. The combined comparison is
`outputs/run_20260824_2339/contact_sheet.png`.

## Recommendation and warning

`512` is the visual recommendation when triangle count is acceptable: at the
fixed views it has the smoothest surface presentation while preserving the
recognizable v008 face, cap, beard, shoulders, and base. This result does not
prove print readiness. The mesh is non-watertight with inconsistent winding;
manifold repair, normal validation, and slicer checks remain required before
printing.
