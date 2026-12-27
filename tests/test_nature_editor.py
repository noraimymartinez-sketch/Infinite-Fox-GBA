import importlib.util
import json
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SPEC = importlib.util.spec_from_file_location("validate_nature_editor", ROOT / "tools/validate_nature_editor.py")
MODULE = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(MODULE)

class NatureEditorPolicyTests(unittest.TestCase):
    def setUp(self):
        self.data = json.loads((ROOT / "data/project/nature-editor-policy.json").read_text(encoding="utf-8"))

    def test_accepts_project_policy(self):
        self.assertEqual(MODULE.validate(self.data), [])

    def test_requires_party_menu(self):
        self.data["access"]["entry_point"] = "bag"
        self.assertTrue(any("party menu" in e for e in MODULE.validate(self.data)))

    def test_rejects_mint_or_cost(self):
        self.data["cost"]["requires_mint"] = True
        self.assertTrue(any("free" in e for e in MODULE.validate(self.data)))

    def test_requires_all_25(self):
        self.data["behavior"]["selectable_natures"].pop()
        self.assertTrue(any("25 standard natures" in e for e in MODULE.validate(self.data)))

    def test_preserves_personality(self):
        self.data["behavior"]["preserve_personality_value"] = False
        self.assertTrue(any("preserve_personality_value" in e for e in MODULE.validate(self.data)))

if __name__ == "__main__":
    unittest.main()
