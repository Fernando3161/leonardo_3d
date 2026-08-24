import unittest
from pathlib import Path

from src.validate_workflow import MUTATION_PATHS, validate_workflows


class WorkflowMutationTests(unittest.TestCase):
    def test_each_baseline_parameter_has_one_unique_mutation_path(self) -> None:
        self.assertEqual(len(MUTATION_PATHS), len(set(MUTATION_PATHS.values())))

    def test_workflow_files_pass_static_validation(self) -> None:
        root = Path(__file__).resolve().parents[1]
        self.assertEqual(validate_workflows(root), [])
