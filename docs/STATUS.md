# STATUS

## PHASE-1 - Inspect references, resolve paths, and inventory inputs

- Date: 2026-08-24
- Branch: `p1_review_of_previous_work`
- Outcome: `PASS WITH WARNINGS`
- Gate: `GATE-1 PASS`

### Scope completed

- Inspected the current repository, Git status, and existing prepared inputs.
- Verified the external ComfyUI runtime at `C:/Development/Repos/aleksander_mosaik/ComfyUI`.
- Verified the external ComfyUI interpreter, `main.py`, model directory, and Hunyuan checkpoint.
- Inspected the Alexander launcher pattern and Odysseus reference workflows/scripts.
- Inventoried the four prepared Leonardo images and confirmed canonical `front`, `left`, `back`, `right` mapping.
- Created tracked `config/local_paths.example.yaml`.
- Created local-only `config/local_paths.yaml` and added it to `.gitignore`.

### Files changed

- `.gitignore`
- `config/local_paths.example.yaml`
- `docs/STATUS.md`
- `docs/phase1_report.md`
- `docs/phase1_report.pdf`

### Local-only files created

- `config/local_paths.yaml`

### Discovery evidence

- Verified Alexander repository root: `C:/Development/Repos/aleksander_mosaik`
- Verified ComfyUI root: `C:/Development/Repos/aleksander_mosaik/ComfyUI`
- Verified ComfyUI launcher reference: `C:/Development/Repos/aleksander_mosaik/launch.bat`
- Verified ComfyUI entry point: `C:/Development/Repos/aleksander_mosaik/ComfyUI/main.py`
- Verified ComfyUI interpreter: `C:/Development/Repos/aleksander_mosaik/ComfyUI/venv/Scripts/python.exe`
- Verified ComfyUI model directory: `C:/Development/Repos/aleksander_mosaik/ComfyUI/models`
- Verified Hunyuan checkpoint: `C:/Development/Repos/aleksander_mosaik/ComfyUI/models/checkpoints/hunyuan3d-dit-v2-mv_fp16.safetensors`
- Verified Odysseus reference repository: `C:/Development/Repos/oddyseus_3d`
- Verified reference workflows:
  - `C:/Development/Repos/oddyseus_3d/workflows/odysseus_hunyuan3d_2mv_baseline.json`
  - `C:/Development/Repos/oddyseus_3d/workflows/odysseus_hunyuan3d_2mv_baseline_api.json`
- Verified reference scripts:
  - `C:/Development/Repos/oddyseus_3d/scripts/launch_comfy.py`
  - `C:/Development/Repos/oddyseus_3d/scripts/run_baseline.py`
  - `C:/Development/Repos/oddyseus_3d/scripts/validate_stage4_workflow.py`

### Prepared input inventory

- `data/inputs/prepared/front.png`
  - size: `1024x1024`
  - mode: `RGBA`
  - alpha: `present`
  - non-empty bounds: `(262, 62, 761, 962)`
  - non-transparent pixels: `328786`
  - sha256: `4d1c83b57ddab6f3af9d7ab3e1308a60b8ed6150f0785cd6ad989839d917154f`
- `data/inputs/prepared/left.png`
  - size: `1024x1024`
  - mode: `RGBA`
  - alpha: `present`
  - non-empty bounds: `(258, 62, 765, 962)`
  - non-transparent pixels: `330042`
  - sha256: `ae1e0a3faf19d222b8c7c3683f3c3bb916b0ee408c478de1bda2d33d05f07c24`
- `data/inputs/prepared/back.png`
  - size: `1024x1024`
  - mode: `RGBA`
  - alpha: `present`
  - non-empty bounds: `(222, 62, 802, 962)`
  - non-transparent pixels: `341549`
  - sha256: `eacac6f234e4ab6fc282f2b86e30995c8da4d455b8d86ea3398457f636b91168`
- `data/inputs/prepared/right.png`
  - size: `1024x1024`
  - mode: `RGBA`
  - alpha: `present`
  - non-empty bounds: `(288, 62, 736, 962)`
  - non-transparent pixels: `306994`
  - sha256: `d419d17e42e20652ed45aa2560201755317b6d009d98c802ee4dd694a93939bf`

### Reference runtime details

- Alexander repository Git branch state: `main...origin/main`
- Alexander repository commit: `c72a93c3dbd267461917cc2681dd47c0e1321fda`
- External ComfyUI interpreter version: `Python 3.10.11`
- Hunyuan checkpoint size: `4928151562` bytes
- Hunyuan checkpoint sha256: `d36f5881bcdc56726b73e517cd444c13c60732431622da7268145355c8d38e9c`

### Commands executed

