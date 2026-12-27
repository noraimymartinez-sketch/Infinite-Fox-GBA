import importlib.util
import json
import unittest
from pathlib import Path
ROOT = Path(__file__).resolve().parents[1]
SPEC = importlib.util.spec_from_file_location("validate_battle_item_progression", ROOT / "tools" / "validate_battle_item_progression.py")
MODULE = importlib.util.module_from_spec(SPEC)
assert SPEC.loader is not None
SPEC.loader.exec_module(MODULE)
class BattleItemProgressionTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.data = json.loads((ROOT / "data" / "systems" / "battle-item-progression.json").read_text(encoding="utf-8"))
    def test_progression_contract_is_valid(self):
        self.assertEqual(MODULE.validate(self.data), [])
    def test_five_mechanics_have_distinct_key_items(self):
        items = [m["key_item"]["item_id"] for m in self.data["mechanics"]]
        self.assertEqual(len(items), len(set(items)))
    def test_all_z_and_tera_types_are_available_in_catalog(self):
        self.assertEqual(len(self.data["z_crystal_types"]), 18)
        self.assertEqual(set(self.data["z_crystal_types"]), set(self.data["tera_shard_types"]))
    def test_optional_rare_rewards_do_not_gate_main_story(self):
        self.assertTrue(self.data["global_rules"]["rare_items_are_never_required_for_main_story"])
    def test_no_unlimited_early_farming(self):
        self.assertTrue(self.data["global_rules"]["no_unlimited_early_farming"])
    def test_rejects_missing_key_item(self):
        bad = json.loads(json.dumps(self.data))
        bad["mechanics"][0]["key_item"]["item_id"] = ""
        self.assertTrue(any("key item" in e for e in MODULE.validate(bad)))
if __name__ == "__main__": unittest.main()
