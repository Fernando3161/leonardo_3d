# Leonardo Low-Poly 3D Reconstruction — Project Plan

## 1. Objective

Create a reproducible local Python and ComfyUI pipeline that converts four prepared photographs of a low-poly Leonardo da Vinci bust into multiple untextured 3D mesh candidates using Hunyuan3D-2mv.

The project must:

- reuse the existing ComfyUI installation inside the Alexander Mosaic project;
- avoid reinstalling ComfyUI, PyTorch, models, or custom nodes;
- launch that external ComfyUI runtime from this repository;
- verify the complete environment before generation;
- submit a fixed baseline and controlled parameter variants through Python;
- save every batch in a timestamped output directory;
- encode important parameters in output filenames;
- preserve enough metadata to reproduce every generated mesh;
- identify the best GLB before any STL conversion or print preparation.

The initial technical output is a set of `.glb` meshes. STL conversion and print-readiness validation occur only after a mesh has been selected.

## 2. Reference implementations

This project deliberately reuses established patterns from Fernando's repositories:

### Alexander Mosaic runtime reference

Local repo placed in
C:\Development\Repos\aleksander_mosaik

Use it as the source of truth for:

- the existing `ComfyUI/` installation;
- its `ComfyUI/venv/` Python environment;
- model storage under `ComfyUI/models/`;
- the Windows batch-launcher pattern;
- the rule that installed models and the ComfyUI environment must not be deleted or reinstalled.

### Hunyuan3D and experiment reference

Local repo placed in:
C:\Development\Repos\oddyseus_3d

Use it as the source of truth for:

- ComfyUI-native Hunyuan3D-2mv;
- the four-view mapping `front`, `left`, `back`, `right`;
- API-format workflow submission;
- environment and model validation;
- baseline-before-experiments discipline;
- parameter sweeps and run manifests;
- GLB collection and preview generation.

Code may be adapted from these repositories after local inspection, but it must be simplified and renamed for Leonardo. Do not copy stale absolute paths or Odysseus/Alexander-specific filenames.

## 3. Fixed technical design

### 3.1 External and local environments

Two Python environments are intentionally separated:

| Environment | Purpose | May this project modify it? |
|---|---|---|
| `<COMFYUI_ROOT>/venv` | Run ComfyUI, CUDA, PyTorch and Hunyuan nodes | No |
| `<PROJECT_ROOT>/.venv` | Audit, API client, batch runner, manifests and previews | Yes |

The exact external path will be provided by the user and recorded locally in `config/local_paths.yaml`. A likely layout is an Alexander Mosaic repository containing `ComfyUI/main.py`, but Phase 1 must verify the real path rather than assume it.

### 3.2 ComfyUI endpoint

Default local endpoint:

```text
http://127.0.0.1:8188
```

The project launcher must run the external engine with project-owned directories:

```text
--input-directory  <PROJECT_ROOT>/data/comfy_input
--output-directory <PROJECT_ROOT>/outputs/comfy
--temp-directory   <PROJECT_ROOT>/.cache/comfy_temp
```

This prevents the Leonardo project from mixing files with Alexander Mosaic outputs.

### 3.3 Model and node baseline

Expected Hunyuan checkpoint, based on `oddyseus_3d`:

```text
hunyuan3d-dit-v2-mv_fp16.safetensors
```

Expected location:

```text
<COMFYUI_ROOT>/models/checkpoints/hunyuan3d-dit-v2-mv_fp16.safetensors
```

Expected SHA256 when the same repackaged model is present:

```text
d36f5881bcdc56726b73e517cd444c13c60732431622da7268145355c8d38e9c
```

The audit must verify the installed file and report discrepancies. It must not download or replace the model automatically.

Required node classes:

```text
ImageOnlyCheckpointLoader
LoadImage
CLIPVisionEncode
Hunyuan3Dv2ConditioningMultiView
ModelSamplingAuraFlow
EmptyLatentHunyuan3Dv2
KSampler
VAEDecodeHunyuan3D
VoxelToMesh
SaveGLB
```

Prefer core/native ComfyUI nodes. No Hunyuan wrapper or ComfyUI-3D-Pack is part of the baseline.

### 3.4 Canonical inputs

The prepared four-view set is:

```text
front.png
left.png
back.png
right.png
```

All four images are 1024 × 1024 PNG files with transparent backgrounds and the object normalized to a common height. Phase 1 must verify dimensions, alpha channel, non-empty bounds, and view assignment before copying them into `data/inputs/prepared/`.

The original seller photographs, if included, remain immutable under `data/inputs/raw/`. The prepared files are the baseline Hunyuan inputs and are copied into `data/comfy_input/` when the workflow is prepared.