- `git status --short --branch`
- `rg --files`
- `Get-ChildItem C:\Development\Repos`
- `Get-ChildItem -Force .`
- `Get-ChildItem -Force C:\Development\Repos\aleksander_mosaik`
- `Get-ChildItem -Force C:\Development\Repos\aleksander_mosaik\ComfyUI`
- `Get-Content -Raw C:\Development\Repos\aleksander_mosaik\launch.bat`
- `C:\Development\Repos\aleksander_mosaik\ComfyUI\venv\Scripts\python.exe --version`
- `git -C C:\Development\Repos\aleksander_mosaik status --short --branch`
- `git -C C:\Development\Repos\aleksander_mosaik rev-parse HEAD`
- `Get-ChildItem C:\Development\Repos\aleksander_mosaik\ComfyUI\models\checkpoints`
- `Get-FileHash C:\Development\Repos\aleksander_mosaik\ComfyUI\models\checkpoints\hunyuan3d-dit-v2-mv_fp16.safetensors -Algorithm SHA256`
- `rg -n "hunyuan3d|Hunyuan3D|SaveGLB|VoxelToMesh|front.png|left.png|back.png|right.png" C:\Development\Repos\oddyseus_3d\workflows C:\Development\Repos\oddyseus_3d\scripts C:\Development\Repos\oddyseus_3d\docs C:\Development\Repos\oddyseus_3d\config`
- `Get-ChildItem C:\Development\Repos\oddyseus_3d\workflows`
- `Get-ChildItem C:\Development\Repos\oddyseus_3d\scripts`
- `Get-ChildItem C:\Development\Repos\oddyseus_3d\config`
- `Get-Content -Raw C:\Development\Repos\oddyseus_3d\config\local_paths.example.yaml`
- `Get-Content -Raw C:\Development\Repos\oddyseus_3d\config\local_paths.yaml`
- `Get-Content -TotalCount 80 C:\Development\Repos\oddyseus_3d\scripts\launch_comfy.py`
- `git switch -c p1_review_of_previous_work`
- `winget install --id JohnMacFarlane.Pandoc --exact --accept-package-agreements --accept-source-agreements --silent`
- `C:\Users\Fernando\AppData\Local\Pandoc\pandoc.exe --standalone docs\phase1_report.md --output .cache\phase1_report.html`
- `C:\Program Files\Google\Chrome\Application\chrome.exe --headless --disable-gpu --no-pdf-header-footer --print-to-pdf=C:\Development\Repos\leonardo_3d\docs\phase1_report.pdf file:///C:/Development/Repos/leonardo_3d/.cache/phase1_report.html`

### VERIFY-1

- `git status --short --branch`
  - Repository is on branch `p1_review_of_previous_work`.
- `Test-Path C:\Development\Repos\aleksander_mosaik\ComfyUI\main.py`
  - `PASS`
- `Test-Path C:\Development\Repos\aleksander_mosaik\ComfyUI\venv\Scripts\python.exe`
  - `PASS`
- `Test-Path C:\Development\Repos\aleksander_mosaik\ComfyUI\models`
  - `PASS`
- `Get-FileHash C:\Development\Repos\aleksander_mosaik\ComfyUI\models\checkpoints\hunyuan3d-dit-v2-mv_fp16.safetensors -Algorithm SHA256`
  - `PASS` - hash matches expected `d36f5881bcdc56726b73e517cd444c13c60732431622da7268145355c8d38e9c`
- `git check-ignore config/local_paths.yaml`
  - `PASS` - local machine path file is ignored by Git
- Prepared input validation
  - `PASS` - all four canonical images exist, are `1024x1024`, contain alpha, have non-empty content, and visually match `front`, `left`, `back`, `right`
- Phase report PDF validation
  - `PASS` - Pandoc `3.10.2` produced `docs/phase1_report.pdf`; the file is `125836` bytes with `%PDF-1.4` header, `%%EOF` end marker, and sha256 `d16869079db8ac670f1be3fac5aae1fb440372f078268e2d808a0015fb3bf503`

### GATE-1

- `PASS` - the external ComfyUI root, Python interpreter, `main.py`, model directory, and four prepared images are unambiguously identified.

### Warnings and notes

- `WARN` - `data/inputs/raw/` is not present yet, so no original seller photographs were inventoried in this phase.
- `NOTE` - `C:/Development/Repos/aleksander_mosaik/ComfyUI` is not a standalone Git checkout in this setup; the available Git evidence comes from the parent `aleksander_mosaik` repository.

### Next phase available

- `PHASE-2` - Create repository scaffold and local virtual environment

## PHASE-2 - Create repository scaffold and local virtual environment

- Date: 2026-08-24
- Branch: `p2_repository_scaffold_and_venv`
- Outcome: `PASS`
- Gate: `GATE-2 PASS`

### Scope completed

- Created the repository runtime scaffold, including staged-input, output,
  workflow, source, test, and cache directories.
- Preserved the existing prepared input files in `data/inputs/prepared/`; no
  images were moved or overwritten.
- Added an empty immutable-input placeholder at `data/inputs/raw/.gitkeep`.
- Added `requirements.txt`, `config/baseline.yaml`, project documentation, and
  generated-runtime ignore rules.
- Created the isolated local `.venv` with Python 3.10.11 and installed only the
  seven direct dependencies listed in `requirements.txt`.
- Added minimal tests for canonical mesh filename formatting and deterministic
  one-factor parameter expansion.
- Recorded installed direct-package versions in `docs/environment_report.md`.

### Files changed or created

- `.gitignore`
- `README.md`
- `requirements.txt`
- `config/baseline.yaml`
- `data/inputs/raw/.gitkeep`
- `outputs/.gitkeep`
- `src/__init__.py`
- `src/naming.py`
- `src/parameter_expansion.py`
- `tests/test_naming.py`
- `tests/test_parameter_expansion.py`
- `workflows/.gitkeep`
- `docs/environment_report.md`
- `docs/phase2_report.md`
- `docs/phase2_report.pdf`
- `docs/STATUS.md`

