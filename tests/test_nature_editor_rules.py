import importlib.util
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SPEC = importlib.util.spec_from_file_location("nature_editor_rules", ROOT / "tools/nature_editor_rules.py")
RULES = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(RULES)

class NatureEditorRulesTests(unittest.TestCase):
    def test_all_25_natures(self):
        self.assertEqual(len(RULES.NATURES), 25)

    def test_free_change_preserves_personality_and_other_data(self):
        original = {"personality": 123456, "nature_override": "hardy", "ivs": {"hp": 31}}
        changed = RULES.change_nature(original, "jolly")
        self.assertEqual(changed["nature_override"], "jolly")
        self.assertEqual(changed["personality"], 123456)
        self.assertEqual(changed["ivs"], {"hp": 31})
        self.assertEqual(original["nature_override"], "hardy")

    def test_neutral_nature_and_hp(self):
        for stat in RULES.STAT_KEYS:
            self.assertEqual(RULES.nature_stat_multiplier("serious", stat), 1.0)
        for nature in RULES.NATURES:
            self.assertEqual(RULES.nature_stat_multiplier(nature, "hp"), 1.0)

    def test_positive_negative_and_unaffected_stats(self):
        self.assertEqual(RULES.nature_stat_multiplier("adamant", "attack"), 1.1)
        self.assertEqual(RULES.nature_stat_multiplier("adamant", "sp_attack"), 0.9)
        self.assertEqual(RULES.nature_stat_multiplier("adamant", "speed"), 1.0)

    def test_rejects_battle_egg_and_unowned_targets(self):
        for kwargs in ({"in_battle": True}, {"is_egg": True}, {"is_owned": False}):
            with self.assertRaises(ValueError):
                RULES.change_nature({}, "modest", **kwargs)

    def test_rejects_unknown_nature(self):
        with self.assertRaises(ValueError):
            RULES.change_nature({}, "unknown")

if __name__ == "__main__":
    unittest.main()
