# AGENTS.md

## Purpose

This file defines how Codex must work in this repository. The project-specific specification, phase definitions, deliverables, and verification gates are in:

```text
docs/project_plan.md
```

Before changing anything, read this file completely and then read `docs/project_plan.md` and `docs/STATUS.md` if it exists.

## Phase execution contract

The user will normally issue commands in this form:

```text
ejecutar phase 1
ejecutar phase 2
...
```

When a phase is requested:

1. Execute only that phase.
2. Do not begin the following phase automatically.
3. Inspect the current repository before editing it.
4. Preserve existing user changes and unrelated files.
5. Implement every deliverable assigned to the requested phase.
6. Run the phase verification commands and record the evidence.
7. Update `docs/STATUS.md` with the phase status, files changed, commands executed, and verification results.
8. Stop and report the result to the user.

If a required path, file, model, or user decision is missing, stop at the relevant gate and report the exact blocker. Do not guess machine-specific paths.

Use these searchable markers in status notes:

```text
PHASE-1 ... PHASE-7
GATE-1  ... GATE-7
VERIFY-1 ... VERIFY-7
```

## Scope and source of truth

The order of authority is:

1. The user's current instruction.
2. This `AGENTS.md`.
3. `docs/project_plan.md`.
4. Existing source code, configuration, and tests.
5. The reference repositories listed in the project plan.

Do not silently expand the scope. In particular, do not add cloud services, paid APIs, alternative 3D generators, a second ComfyUI installation, or a second CUDA/PyTorch environment unless the user explicitly changes the design.

## External ComfyUI installation

The ComfyUI installation inside the Alexander Mosaic repository is an external runtime dependency. It is not owned by this repository.

### Allowed operations

- Read the external repository and its launcher scripts.
- Resolve and validate the absolute ComfyUI path supplied by the user.
- Inspect `main.py`, the ComfyUI virtual environment, Git metadata, models, custom nodes, and versions.
- Execute ComfyUI with its existing Python interpreter.
- Query the local ComfyUI API at `http://127.0.0.1:8188`.
- Pass project-specific input, output, and temporary directories through supported ComfyUI CLI arguments.
- Report missing dependencies, models, or nodes.

### Forbidden operations

- Do not clone or install another ComfyUI copy in this repository.
- Do not run the Alexander repository's installer automatically.
- Do not delete, recreate, upgrade, or replace the external ComfyUI virtual environment.
- Do not install project packages into the external ComfyUI virtual environment.
- Do not delete, move, overwrite, or redownload existing models automatically.
- Do not edit ComfyUI source files or external custom-node source files.
- Do not modify Alexander Mosaic inputs, outputs, workflows, or configuration.
- Do not update or reset the external Git checkout automatically.
- Do not use destructive Git commands in either repository.

If something is missing, the audit must classify it as `PASS`, `WARN`, or `FAIL` and provide a precise remediation command. Installation or download requires a later explicit user instruction.

## Python environments

This repository owns a local environment at:

```text
.venv/
```

Use it for project automation, API communication, validation, manifests, previews, and output inspection. Direct project dependencies belong in `requirements.txt`.

The external ComfyUI environment is used only to run ComfyUI and inspect its own runtime. Never mix the two environments.

On Windows, prefer explicit interpreters:

```text
.venv\Scripts\python.exe
<COMFYUI_ROOT>\venv\Scripts\python.exe
```

Do not depend on whichever `python` happens to be first on `PATH`.

## Configuration and paths

Machine-specific absolute paths belong only in:

```text
config/local_paths.yaml
```

This file must be ignored by Git. Tracked examples belong in:

```text
config/local_paths.example.yaml
```

Source code must use `pathlib.Path` and must not contain Fernando's absolute Windows paths.

All writes must remain inside the current project repository, except when ComfyUI itself writes to the project-specific directories passed to it. The external ComfyUI and Alexander repositories are read-only dependencies.

## Data protection

- Treat `data/inputs/raw/` as immutable.
- Never overwrite an input image.
- Derived and canonical images belong in `data/inputs/prepared/`.
- Preserve the canonical view names `front`, `left`, `back`, and `right`.
- Do not synthesize missing camera views unless the user explicitly requests it.
- Do not commit large generated meshes, temporary files, model weights, caches, or local path configuration unless explicitly requested.

## Workflow rules

- Use the ComfyUI-native Hunyuan3D-2mv workflow as the baseline.
- Keep both a UI workflow and an API-format workflow under `workflows/`.
- Validate every node class and referenced model before queueing a generation.
- Run one fixed baseline before parameter sweeps.
- After the baseline, change one parameter family at a time unless the project plan explicitly defines a combined experiment.
- Never call an unverified GLB an STL or a print-ready mesh.

## Reproducibility

Every generation must record at least:

```text
run_id
batch_id
timestamp
input filenames and hashes
view mapping
ComfyUI root and commit/version
GPU and CUDA availability
model filename and hash when practical
workflow filename and hash
seed
steps
cfg
sampler
scheduler
latent resolution
octree resolution
mesh algorithm
threshold
ComfyUI prompt_id
execution status and timing
output filenames and hashes
```

Do not rely on filenames as the only record. Write a machine-readable manifest for every batch and every generation.

## Output conventions

Each batch belongs in:

```text
outputs/run_YYYYMMDD_HHMM/
```

Use local time. If the same minute already exists, append a deterministic suffix such as `_02` rather than overwriting it.

Generated mesh filenames must encode the important parameters. Floating-point values use `p` instead of `.`. Example:

```text
leonardo_v003_seed424242_st30_cfg7p5_lat3072_oct384_thr0p60.glb
```

Each batch directory must contain its manifest, submitted workflows, API history, logs, meshes, and previews as defined in `docs/project_plan.md`.

## Implementation standards

- Target the Python version verified during the environment audit.
- Use type hints and `pathlib.Path`.
- Keep functions small and testable.
- Use structured logging instead of unexplained prints in reusable modules.
- Fail loudly on missing inputs, ambiguous outputs, API errors, or invalid workflows.
- Use network timeouts and bounded polling.
- Never silently skip a requested generation.
- Use atomic writes for manifests where practical.
- Avoid hidden global configuration.
- Keep parameter definitions in YAML, not duplicated across multiple Python files.

## Verification and reporting

At the end of each phase:

1. Run the gate defined in `docs/project_plan.md`.
2. Update `docs/STATUS.md`.
3. Report:
   - outcome: `PASS`, `PASS WITH WARNINGS`, or `BLOCKED`;
   - files created or changed;
   - verification commands and concise results;
   - unresolved risks or the exact blocker;
   - the next phase available, without executing it.

Do not claim success based only on code creation. A phase passes only when its verification gate passes.