### Local-only runtime directories created

- `.venv/`
- `.cache/comfy_temp/`
- `data/comfy_input/`
- `outputs/comfy/`

### Direct dependency versions

- `requests==2.34.2`
- `PyYAML==6.0.3`
- `Pillow==12.3.0`
- `numpy==2.2.6`
- `psutil==7.2.2`
- `trimesh==5.0.0`
- `matplotlib==3.10.9`

### Commands executed

- `git switch -c p2_repository_scaffold_and_venv`
- `py -3.10 -m venv .venv`
- `.venv\Scripts\python.exe -m pip install -r requirements.txt`
- `.venv\Scripts\python.exe --version`
- `.venv\Scripts\python.exe -m pip check`
- `.venv\Scripts\python.exe -m unittest discover -s tests -v`
- `.venv\Scripts\python.exe -c "... direct dependency imports and versions ..."`
- `.venv\Scripts\python.exe -c "... prepared input validation ..."`
- `git -C C:\Development\Repos\aleksander_mosaik status --short --branch`
- `git -C C:\Development\Repos\aleksander_mosaik rev-parse HEAD`
- `C:\Users\Fernando\AppData\Local\Pandoc\pandoc.exe --standalone docs\phase2_report.md --output .cache\phase2_report.html`
- `C:\Program Files\Google\Chrome\Application\chrome.exe --headless --disable-gpu --no-pdf-header-footer --print-to-pdf=C:\Development\Repos\leonardo_3d\docs\phase2_report.pdf file:///C:/Development/Repos/leonardo_3d/.cache/phase2_report.html`

### VERIFY-2

- `.venv\Scripts\python.exe --version`
  - `PASS` - `Python 3.10.11`.
- `.venv\Scripts\python.exe -m pip check`
  - `PASS` - no broken requirements found.
- Direct dependency imports
  - `PASS` - all seven direct dependencies import successfully from `.venv`.
- `.venv\Scripts\python.exe -m unittest discover -s tests -v`
  - `PASS` - 6 tests passed.
- Prepared input validation
  - `PASS` - `front.png`, `left.png`, `back.png`, and `right.png` are present,
    1024x1024, RGBA, and have non-empty alpha bounds.
- External ComfyUI state
  - `PASS` - Alexander repository remains `main...origin/main` at
    `c72a93c3dbd267461917cc2681dd47c0e1321fda`.
- Local ignore rules
  - `PASS` - `.venv/`, `.cache/`, `data/comfy_input/`, `outputs/comfy/`, and
    `config/local_paths.yaml` are ignored by Git.
- Phase report PDF validation
  - `PASS` - Pandoc `3.10.2` produced `docs/phase2_report.pdf`; the file is
    `87927` bytes with `%PDF-1.4` header, `%%EOF` end marker, and sha256
    `8a1f98a26f6eca99b7490d2397e63616682be9f4eb0b8666f5834427dfcff37d`.

### GATE-2

- `PASS` - the local environment imports every direct dependency, the four
  prepared images validate, all tests pass, and no file in the external ComfyUI
  tree changed.

### Next phase available

- `PHASE-3` - Implement environment audit and ComfyUI launcher

## PHASE-3 - Implement environment audit and ComfyUI launcher

- Date: 2026-08-24
- Branch: `p3_environment_audit_and_launcher`
- Outcome: `PASS`
- Gate: `GATE-3 PASS`

### Scope completed

- Implemented `src/launch_comfy.py` and `launch_comfy.bat` to launch the
  external ComfyUI interpreter without activating or modifying its environment.
- Routed ComfyUI input, output, and temporary data to `data/comfy_input/`,
  `outputs/comfy/`, and `.cache/comfy_temp/` respectively.
- Implemented `src/audit_environment.py`, which writes human-readable
  `docs/environment_report.md` and machine-readable
  `docs/environment_report.json`.
- Audited the local environment, external Python, Git state, CUDA/GPU, model,
  canonical inputs, writable project runtime paths, free disk, API health, and
  required node classes.
- Added a launcher unit test and verified all existing tests.
- Started ComfyUI only through the new project launcher; the external
  repository stayed unchanged.

### Files changed or created

- `src/launch_comfy.py`
- `src/audit_environment.py`
- `launch_comfy.bat`
- `tests/test_launch_comfy.py`
- `docs/environment_report.md`
- `docs/environment_report.json`
- `docs/phase3_report.md`
- `docs/phase3_report.pdf`
- `docs/STATUS.md`

### Live runtime evidence

- ComfyUI endpoint: `http://127.0.0.1:8188`
- `/system_stats`: `PASS` - HTTP 200.
- `/object_info`: `PASS` - HTTP 200, 690 node classes reported.
- Required Hunyuan nodes: `PASS` - all 10 required classes are present.
- External interpreter: `Python 3.10.11`.
- PyTorch/CUDA: `2.10.0+cu128`, CUDA `12.8`, available.
- GPU: `NVIDIA GeForce RTX 5070 Ti`, `17094475776` bytes total VRAM.
- Checkpoint: `hunyuan3d-dit-v2-mv_fp16.safetensors` present at the verified
  external model path.
