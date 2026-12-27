import unittest
from tools.validate_trainer_species_type_registry import validate

class TrainerSpeciesTypeRegistryTests(unittest.TestCase):
    def test_all_missing_trainer_species_have_types(self):
        summary = validate()
        self.assertEqual(summary["species_count"], 69)
        self.assertEqual(summary["unresolved"], 0)

    def test_registry_is_static_and_provenance_is_not_overclaimed(self):
        summary = validate()
        self.assertEqual(summary["direct_species_info"], 66)
        self.assertEqual(summary["family_type_macro_resolved"], 3)

if __name__ == "__main__":
    unittest.main()
