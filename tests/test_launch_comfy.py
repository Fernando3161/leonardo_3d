import tempfile
import unittest
from pathlib import Path

from src.launch_comfy import build_command


class LaunchComfyTests(unittest.TestCase):
    def test_command_uses_project_owned_runtime_directories(self) -> None:
        with tempfile.TemporaryDirectory() as temp_dir:
            root = Path(temp_dir) / "leonardo"
            comfyui = Path(temp_dir) / "ComfyUI"
            (comfyui / "venv" / "Scripts").mkdir(parents=True)
            (comfyui / "main.py").touch()
            (comfyui / "venv" / "Scripts" / "python.exe").touch()

            command = build_command(comfyui, root, cache_none=True)

            self.assertIn(str(root / "data" / "comfy_input"), command)
            self.assertIn(str(root / "outputs" / "comfy"), command)
            self.assertIn(str(root / ".cache" / "comfy_temp"), command)
            self.assertIn("--cache-none", command)
            self.assertNotIn(str(comfyui / "output"), command)