- External Git state after launch: `main...origin/main` at
  `c72a93c3dbd267461917cc2681dd47c0e1321fda`.
- Runtime argument verification: `PASS` - server reports only Leonardo-owned
  input/output/temp directories.

### Commands executed

- `git switch -c p3_environment_audit_and_launcher`
- `C:\Development\Repos\aleksander_mosaik\ComfyUI\venv\Scripts\python.exe C:\Development\Repos\aleksander_mosaik\ComfyUI\main.py --help`
- `C:\Development\Repos\aleksander_mosaik\ComfyUI\venv\Scripts\python.exe -c "... torch and CUDA inspection ..."`
- `.venv\Scripts\python.exe -m unittest discover -s tests -v`
- `.venv\Scripts\python.exe -m src.launch_comfy --detach`
- `.venv\Scripts\python.exe -m src.audit_environment --require-api`
- `.venv\Scripts\python.exe -m pip check`
- `GET http://127.0.0.1:8188/system_stats`
- `GET http://127.0.0.1:8188/object_info`
- `git -C C:\Development\Repos\aleksander_mosaik status --short --branch`
- `git -C C:\Development\Repos\aleksander_mosaik rev-parse HEAD`
- `C:\Users\Fernando\AppData\Local\Pandoc\pandoc.exe --standalone docs\phase3_report.md --output .cache\phase3_report.html`
- `C:\Program Files\Google\Chrome\Application\chrome.exe --headless --disable-gpu --no-pdf-header-footer --print-to-pdf=C:\Development\Repos\leonardo_3d\docs\phase3_report.pdf file:///C:/Development/Repos/leonardo_3d/.cache/phase3_report.html`

### VERIFY-3

- Live API endpoints
  - `PASS` - `/system_stats` and `/object_info` returned HTTP 200.
- Required node classes
  - `PASS` - `ImageOnlyCheckpointLoader`, `LoadImage`, `CLIPVisionEncode`,
    `Hunyuan3Dv2ConditioningMultiView`, `ModelSamplingAuraFlow`,
    `EmptyLatentHunyuan3Dv2`, `KSampler`, `VAEDecodeHunyuan3D`, `VoxelToMesh`,
    and `SaveGLB` are present.
- Environment audit
  - `PASS` - required local, external, model, CUDA, input, storage, and
    project-runtime directory checks passed.
- Project runtime routing
  - `PASS` - live ComfyUI arguments reference Leonardo input/output/temp paths.
- Local verification
  - `PASS` - 7 unit tests and `pip check` passed.
- External Git state
  - `PASS` - unchanged at `c72a93c3dbd267461917cc2681dd47c0e1321fda`.
- Phase report PDF validation
  - `PASS` - Pandoc `3.10.2` produced `docs/phase3_report.pdf`; the file is
    `102542` bytes with `%PDF-1.4` header, `%%EOF` end marker, and sha256
    `851f2b43508c665ff6213b60c94285605b30cdf5f296198e047f92839d2e2b19`.

### GATE-3

- `PASS` - ComfyUI started at `127.0.0.1:8188`; `/system_stats` and
  `/object_info` respond; the audit reports the required model and node classes
  as present; and the external Git state is unchanged.

### Current service

- `INFO` - ComfyUI remains running through the project launcher at
  `http://127.0.0.1:8188` with PID `18428`; process metadata and logs are
  local-only under `.cache/`.

### Next phase available

- `PHASE-4` - Adapt and validate the Leonardo Hunyuan workflow

## PHASE-4 - Adapt and validate the Leonardo Hunyuan workflow

- Date: 2026-08-24
- Branch: `p4_workflow_adapt_and_validate`
- Outcome: `PASS`
- Gate: `GATE-4 PASS`

### Scope completed

- Adapted the Odysseus Hunyuan3D-2mv reference into Leonardo UI and API
  workflow variants without modifying the reference repository.
- Mapped canonical inputs exactly: `front.png` to `front`, `left.png` to
  `left`, `back.png` to `back`, and `right.png` to `right`.
- Replaced the output prefix with `mesh/leonardo`.
- Implemented `src/validate_workflow.py` to validate classes, links, model,
  parameters, output node, absence of absolute paths, live node schemas, and
  mutation documentation.
- Documented one API mutation path for every tunable baseline parameter.
- Added static workflow validation tests.
- Did not submit a prompt or generate a mesh.

### Files changed or created

- `workflows/leonardo_hunyuan3d_2mv_ui.json`
- `workflows/leonardo_hunyuan3d_2mv_api.json`
- `src/validate_workflow.py`
- `tests/test_workflow_mutation.py`
- `docs/workflow_mutation_paths.md`
- `docs/phase4_report.md`
- `docs/phase4_report.pdf`
- `docs/STATUS.md`

### Workflow evidence

- Node graph: `PASS` - 16 expected nodes and 21 canonical links.
- Input mapping: `PASS` - `front`, `left`, `back`, and `right` match the four
  prepared files and conditioning slots exactly.
- Checkpoint: `PASS` - `hunyuan3d-dit-v2-mv_fp16.safetensors`.
- Baseline parameters: `PASS` - API values match `config/baseline.yaml`.
- Output node: `PASS` - `SaveGLB` uses `mesh/leonardo`.
- Mutation paths: `PASS` - each tunable baseline parameter has one documented
  API path in `docs/workflow_mutation_paths.md`.

