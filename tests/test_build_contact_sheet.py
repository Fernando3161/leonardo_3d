from pathlib import Path
import unittest

from src.build_contact_sheet import label_for_mesh


class ContactSheetLabelTests(unittest.TestCase):
    def test_parameter_rich_mesh_name_is_labeled(self) -> None:
        mesh = Path("leonardo_v005_seed424242_st40_cfg7p5_lat3072_oct256_thr0p60.glb")
        self.assertEqual(
            label_for_mesh(mesh),
            "v005 | seed 424242 | st 40 | cfg 7p5 | oct 256 | thr 0p60",
        )

    def test_unrecognized_mesh_name_falls_back_to_stem(self) -> None:
        self.assertEqual(label_for_mesh(Path("candidate.glb")), "candidate")
