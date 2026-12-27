import unittest
from tools.validate_trainer_compatibility import STONE_SPECIES

class TrainerCompatibilityTests(unittest.TestCase):
    def test_mega_stone_species_map(self):
        self.assertEqual(STONE_SPECIES["metagrossite"], "metagross")
        self.assertEqual(STONE_SPECIES["gardevoirite"], "gardevoir")
        self.assertEqual(STONE_SPECIES["charizardite_x"], "charizard")
        self.assertEqual(STONE_SPECIES["charizardite_y"], "charizard")
        self.assertEqual(STONE_SPECIES["scizorite"], "scizor")

    def test_every_mega_stone_has_one_species_rule(self):
        self.assertEqual(len(STONE_SPECIES), 5)
        self.assertTrue(all(STONE_SPECIES.values()))

if __name__ == "__main__":
    unittest.main()
