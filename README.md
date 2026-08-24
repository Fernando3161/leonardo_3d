# Leonardo Low-Poly 3D Reconstruction

This repository contains the local automation pipeline for reconstructing a
four-view low-poly Leonardo da Vinci bust with Hunyuan3D-2mv.

The project intentionally reuses the existing external ComfyUI installation at
the path recorded in `config/local_paths.yaml`. This repository owns only its
local Python environment, input validation, workflow automation, manifests,
and generated project outputs.

## Local setup

Create the local environment with Python 3.10 and install the direct project
dependencies:

```bat
py -3.10 -m venv .venv
.venv\Scripts\python.exe -m pip install -r requirements.txt
```

Run the Phase 2 verification commands:

```bat
.venv\Scripts\python.exe --version
.venv\Scripts\python.exe -m pip check
.venv\Scripts\python.exe -m unittest discover -s tests
```

Machine-specific paths belong only in `config/local_paths.yaml`, which is not
tracked. Use `config/local_paths.example.yaml` as the tracked template.

## Input contract

Canonical prepared inputs live in `data/inputs/prepared/` and must retain these
names: `front.png`, `left.png`, `back.png`, and `right.png`. Original photos,
when supplied, belong in `data/inputs/raw/` and are immutable.

Phase details, gates, and the current project status are in
`docs/project_plan.md` and `docs/STATUS.md`.