## 4. Repository structure

The repository should converge toward this structure:

```text
ROOT/
│
├── AGENTS.md
├── README.md
├── requirements.txt
├── .gitignore
├── launch_comfy.bat
│
├── config/
│   ├── local_paths.example.yaml
│   ├── local_paths.yaml                 # local only, ignored by Git
│   ├── baseline.yaml
│   └── experiments.yaml
│
├── data/
│   ├── inputs/
│   │   ├── raw/                         # immutable original photographs
│   │   └── prepared/
│   │       ├── front.png
│   │       ├── left.png
│   │       ├── back.png
│   │       └── right.png
│   └── comfy_input/                     # staged inputs used by ComfyUI
│
├── docs/
│   ├── project_plan.md
│   ├── STATUS.md
│   ├── environment_report.md
│   └── results_summary.md
│
├── workflows/
│   ├── leonardo_hunyuan3d_2mv_ui.json
│   └── leonardo_hunyuan3d_2mv_api.json
│
├── src/
│   ├── audit_environment.py
│   ├── launch_comfy.py
│   ├── validate_inputs.py
│   ├── validate_workflow.py
│   ├── comfy_client.py
│   ├── run_baseline.py
│   ├── run_batch.py
│   ├── collect_outputs.py
│   ├── render_previews.py
│   ├── build_contact_sheet.py
│   ├── naming.py
│   ├── manifests.py
│   └── common.py
│
├── tests/
│   ├── test_naming.py
│   ├── test_parameter_expansion.py
│   └── test_workflow_mutation.py
│
├── outputs/
│   ├── comfy/                           # direct ComfyUI output directory
│   └── run_YYYYMMDD_HHMM/
│       ├── batch_manifest.yaml
│       ├── batch_summary.csv
│       ├── submitted_workflows/
│       ├── history/
│       ├── logs/
│       ├── meshes/
│       ├── previews/
│       └── contact_sheet.png
│
└── .cache/
    └── comfy_temp/
```

Generated data, local paths, `.venv`, `.cache`, direct Comfy outputs, and model files must be ignored by Git. Workflow JSON, source code, tracked configuration examples, documentation, and tests remain tracked.

## 5. Local Python dependencies

The local `.venv` is created in the repository root. Its direct dependencies should initially be limited to:

```text
requests
PyYAML
Pillow
numpy
psutil
trimesh
matplotlib
```

Add `websocket-client` only if the implementation actually uses WebSocket progress. The proven `oddyseus_3d` approach can use bounded HTTP polling with `requests`.

Do not copy the external ComfyUI `pip freeze` into this repository. `requirements.txt` documents only the local automation environment.

## 6. Baseline configuration

The first successful generation uses the validated settings from `oddyseus_3d`:

```yaml
label: baseline
sources: [front, left, back, right]
seed: 424242
steps: 20
cfg: 7.5
sampler: euler
scheduler: normal
denoise: 1.0
auraflow_shift: 1.0
latent_resolution: 3072
latent_batch_size: 1
num_chunks: 8000
octree_resolution: 256
mesh_algorithm: surface net
threshold: 0.6
```

Do not tune these values until the baseline produces a valid GLB and its manifest is complete.

## 7. Naming conventions

### Batch directories

The user's requested pattern is normalized to the unambiguous datetime form:

```text
outputs/run_YYYYMMDD_HHMM/
```

Example:

```text
outputs/run_20260824_1542/
```

If another batch starts during the same minute:

```text
outputs/run_20260824_1542_02/
```

Never overwrite an existing batch.

### Generated meshes

Mesh filenames contain a sequential version and the parameters needed for quick comparison:

```text
leonardo_v001_seed424242_st20_cfg7p5_lat3072_oct256_thr0p60.glb
leonardo_v002_seed1357911_st20_cfg7p5_lat3072_oct256_thr0p60.glb
leonardo_v003_seed424242_st30_cfg7p5_lat3072_oct384_thr0p60.glb
```

Use these abbreviations consistently:

| Token | Meaning |
|---|---|
| `seed` | random seed |
| `st` | sampling steps |
| `cfg` | classifier-free guidance |
| `lat` | latent resolution |
| `oct` | octree resolution |
| `thr` | mesh threshold |

Floating-point values replace `.` with `p`. The complete parameter record remains in the manifest.

## 8. Phase plan

Codex executes exactly one phase when the user writes `ejecutar phase N`.

### PHASE-1 — Inspect references, resolve paths, and inventory inputs

#### Objective

Establish the factual baseline without modifying the external ComfyUI installation.

#### Tasks

