import unittest

from src.parameter_expansion import expand_one_factor


class ParameterExpansionTests(unittest.TestCase):
    def test_expansion_preserves_baseline_and_value_order(self) -> None:
        baseline = {"seed": 424242, "steps": 20, "cfg": 7.5}

        expanded = expand_one_factor(baseline, "steps", [20, 30, 40])

        self.assertEqual([item["steps"] for item in expanded], [20, 30, 40])
        self.assertEqual([item["seed"] for item in expanded], [424242, 424242, 424242])
        self.assertEqual(baseline["steps"], 20)

    def test_expansion_requires_known_parameter(self) -> None:
        with self.assertRaises(ValueError):
            expand_one_factor({"steps": 20}, "cfg", [7.5])

    def test_expansion_requires_at_least_one_value(self) -> None:
        with self.assertRaises(ValueError):
            expand_one_factor({"steps": 20}, "steps", [])
