import unittest
from tools.validate_trainer_move_symbols import audit

class TrainerMoveSymbolAuditTests(unittest.TestCase):
    def test_accepts_known_move_keys_and_counts_slots(self):
        teams = {"trainer_teams": [{"difficulty_variants": {"normal": {"members": [{"moves": ["roost", "fake_out"]}]}}}]}
        registry = {"move_keys": ["roost", "fake_out"]}
        result = audit(teams, registry)
        self.assertEqual(result["move_slots"], 2)
        self.assertEqual(result["unknown_move_keys"], [])

    def test_reports_unknown_move_key(self):
        teams = {"trainer_teams": [{"difficulty_variants": {"normal": {"members": [{"moves": ["made_up_move"]}]}}}]}
        registry = {"move_keys": ["roost"]}
        result = audit(teams, registry)
        self.assertEqual(result["unknown_move_keys"], ["made_up_move"])

if __name__ == "__main__":
    unittest.main()
