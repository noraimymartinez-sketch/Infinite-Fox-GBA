import unittest
from tools.validate_trainer_nature_alignment import NATURES

class TrainerNatureAlignmentTests(unittest.TestCase):
    def test_nature_boost_and_penalty_stats_are_distinct(self):
        for nature, (boosted, lowered) in NATURES.items():
            with self.subTest(nature=nature):
                self.assertNotEqual(boosted, lowered)

    def test_standard_competitive_natures_are_present(self):
        self.assertIn("adamant", NATURES)
        self.assertIn("modest", NATURES)
        self.assertIn("jolly", NATURES)
        self.assertIn("timid", NATURES)

if __name__ == "__main__":
    unittest.main()