### Commands executed

- `git switch -c p4_workflow_adapt_and_validate`
- `GET http://127.0.0.1:8188/object_info`
- `GET http://127.0.0.1:8188/queue`
- `.venv\Scripts\python.exe -m src.validate_workflow`
- `.venv\Scripts\python.exe -m src.validate_workflow --api-url http://127.0.0.1:8188`
- `.venv\Scripts\python.exe -m unittest discover -s tests -v`
- `.venv\Scripts\python.exe -m pip check`
- `git -C C:\Development\Repos\aleksander_mosaik status --short --branch`
- `git -C C:\Development\Repos\aleksander_mosaik rev-parse HEAD`
- `C:\Users\Fernando\AppData\Local\Pandoc\pandoc.exe --standalone docs\phase4_report.md --output .cache\phase4_report.html`
- `C:\Program Files\Google\Chrome\Application\chrome.exe --headless --disable-gpu --no-pdf-header-footer --print-to-pdf=C:\Development\Repos\leonardo_3d\docs\phase4_report.pdf file:///C:/Development/Repos/leonardo_3d/.cache/phase4_report.html`

### VERIFY-4

- Static workflow validation
  - `PASS` - classes, model reference, links, canonical mapping, baseline
    parameters, output node, and mutation documentation all validate.
- Live schema validation
  - `PASS` - every API node class and input name is accepted by the live
    `/object_info` schemas; the required checkpoint is exposed.
- Prompt queue
  - `PASS` - `/queue` shows no running or pending prompts after validation.
- Tests and dependency integrity
  - `PASS` - 9 tests passed and `pip check` found no broken requirements.
- External Git state
  - `PASS` - unchanged at `c72a93c3dbd267461917cc2681dd47c0e1321fda`.
- Phase report PDF validation
  - `PASS` - Pandoc `3.10.2` produced `docs/phase4_report.pdf`; the file is
    `94934` bytes with `%PDF-1.4` header, `%%EOF` end marker, and sha256
    `2ed1fa114253a65fb876ec151b4e685dfec5a79d8d3292a3fc686797b055f0b5`.

### Dry-validation note

- `INFO` - This ComfyUI version has no validation-only `/prompt` mode. Its
  prompt endpoint validates and queues an accepted prompt in the same request,
  so no prompt was submitted during Phase 4.

### GATE-4

- `PASS` - the API workflow matches the live ComfyUI structural schemas, every
  parameter has a single documented mutation path, and the four-view mapping
  is verified. No generation was queued.

### Next phase available

- `PHASE-5` - Run the fixed baseline

## PHASE-5 - Run the fixed baseline

- Date: 2026-08-24
- Branch: `p5_fixed_baseline`
- Outcome: `PASS`
- Gate: `GATE-5 PASS`

### Scope completed

- Implemented bounded ComfyUI prompt submission, history polling, atomic
  manifest writes, output collection, hashing, and mesh validation.
- Copied the four prepared inputs into the project-owned ComfyUI staging
  directory and verified each staged hash against its immutable source.
- Wrote the batch manifest and submitted workflow before queueing the prompt.
- Submitted exactly one baseline prompt.
- Captured prompt response, API history, run log, submitted workflow, model and
  workflow hashes, runtime/GPU metadata, and output hash.
- Copied the GLB into the timestamped batch directory without moving or
  overwriting the ComfyUI output file.
- Validated the copied GLB with `trimesh` and confirmed non-empty geometry.

### Files changed or created

- `src/comfy_client.py`
- `src/manifests.py`
- `src/collect_outputs.py`
- `src/run_baseline.py`
- `docs/phase5_report.md`
- `docs/phase5_report.pdf`
- `docs/STATUS.md`
- `outputs/run_20260824_1817/` (generated and ignored by Git)

### Baseline evidence

- Run/batch ID: `run_20260824_1817`
- Prompt ID: `82055c29-002b-401f-8d4d-0121ad1cac80`
- Prompt response: `PASS` - accepted with no node errors.
- History status: `PASS` - `success`.
- Duration: `40.297` seconds.
- Mesh: `leonardo_v001_seed424242_st20_cfg7p5_lat3072_oct256_thr0p60.glb`.
- Mesh SHA256: `8cfc53b3df45ce3a5e8fd8feb9663e89207e22658acc39de00523f873460046a`.
- Geometry: `PASS` - 1 mesh, 176651 vertices, 356294 faces.
- Model SHA256: `d36f5881bcdc56726b73e517cd444c13c60732431622da7268145355c8d38e9c`.
- Workflow SHA256: `5adf2c61488123e78aa9a70c532ea15d9d034f0edba7119aa968c528e5c14f22`.
- ComfyUI commit: `c72a93c3dbd267461917cc2681dd47c0e1321fda`.
- GPU/CUDA: `NVIDIA GeForce RTX 5070 Ti`, CUDA `12.8`, PyTorch
  `2.10.0+cu128`.

### Commands executed