1. Inspect the current repository and Git status.
2. Read `AGENTS.md` and this plan.
3. Obtain or verify the user-provided absolute path to `alek_magnus_mosaik` and its `ComfyUI/` directory.
4. Inspect locally, when available:
   - Alexander `launch.bat`;
   - `ComfyUI/main.py`;
   - `ComfyUI/venv/Scripts/python.exe`;
   - `ComfyUI/models/`;
   - ComfyUI Git status and commit;
   - existing Hunyuan checkpoint;
   - relevant workflows and scripts from `oddyseus_3d`.
5. Inventory the four prepared Leonardo images and any original photographs supplied by the user.
6. Produce `config/local_paths.example.yaml`.
7. Produce local-only `config/local_paths.yaml` using the verified path.
8. Create or update `docs/STATUS.md` with the discovery evidence.

#### Non-goals

- Do not create or reinstall environments.
- Do not launch ComfyUI.
- Do not download a model.
- Do not alter either reference repository.

#### GATE-1

Pass only if the exact external ComfyUI root, its Python interpreter, `main.py`, model directory, and four prepared images are unambiguously identified.

### PHASE-2 — Create repository scaffold and local virtual environment

#### Objective

Create the complete project structure and an isolated Python automation environment.

#### Tasks

1. Create the directories defined in Section 4.
2. Copy, never move, the four prepared images into `data/inputs/prepared/`.
3. Optionally copy original photographs into `data/inputs/raw/` without modifying them.
4. Create `.gitignore`, `README.md`, `requirements.txt`, and tracked configuration templates.
5. Create `.venv` using the verified Windows Python version.
6. Install only `requirements.txt` into `.venv`.
7. Record exact installed direct-package versions in the environment report without replacing `requirements.txt` with a full transitive `pip freeze`.
8. Add minimal tests for naming and parameter expansion.

#### Verification

```bat
.venv\Scripts\python.exe --version
.venv\Scripts\python.exe -m pip check
.venv\Scripts\python.exe -m unittest discover -s tests
```

#### GATE-2

Pass only if the local environment imports every direct dependency, the four prepared images validate, tests pass, and no file in the external ComfyUI tree changed.

### PHASE-3 — Implement environment audit and ComfyUI launcher

#### Objective

Verify the complete two-environment system and launch the external ComfyUI safely with this project's directories.

#### Deliverables

```text
src/audit_environment.py
src/launch_comfy.py
launch_comfy.bat
docs/environment_report.md
```

#### Audit checks

- local Python version and package imports;
- external ComfyUI root, `main.py`, and interpreter;
- ComfyUI Git commit and dirty state;
- PyTorch version, CUDA availability, GPU name, and VRAM;
- port 8188 availability;
- Hunyuan model path, size, and optional SHA256;
- required node classes through `/object_info` when ComfyUI is running;
- prepared image dimensions, alpha, bounds, hashes, and canonical mapping;
- workflow directories and writable project output paths;
- free disk space.

The audit returns a non-zero exit code on required `FAIL` items and writes both human-readable and machine-readable reports.

#### Launcher behavior

`launch_comfy.bat` follows the Alexander launcher style but delegates path resolution to `src/launch_comfy.py`. The Python launcher reads `config/local_paths.yaml`, uses the external ComfyUI interpreter, and passes the project-specific input/output/temp directories.

It must not activate or mutate the local `.venv` as the ComfyUI runtime.

#### GATE-3

Pass only if ComfyUI starts at `127.0.0.1:8188`, `/system_stats` and `/object_info` respond, the audit reports all required nodes and model as present, and external Git state is unchanged.

### PHASE-4 — Adapt and validate the Leonardo Hunyuan workflow

#### Objective

Create the UI and API workflow variants without running a parameter sweep.

#### Tasks

1. Adapt the validated Hunyuan3D-2mv workflow from `oddyseus_3d`.
2. Replace Odysseus filenames and output prefixes with Leonardo names.
3. Map inputs exactly:
   - `front.png` → `front`;
   - `left.png` → `left`;
   - `back.png` → `back`;
   - `right.png` → `right`.
4. Store:
   - `workflows/leonardo_hunyuan3d_2mv_ui.json`;
   - `workflows/leonardo_hunyuan3d_2mv_api.json`.
5. Implement `src/validate_workflow.py`.
6. Validate model references, node classes, links, parameter mutation paths, and output node.
7. Queue a dry validation only if ComfyUI supports validation without generation; otherwise stop before submission.

#### GATE-4

Pass only if the API workflow is accepted structurally by ComfyUI, every parameter has a single documented mutation path, and the input mapping is verified.

### PHASE-5 — Run the fixed baseline

#### Objective

