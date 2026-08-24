import unittest

from src.naming import decimal_token, mesh_filename


class NamingTests(unittest.TestCase):
    def test_mesh_filename_encodes_required_parameters(self) -> None:
        self.assertEqual(
            mesh_filename(
                version=3,
                seed=424242,
                steps=30,
                cfg=7.5,
                latent_resolution=3072,
                octree_resolution=384,
                threshold=0.6,
            ),
            "leonardo_v003_seed424242_st30_cfg7p5_lat3072_oct384_thr0p60.glb",
        )

    def test_decimal_token_uses_p_for_decimal_point(self) -> None:
        self.assertEqual(decimal_token(0.5, places=2), "0p50")

    def test_mesh_filename_rejects_non_positive_version(self) -> None:
        with self.assertRaises(ValueError):
            mesh_filename(
                version=0,
                seed=1,
                steps=20,
                cfg=7.5,
                latent_resolution=3072,
                octree_resolution=256,
                threshold=0.6,
            )