- `git switch -c p5_fixed_baseline`
- `.venv\Scripts\python.exe -m src.validate_workflow --api-url http://127.0.0.1:8188`
- `.venv\Scripts\python.exe -m src.run_baseline`
- `.venv\Scripts\python.exe -c "... manifest runtime metadata verification ..."`
- `.venv\Scripts\python.exe -c "... trimesh GLB validation and hash ..."`
- `.venv\Scripts\python.exe -m unittest discover -s tests`
- `.venv\Scripts\python.exe -m pip check`
- `GET http://127.0.0.1:8188/queue`
- `git -C C:\Development\Repos\aleksander_mosaik status --short --branch`
- `git -C C:\Development\Repos\aleksander_mosaik rev-parse HEAD`
- `C:\Users\Fernando\AppData\Local\Pandoc\pandoc.exe --standalone docs\phase6_report.md --output .cache\phase6_report.html`
- `C:\Program Files\Google\Chrome\Application\chrome.exe --headless --disable-gpu --no-pdf-header-footer --print-to-pdf=C:\Development\Repos\leonardo_3d\docs\phase6_report.pdf file:///C:/Development/Repos/leonardo_3d/.cache/phase6_report.html`
- `C:\Users\Fernando\AppData\Local\Pandoc\pandoc.exe --standalone docs\phase5_report.md --output .cache\phase5_report.html`
- `C:\Program Files\Google\Chrome\Application\chrome.exe --headless --disable-gpu --no-pdf-header-footer --print-to-pdf=C:\Development\Repos\leonardo_3d\docs\phase5_report.pdf file:///C:/Development/Repos/leonardo_3d/.cache/phase5_report.html`

### VERIFY-5

- Submission count
  - `PASS` - exactly one prompt response is recorded for this phase.
- Prompt and history
  - `PASS` - prompt response has no node errors; API history reports success.
- Manifest completeness
  - `PASS` - the batch manifest records inputs/hashes, view mapping, ComfyUI
    root/commit, model/workflow hashes, GPU/CUDA, parameters, prompt ID, timing,
    output location, output hash, and geometry summary.
- GLB validation
  - `PASS` - `trimesh` loads one non-empty mesh with 176651 vertices and
    356294 faces.
- External Git state
  - `PASS` - unchanged at `c72a93c3dbd267461917cc2681dd47c0e1321fda`.
- Phase report PDF validation
  - `PASS` - Pandoc `3.10.2` produced `docs/phase6_report.pdf`; the file is
    `91840` bytes with `%PDF-1.4` header, `%%EOF` end marker, and sha256
    `255daf772b4d63372fb94f35240d6a791a302ba680d4012a4d48794d7bcfb0ed`.
- Phase report PDF validation
  - `PASS` - Pandoc `3.10.2` produced `docs/phase5_report.pdf`; the file is
    `94442` bytes with `%PDF-1.4` header, `%%EOF` end marker, and sha256
    `9cf27d18589a231e2024df9cbede05167f92a5ee58c08072a763a530dc20a373`.

### GATE-5

- `PASS` - one GLB exists in `outputs/run_20260824_1817/meshes/`, loads with
  `trimesh`, has a complete manifest, and traces to the exact inputs, workflow,
  model, ComfyUI commit, and fixed baseline parameters.

### Next phase available

- `PHASE-6` - Implement and run controlled batches

## PHASE-6 - Implement and run controlled batches

- Date: 2026-08-24
- Branch: `p6_controlled_batches`
- Outcome: `PASS`
- Gate: `GATE-6 PASS`

### Scope completed

- Added deterministic one-factor experiment families for seeds, steps, CFG,
  octree resolution, and mesh threshold.
- Implemented `src/run_batch.py` with dry-run by default and explicit
  `--execute` for submission.
- Printed and verified the planned 14 comparison records before execution.
- Reused the accepted baseline for five baseline-matching records and submitted
  the remaining nine jobs sequentially.
- Created one timestamped batch directory and wrote its manifest before the
  first prompt submission.
- Recorded per-job submitted workflows, responses, histories, manifests, GLBs,
  hashes, geometry checks, and an atomic `batch_summary.csv`.
- Used the default stop-on-first-error behavior; no job failed.

### Files changed or created

- `config/experiments.yaml`
- `src/run_batch.py`
- `docs/phase6_report.md`
- `docs/phase6_report.pdf`
- `docs/STATUS.md`
- `outputs/run_20260824_1829/` (generated and ignored by Git)

### Batch evidence

- Batch: `run_20260824_1829`.
- Requested records: `14`.
- Successful submissions: `9`.
- Reused accepted-baseline records: `5`.
- Failed jobs: `0`.
- Generated GLBs: `9`, all with unique parameter-rich filenames.
- History files: `18` - one response and one completed history record per
  submitted job.
- Mesh validation: `PASS` - all nine GLBs load with non-empty geometry.
- Queue after batch: `PASS` - no running or pending prompts.
- External Git state: `PASS` - unchanged at
  `c72a93c3dbd267461917cc2681dd47c0e1321fda`.

### Commands executed

- `git switch -c p6_controlled_batches`
- `.venv\Scripts\python.exe -m src.run_batch`
- `.venv\Scripts\python.exe -m src.run_batch --execute`
- `.venv\Scripts\python.exe -c "... batch row, manifest, filename, and GLB validation ..."`
- `.venv\Scripts\python.exe -m unittest discover -s tests -v`
- `.venv\Scripts\python.exe -m pip check`
- `GET http://127.0.0.1:8188/queue`
- `git -C C:\Development\Repos\aleksander_mosaik status --short --branch`
- `git -C C:\Development\Repos\aleksander_mosaik rev-parse HEAD`

