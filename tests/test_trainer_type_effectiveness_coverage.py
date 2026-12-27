import unittest
from tools.validate_trainer_type_effectiveness_coverage import validate

class TrainerTypeEffectivenessCoverageTests(unittest.TestCase):
    def test_team_and_member_totals(self):
        summary = validate()
        self.assertEqual(summary["team_variants"], 288)
        self.assertEqual(summary["member_occurrences"], 1335)

    def test_stab_exceptions_are_explicit(self):
        summary = validate()
        self.assertEqual(summary["member_occurrences_without_damaging_stab"], 26)
        self.assertEqual(summary["team_variants_with_at_least_one_member_without_stab"], 26)

    def test_type_chart_coverage_scope(self):
        summary = validate()
        self.assertEqual(summary["defensive_types"], 18)
        self.assertEqual(summary["dual_type_matchups_per_team"], 153)
        self.assertEqual(summary["unique_damaging_moves_used"], 95)

if __name__ == "__main__":
    unittest.main()
