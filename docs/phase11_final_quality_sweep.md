# Final Quality Sweep Report

## Outcome

`PASS WITH WARNINGS` - twelve controlled octree-512 candidates were generated,
reviewed with normal previews and boundary overlays, and assessed with recorded
topology metrics. The project is ready for manual branch review and push.

## Batch

- Run: `outputs/run_20260825_0001/`
- Reference: `leonardo_v003_seed424242_st20_cfg7p5_lat3072_oct512_thr0p60.glb`
- Submitted jobs: `12`; successful jobs: `12`; failed jobs: `0`.
- Controlled families: seed, steps, CFG, and mesh threshold.
- Fixed settings: octree `512`, latent resolution `3072`, surface-net meshing,
  sampler `euler`, scheduler `normal`, and denoise `1.0`.

## Winners

- Appearance winner: `leonardo_v003_seed424242_st20_cfg7p5_lat3072_oct512_thr0p60.glb`, the fixed reference. It retained the strongest facial proportions, cap volume, beard separation, and overall silhouette in the fixed comparison views.
- Lowest measurable defects: `leonardo_v008_seed424242_st20_cfg6p5_lat3072_oct512_thr0p60.glb`. It has 5 open boundary edges with total length `0.035517`.

The mini-report, full metrics, contact sheet, normal previews, and red
open-boundary overlays are all in `outputs/run_20260825_0001/`.

## Safety Warning

Neither winner is print-ready. Both remain non-watertight with inconsistent
winding. The red overlays locate open boundary edges, but manifold repair,
normal validation, wall-thickness checks, and slicer validation remain required
before printing.
