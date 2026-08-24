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
