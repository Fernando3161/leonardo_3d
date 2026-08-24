# Octree Density Experiment Report

## Outcome

`PASS WITH WARNINGS` - three controlled lower-octree GLBs were generated from
the selected v005 settings. The original selected mesh remains unchanged.

## Configuration

All jobs used the selected v005 parameters: seed `424242`, steps `40`, CFG
`7.5`, latent resolution `3072`, threshold `0.60`, and surface-net meshing.
Only `octree_resolution` varied: `192`, `160`, and `128`.

The reference mesh is
`outputs/run_20260824_1829/meshes/leonardo_v005_seed424242_st40_cfg7p5_lat3072_oct256_thr0p60.glb`.
Its SHA-256 is
`2b60144a7cdcc6b72f00d34652d2e8e5183ac9f3b74e0170838eec5a681a1406`.

## Results

| Octree | GLB | Vertices | Faces | Duration | SHA-256 |
| ---: | --- | ---: | ---: | ---: | --- |
| 192 | `v002` | 99301 | 201474 | 45.157 s | `c1fabeae42e130b16c3527c481dab6abb01209071d3e9dce202ee75c54701bb9` |
| 160 | `v003` | 68882 | 140582 | 10.062 s | `b4db5702ff486f6dc8dc44185fc22dbdc1724f2e7fcf80028b7088de3e1566ba` |
| 128 | `v004` | 44169 | 90888 | 5.078 s | `91b95773bab5c7d2ecb79bad2510a205880a61849a881321217102b630f22037` |

The fixed grayscale comparison views are in
`outputs/run_20260824_2332/previews/`; the combined sheet is
`outputs/run_20260824_2332/contact_sheet.png`.

## Recommendation

Octree `160` is the recommended lower-density candidate: it reduces face
count by 60.7% relative to v005 while retaining the recognizable facial profile,
cap, beard, shoulders, and base. Octree `128` reduces faces further but visibly
softens facial definition. None of these generated meshes is print-ready:
all three load as non-watertight meshes with inconsistent winding.
