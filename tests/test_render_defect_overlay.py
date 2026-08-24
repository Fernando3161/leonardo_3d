import unittest

import numpy as np

from src.mesh_quality import boundary_edges


class BoundaryEdgeTests(unittest.TestCase):
    def test_single_triangle_has_three_open_edges(self) -> None:
        faces = np.array([[0, 1, 2]], dtype=np.int64)
        self.assertEqual(len(boundary_edges(faces)), 3)

    def test_closed_tetrahedron_has_no_open_edges(self) -> None:
        faces = np.array(
            [[0, 1, 2], [0, 3, 1], [1, 3, 2], [2, 3, 0]],
            dtype=np.int64,
        )
        self.assertEqual(len(boundary_edges(faces)), 0)
