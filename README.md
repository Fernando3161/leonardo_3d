# Leonardo 3D Reconstruction

![Front view](docs/images/final_winner_front.png)
![Left view](docs/images/final_winner_left.png)
![Back view](docs/images/final_winner_back.png)
![Right view](docs/images/final_winner_right.png)

Reproducible local automation for reconstructing a stylized Leonardo da Vinci
bust from four prepared images with ComfyUI and Hunyuan3D-2mv. The repository
keeps generation, comparison, topology inspection, defect overlays, and run
metadata together while treating the external ComfyUI installation as a
read-only runtime dependency.

> The four images above are populated from the final batch winner before
> release. They provide the quickest visual review of the result.

## Highlights

- Validated four-view Hunyuan3D-2mv workflow with canonical front, left, back,
  and right image mapping.
- Timestamped batch directories with submitted workflows, API history, hashes,
  job manifests, GLBs, previews, and contact sheets.
- One-factor parameter experiments for seed, steps, CFG, threshold, and octree
  resolution.
- Automated mesh-quality metrics: open boundary edges and length,
  non-manifold edges, degenerate faces, watertightness, and winding.
- Red boundary overlays that locate measurable open mesh edges in fixed views.
- A batch-local mini-report that names visual and topology-quality winners.

## Credits

Created by **Fernando Penaherrera V.**

This project uses ComfyUI and the Hunyuan3D-2mv model/workflow ecosystem. See
the upstream projects and their respective licenses for their terms.

## Requirements

### Local project environment

- Windows with Python `3.10`.
- A local virtual environment at `.venv/`.
- Packages in `requirements.txt`: `requests`, `PyYAML`, `Pillow`, `numpy`,
  `psutil`, `trimesh`, and `matplotlib`.

### External runtime

This repository does **not** install or modify ComfyUI. Supply an existing
ComfyUI installation in `config/local_paths.yaml`:

```yaml
comfyui_root: "C:/path/to/ComfyUI"
```

The external installation must provide:

- its own Python interpreter at `venv/Scripts/python.exe`;
- CUDA-capable PyTorch and a supported GPU;
- Hunyuan3D-2mv node classes, including `Hunyuan3Dv2ConditioningMultiView`,
  `EmptyLatentHunyuan3Dv2`, `VAEDecodeHunyuan3D`, `VoxelToMesh`, and `SaveGLB`;
- checkpoint `models/checkpoints/hunyuan3d-dit-v2-mv_fp16.safetensors`.

The project audit verifies these requirements before any prompt is queued. It
does not download models, alter custom nodes, or edit the external ComfyUI
checkout.

## Setup

```bat
py -3.10 -m venv .venv
.venv\Scripts\python.exe -m pip install -r requirements.txt
copy config\local_paths.example.yaml config\local_paths.yaml
.venv\Scripts\python.exe -m src.audit_environment --require-api
```

Prepared inputs belong in `data/inputs/prepared/` and must use these exact
names: `front.png`, `left.png`, `back.png`, and `right.png`. Original source
photos, if used, remain immutable in `data/inputs/raw/`.

## Workflow

Start the external runtime through the project launcher:

```bat
.venv\Scripts\python.exe -m src.launch_comfy --detach
```

Validate the local workflow before submitting a generation:

```bat
.venv\Scripts\python.exe -m src.validate_workflow --api-url http://127.0.0.1:8188
```

Run a dry controlled plan first, then explicitly execute it:

```bat
.venv\Scripts\python.exe -m src.run_batch --baseline-config config\selected_v512.yaml --experiments-config config\final_quality_experiments.yaml --reference-mesh outputs\run_YYYYMMDD_HHMM\meshes\reference.glb
.venv\Scripts\python.exe -m src.run_batch --execute --baseline-config config\selected_v512.yaml --experiments-config config\final_quality_experiments.yaml --reference-mesh outputs\run_YYYYMMDD_HHMM\meshes\reference.glb
```

After a successful batch, create visual and topology review artifacts:

```bat
.venv\Scripts\python.exe -m src.finalize_batch_review --run-dir outputs\run_YYYYMMDD_HHMM --reference-mesh outputs\run_YYYYMMDD_HHMM\meshes\reference.glb --appearance-winner candidate.glb
```

The resulting `outputs/run_*/` directory contains the generated meshes,
manifests, API history, normal previews, `defect_overlays/`,
`defect_metrics.json`, `defect_report.md`, and `contact_sheet.png`.

## Verification

```bat
.venv\Scripts\python.exe -m pip check
.venv\Scripts\python.exe -m unittest discover -s tests -v
```

## Important Safety Notes

- A GLB that renders successfully is not automatically printable.
- Open boundaries, non-manifold edges, inconsistent winding, wall thickness,
  and slicer behavior must be validated before printing.
- The red overlays identify open boundary edges only; they do not replace
  manifold repair or a slicer test.
- Generated outputs, local paths, model files, caches, and virtual
  environments are intentionally ignored by Git.

## License

This repository's source code and documentation are released under the GNU GPL
v2. Generated meshes, source images, and third-party models may have separate
rights and must be used according to their own licenses.
