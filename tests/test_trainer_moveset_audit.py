import unittest
from tools.validate_trainer_moveset_audit import validate, validate_followup

class TrainerMovesetAuditTests(unittest.TestCase):
    def test_category_totals_are_consistent(self):
        summary = validate()
        self.assertEqual(summary["move_slots"], 4999)
        self.assertEqual(summary["physical_slots"] + summary["special_slots"] + summary["status_slots"], 4999)

    def test_offensive_ev_mismatches_were_corrected(self):
        summary = validate()
        self.assertEqual(summary["attack_ev_without_physical_move_count"], 0)
        self.assertEqual(summary["sp_attack_ev_without_special_move_count"], 0)
        self.assertEqual(summary["offensive_ev_category_corrections"]["total"], 255)

    def test_low_accuracy_review_is_complete_and_non_destructive(self):
        summary = validate_followup()
        self.assertEqual(summary["low_accuracy_slots"], 274)

    def test_stab_scope_is_explicitly_partial(self):
        summary = validate_followup()
        self.assertEqual(summary["stab_species_checked"], 25)
        self.assertEqual(summary["stab_species_unknown"], 69)

if __name__ == "__main__":
    unittest.main()