### VERIFY-6

- Dry plan
  - `PASS` - 14 requested records: 9 submissions and 5 accepted-baseline
    references.
- Submission accounting
  - `PASS` - every requested record has explicit `SUCCESS` or
    `REUSED_BASELINE` status in `batch_summary.csv`.
- Output integrity
  - `PASS` - 9 unique GLBs, corresponding job manifests, and matching
    parameter-rich filenames exist.
- Geometry validation
  - `PASS` - each generated GLB loads with non-empty geometry.
- Batch summary
  - `PASS` - all 14 records are represented, with duration, prompt ID, mesh
    path, and error fields.
- External Git state
  - `PASS` - unchanged at `c72a93c3dbd267461917cc2681dd47c0e1321fda`.

### GATE-6

- `PASS` - every requested job has an explicit result, no output was
  overwritten, filenames agree with manifests, and the batch summary accounts
  for all submissions and baseline references.

### Next phase available

- `PHASE-7` - Preview, compare, and select the handoff mesh

## PHASE-7 - Preview, compare, and select the handoff mesh

- Date: 2026-08-24
- Branch: `p7_preview_compare_select`
- Outcome: `PASS WITH WARNINGS`
- Gate: `GATE-7 PASS`

### Scope completed

- Added repeatable, high-contrast GLB inspection rendering and labeled contact-sheet tooling.
- Rendered front, left, back, right, and three-quarter previews for the baseline plus all nine controlled-batch meshes.
- Reviewed silhouette, cap, face/nose/eye readability, beard separation, rear/shoulders, base completeness, and obvious geometry presentation.
- Selected `leonardo_v005_seed424242_st40_cfg7p5_lat3072_oct256_thr0p60.glb` from `run_20260824_1829`, job `06_steps_steps_40`, and copied it to `outputs/selected/` without changing the original.
- Documented comparison findings, rejected-candidate defects, traceability, and the Blender cleanup recommendation in `docs/results_summary.md`.

### Files changed or created

- `src/render_previews.py`
- `src/build_contact_sheet.py`
- `tests/test_build_contact_sheet.py`
- `docs/results_summary.md`
- `docs/phase7_report.md`
- `docs/phase7_report.pdf`
- `docs/STATUS.md`
- `outputs/run_20260824_1817/previews/` (generated and ignored by Git)
- `outputs/run_20260824_1829/previews/` and `contact_sheet.png` (generated and ignored by Git)
- `outputs/selected/leonardo_v005_seed424242_st40_cfg7p5_lat3072_oct256_thr0p60.glb` (generated and ignored by Git)

### Selection evidence

- Selected GLB SHA-256: `2b60144a7cdcc6b72f00d34652d2e8e5183ac9f3b74e0170838eec5a681a1406`.
- Parameters: seed `424242`, steps `40`, CFG `7.5`, latent resolution `3072`, octree `256`, threshold `0.60`.
- Prompt ID: `a39432f5-a730-4737-8d9c-fad7ca3e9ae0`.
- Source record: `outputs/run_20260824_1829/batch_manifest.yaml`, row `06_steps_steps_40`.
- Selected geometry: `177434` vertices and `358044` faces.

### Commands executed

- `git switch -c p7_preview_compare_select`
- `.venv\\Scripts\\python.exe -m unittest discover -s tests -v`
- `.venv\\Scripts\\python.exe -m src.render_previews ...`
- `.venv\\Scripts\\python.exe -m src.build_contact_sheet ...`
- `.venv\\Scripts\\python.exe -c "... selected GLB topology inspection ..."`
- `Get-FileHash outputs\\run_20260824_1829\\meshes\\leonardo_v005_seed424242_st40_cfg7p5_lat3072_oct256_thr0p60.glb -Algorithm SHA256`
- `C:\\Users\\Fernando\\AppData\\Local\\Pandoc\\pandoc.exe --standalone docs\\phase7_report.md --output .cache\\phase7_report.html`
- `C:\\Program Files\\Google\\Chrome\\Application\\chrome.exe --headless --disable-gpu --no-pdf-header-footer --print-to-pdf=... docs\\phase7_report.html`

### VERIFY-7

- Preview coverage
  - `PASS` - all 10 candidates have five fixed inspection views; the combined contact sheet contains all 10 candidate rows.
- Selected handoff
  - `PASS` - `v005` is explicitly identified, source batch/job/parameters/prompt/hash are recorded, and a copy exists in `outputs/selected/`.
- Defect review
  - `PASS` - visual comparison notes and rejected-candidate observations are recorded in `docs/results_summary.md`.
- Mesh status
  - `PASS WITH WARNINGS` - the selected GLB loads and has non-empty geometry, but reports `watertight=False` and `winding_consistent=False`; it is suitable for Blender cleanup only.
- Print-readiness claim
  - `PASS` - no print-ready, STL, manifold, or slicer-validation claim is made.
- Phase report PDF
  - `PASS` - Pandoc `3.10.2` and Chrome produced `docs/phase7_report.pdf`;
    the file is `95189` bytes with a `%PDF-1.4` header and `%%EOF` end marker.

