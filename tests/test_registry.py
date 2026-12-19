"""Small stdlib-only tests for the component registry."""
import json
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]

class RegistryTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.data = json.loads((ROOT / "components/sources.json").read_text(encoding="utf-8"))

    def test_eight_initial_components_are_registered(self):
        self.assertEqual(len(self.data["components"]), 8)

    def test_component_ids_are_unique(self):
        ids = [component["id"] for component in self.data["components"]]
        self.assertEqual(len(ids), len(set(ids)))

    def test_all_refs_are_explicit(self):
        for component in self.data["components"]:
            with self.subTest(component=component["id"]):
                self.assertTrue(component["ref"].strip())
                self.assertTrue(component["repository"].endswith(".git"))

if __name__ == "__main__":
    unittest.main()