Produce exactly one traceable baseline GLB before experiments.

#### Tasks

1. Implement `src/comfy_client.py`, `src/manifests.py`, `src/naming.py`, `src/collect_outputs.py`, and `src/run_baseline.py`.
2. Stage the four inputs in `data/comfy_input/`.
3. Create a new timestamped batch directory.
4. Submit exactly one baseline workflow.
5. Poll with timeouts until success or explicit failure.
6. Save prompt response, API history, logs, submitted workflow, manifest, timing, and GLB.
7. Calculate input, workflow, model when practical, and output hashes.
8. Validate that the GLB is readable and contains non-empty mesh geometry.

#### GATE-5

Pass only if one GLB exists inside the batch directory, loads successfully with `trimesh`, has a complete manifest, and can be traced to exact inputs, workflow, ComfyUI commit, model, and parameters.

### PHASE-6 — Implement and run controlled batches

#### Objective

Generate multiple comparable versions without losing provenance.

#### Tasks

1. Implement `config/experiments.yaml` and `src/run_batch.py`.
2. Expand experiments deterministically and show the planned jobs before queueing.
3. Require an explicit `--execute` flag; otherwise perform a dry run.
4. Create one `outputs/run_YYYYMMDD_HHMM/` directory per submitted batch.
5. Write the batch manifest before the first prompt submission.
6. Queue jobs sequentially by default to avoid VRAM contention.
7. Continue or stop after a failed job according to an explicit CLI flag; never silently skip it.
8. Store parameter-rich mesh filenames and one manifest per job.
9. Produce `batch_summary.csv` with status, duration, parameters, mesh path, and error.

#### Initial experiment order

Change one family at a time:

1. seeds: `424242`, `1357911`, `2468022`;
2. steps: `20`, `30`, `40`;
3. CFG: `6.0`, `7.5`, `9.0`;
4. octree resolution: `256`, `384`;
5. threshold: `0.50`, `0.60`, `0.70`.

Do not run the entire Cartesian product. Each family compares against the accepted baseline.

#### GATE-6

Pass only if every requested job has an explicit success or failure record, no output was overwritten, filenames agree with manifests, and the batch summary accounts for all submissions.

### PHASE-7 — Preview, compare, and select the handoff mesh

#### Objective

Make the generated meshes easy to compare and select one for later Blender/STL work.
The previews must be cleardly distinguisheable, with high constrast so that the 
facial features of Leonardo can be clearly distinguisheable without necessitating
opening the figures in Blender. 

#### Tasks

1. Implement `src/render_previews.py` and `src/build_contact_sheet.py`.
2. Render consistent front, left, back, right, and three-quarter previews for each GLB.
3. Build labeled contact sheets containing version and key parameters.
4. Compare:
   - overall silhouette;
   - cap volume and symmetry;
   - face proportions and recognizability;
   - nose and eye geometry;
   - beard separation and low-poly planes;
   - rear head and shoulders;
   - base completeness;
   - obvious floating, fused, or missing geometry.
5. Record the selected candidate and rejected defects in `docs/results_summary.md`.
6. Copy the selected GLB to `outputs/selected/` without deleting its original batch copy.
7. Report whether the selected mesh is suitable for Blender cleanup.

#### GATE-7

Pass only if the selected GLB is explicitly identified, its source batch and parameters are traceable, previews exist, defects are documented, and no claim of print readiness is made without mesh validation.

## 9. Future work outside the seven phases

After GATE-7, a separate plan may cover:

- Blender cleanup and controlled low-poly decimation;
- manifold repair and wall-thickness checks;
- removal or replacement of the photographed rectangular base;
- a detachable named pedestal and coupling tolerance;
- conversion to STL;
- slicer validation and test-print strategy.

These operations must not be mixed into Hunyuan parameter experiments because they change the geometry after generation.

## 10. Completion criteria

This reconstruction project is complete when:

- the external ComfyUI installation has been reused without reinstalling it;
- the local environment and audit are reproducible;
- the four canonical inputs are validated and hashed;
- one fixed baseline and at least one controlled experiment family have run;
- every output has a manifest and parameter-rich filename;
- the best GLB has been selected through consistent previews;
- the selected mesh can be traced back to exact inputs, workflow, model, ComfyUI version, and parameters;
- all seven phase gates are recorded in `docs/STATUS.md`.

# Branches and documentatioin
Before beginning each phase, a branch for the phase is to be created
After each phase, all changes need to be ready to push in a branch manually after review.
An md report of the work done in each phase is to be written and, if possible, transformed in pdf by one of vs code extensions or by a python package. 
example of branch naming 
p1_review_of_previous_work


