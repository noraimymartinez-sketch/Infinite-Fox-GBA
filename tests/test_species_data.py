"""Tests for the species catalog validator."""
import unittest

from tools.validate_species_data import validate_catalog


def valid_entry():
    return {
        "dex_id": 1,
        "species_key": "sample_species",
        "name_es": "Especie de prueba",
        "description_es": "Descripción suficientemente larga para validar la ficha.",
        "generation": 1,
        "types": ["grass", "poison"],
        "base_stats": {
            "hp": 45, "attack": 49, "defense": 49,
            "sp_attack": 65, "sp_defense": 65, "speed": 45,
        },
        "abilities": ["overgrow"],
    }


class SpeciesCatalogTests(unittest.TestCase):
    def test_empty_scaffold_is_valid(self):
        self.assertEqual(validate_catalog({"schema_version": 1, "species": []}), [])

    def test_valid_species_is_accepted(self):
        self.assertEqual(validate_catalog({"schema_version": 1, "species": [valid_entry()]}), [])

    def test_duplicate_dex_id_is_rejected(self):
        second = valid_entry()
        second["species_key"] = "another_species"
        self.assertTrue(validate_catalog({"schema_version": 1, "species": [valid_entry(), second]}))

    def test_duplicate_species_key_is_rejected(self):
        second = valid_entry()
        second["dex_id"] = 2
        self.assertTrue(validate_catalog({"schema_version": 1, "species": [valid_entry(), second]}))

    def test_missing_spanish_description_is_rejected(self):
        entry = valid_entry()
        del entry["description_es"]
        self.assertTrue(validate_catalog({"schema_version": 1, "species": [entry]}))

    def test_short_spanish_description_is_rejected(self):
        entry = valid_entry()
        entry["description_es"] = "Corta"
        self.assertTrue(validate_catalog({"schema_version": 1, "species": [entry]}))

    def test_invalid_type_is_rejected(self):
        entry = valid_entry()
        entry["types"] = ["cosmic"]
        self.assertTrue(validate_catalog({"schema_version": 1, "species": [entry]}))

    def test_stat_outside_range_is_rejected(self):
        entry = valid_entry()
        entry["base_stats"]["hp"] = 0
        self.assertTrue(validate_catalog({"schema_version": 1, "species": [entry]}))

    def test_missing_stat_is_rejected(self):
        entry = valid_entry()
        del entry["base_stats"]["speed"]
        self.assertTrue(validate_catalog({"schema_version": 1, "species": [entry]}))

    def test_invalid_ability_identifier_is_rejected(self):
        entry = valid_entry()
        entry["abilities"] = ["Ability With Spaces"]
        self.assertTrue(validate_catalog({"schema_version": 1, "species": [entry]}))

    def test_boolean_is_not_accepted_as_dex_id(self):
        entry = valid_entry()
        entry["dex_id"] = True
        self.assertTrue(validate_catalog({"schema_version": 1, "species": [entry]}))


if __name__ == "__main__":
    unittest.main()
