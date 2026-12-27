import importlib.util
import json
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SPEC = importlib.util.spec_from_file_location("validate_battle_mechanics", ROOT / "tools" / "validate_battle_mechanics.py")
MODULE = importlib.util.module_from_spec(SPEC)
assert SPEC.loader is not None
SPEC.loader.exec_module(MODULE)

class BattleMechanicsTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.data = json.loads((ROOT / "data" / "systems" / "battle_mechanics.json").read_text(encoding="utf-8"))

    def test_all_five_mechanics_are_present(self):
        self.assertEqual(MODULE.validate(self.data), [])

    def test_each_mechanic_limited_to_once_per_battle(self):
        self.assertTrue(all(x["once_per_battle"] for x in self.data["mechanics"]))

    def test_only_one_major_phenomenon_can_be_used_per_battle(self):
        self.assertTrue(self.data["global_rules"]["one_major_battle_phenomenon_per_trainer_battle"])

    def test_mega_registry_includes_existing_and_original_species(self):
        refs = self.data["mega_form_registry"]
        self.assertTrue(any(x["species_id"] for x in refs))
        self.assertTrue(any(x["project_species_id"] for x in refs))

    def test_rejects_duplicate_mega_form_ids(self):
        bad = json.loads(json.dumps(self.data))
        bad["mega_form_registry"].append(dict(bad["mega_form_registry"][0]))
        self.assertTrue(any("unique" in e for e in MODULE.validate(bad)))

    def test_rejects_stacking_rule_disabled(self):
        bad = json.loads(json.dumps(self.data))
        bad["global_rules"]["one_major_battle_phenomenon_per_trainer_battle"] = False
        self.assertTrue(any("one_major_battle_phenomenon" in e for e in MODULE.validate(bad)))

if __name__ == "__main__":
    unittest.main()
