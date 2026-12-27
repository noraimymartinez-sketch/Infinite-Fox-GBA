import unittest
from tools.validate_trainer_moveset_audit import validate

class TrainerMovesetAuditTests(unittest.TestCase):
    def test_audit_totals_are_consistent(self):
        summary = validate()
        self.assertEqual(summary["move_slots"], 4999)
        self.assertEqual(summary["physical_slots"] + summary["special_slots"] + summary["status_slots"], 4999)

    def test_no_unknown_move_symbols(self):
        self.assertEqual(validate()["unknown_moves"], [])

    def test_flags_are_review_candidates_not_automatic_errors(self):
        summary = validate()
        self.assertGreater(summary["attack_ev_without_physical_move_count"], 0)
        self.assertGreater(summary["sp_attack_ev_without_special_move_count"], 0)

if __name__ == "__main__":
    unittest.main()