### GATE-7

- `PASS` - the handoff GLB is explicitly identified and traceable, previews exist, comparison defects are documented, and the topology warning prevents any unsupported print-readiness claim.

### Project-plan status

- All seven planned phases are complete. Blender cleanup and print preparation remain explicitly out of scope for this plan.

## OCTREE-DENSITY FOLLOW-UP - Controlled generation from selected v005 settings

- Date: 2026-08-24
- Branch: `p8_octree_density_generation`
- Outcome: `PASS WITH WARNINGS`

### Scope completed

- Added configurable baseline, experiment, and reference-mesh inputs to `src/run_batch.py` without changing the original baseline configuration.
- Created `config/selected_v005.yaml` and `config/octree_density_experiments.yaml` to hold v005 settings fixed while varying only octree resolution.
- Generated exactly three lower-octree candidates at `192`, `160`, and `128` in `outputs/run_20260824_2332/`.
- Rendered the three candidates beside v005 and wrote the comparison contact sheet.
- Preserved the Phase 7 selected GLB; no handoff file was replaced.

### Verification

- `PASS` - dry run planned exactly three submissions and no baseline reuse.
- `PASS` - live ComfyUI workflow validation completed before submission.
- `PASS` - all three API history records report `success`, with a non-empty GLB, job manifest, submitted workflow, response, history, hash, and geometry record.
- `PASS WITH WARNINGS` - each new GLB is non-watertight with inconsistent winding; no print-readiness claim is made.
- `PASS` - contact sheet and all five required views per candidate exist.

### Result

- Recommended lower-density candidate: `leonardo_v003_seed424242_st40_cfg7p5_lat3072_oct160_thr0p60.glb` with `140582` faces, a 60.7% reduction from selected v005.
- Full results: `docs/results_summary.md` and `docs/phase8_octree_density_report.md`.

## HIGH-OCTREE FOLLOW-UP - Controlled refinement from v008 settings

- Date: 2026-08-24
- Branch: `p9_high_octree_refinement`
- Outcome: `PASS WITH WARNINGS`

### Scope completed

- Added high-octree configuration files that preserve v008 parameters and vary only octree resolution.
- Verified from the live ComfyUI schema that octree resolution accepts `16` through `512`.
- Generated exactly two new GLBs at octree `448` and `512` in `outputs/run_20260824_2339/`.
- Rendered both candidates beside v008 with all five fixed grayscale preview views and a contact sheet.
- Preserved the original Phase 7 selected handoff without automatic replacement.

### Verification

- `PASS` - dry run planned exactly two submissions and no baseline reuse.
- `PASS` - live workflow validation passed before submission; both ComfyUI history records report `success`.
- `PASS` - batch manifest, job manifests, submitted workflows, API response/history, hashes, meshes, and previews exist for both jobs.
- `PASS WITH WARNINGS` - both generated GLBs are non-watertight with inconsistent winding; no print-readiness claim is made.
- `PASS` - 11 unit tests and `pip check` passed; the external ComfyUI checkout remains unchanged.

### Result

- Visual recommendation: `leonardo_v003_seed424242_st20_cfg7p5_lat3072_oct512_thr0p60.glb`, with `1422876` faces.
- Review sheet: `outputs/run_20260824_2339/contact_sheet.png`.
- Full results: `docs/results_summary.md` and `docs/phase9_high_octree_report.md`.

## FINAL QUALITY SWEEP - Automated review and repository closeout

- Date: 2026-08-25
- Branch: `p11_final_quality_sweep`
- Outcome: `PASS WITH WARNINGS`

### Scope completed

- Added batch-integrated mesh-quality inspection for open boundary edges and length, non-manifold edges, degenerate faces, watertightness, and winding consistency.
- Added batch finalization that generates fixed previews, red boundary overlays, contact sheets, machine-readable metrics, and a mini-report under the batch directory.
- Ran 12 controlled octree-512 variants around the final visual reference: all submitted jobs succeeded with no overwrite.
- Recorded the appearance winner and lowest-measurable-defect winner in `outputs/run_20260825_0001/defect_report.md`.
- Rewrote `README.md` in English, preserved the existing GPLv2 `LICENSE`, credited Fernando Penaherrera V., documented setup/models/workflow/safety, and embedded four winner-view images.

### Verification

- `PASS` - 12 of 12 jobs report `SUCCESS`; the run manifest, submitted workflows, responses, histories, job manifests, hashes, GLBs, previews, and overlays exist.
- `PASS` - all 13 review candidates (reference plus 12 jobs) have five normal previews and five boundary-overlay views.
- `PASS` - the mini-report names an appearance winner and a lowest-defect winner with reproducible metrics.
- `PASS` - 13 unit tests and `pip check` pass.
- `PASS WITH WARNINGS` - all candidates remain non-watertight with inconsistent winding; no print-readiness claim is made.

### Final result

- Appearance winner: `leonardo_v003_seed424242_st20_cfg7p5_lat3072_oct512_thr0p60.glb`.
- Lowest measurable defects: `leonardo_v008_seed424242_st20_cfg6p5_lat3072_oct512_thr0p60.glb`.
- Branch is prepared for manual review and push; generated GLBs and batch data remain ignored by Git.
