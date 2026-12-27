import unittest

from tools.validate_abilities_data import validate


def valid_ability(**overrides):
    ability = {
        "ability_id": "overgrow",
        "name_es": "Espesura",
        "description_es": "Potencia ciertos movimientos de tipo planta.",
        "effect_key": "boost_grass_moves",
        "generation": 3,
    }
    ability.update(overrides)
    return ability


class AbilityCatalogTests(unittest.TestCase):
    def test_empty_catalog_is_valid(self):
        self.assertEqual(validate({"schema_version": 1, "abilities": []}), [])

    def test_valid_ability_is_accepted(self):
        self.assertEqual(validate({"schema_version": 1, "abilities": [valid_ability()]}), [])

    def test_duplicate_ids_are_rejected(self):
        errors = validate({"schema_version": 1, "abilities": [valid_ability(), valid_ability()]})
        self.assertTrue(any("duplicated" in error for error in errors))

    def test_empty_spanish_name_is_rejected(self):
        errors = validate({"schema_version": 1, "abilities": [valid_ability(name_es=" ")]})
        self.assertTrue(any(".name_es" in error for error in errors))

    def test_empty_description_is_rejected(self):
        errors = validate({"schema_version": 1, "abilities": [valid_ability(description_es="")]})
        self.assertTrue(any(".description_es" in error for error in errors))

    def test_generation_out_of_range_is_rejected(self):
        errors = validate({"schema_version": 1, "abilities": [valid_ability(generation=10)]})
        self.assertTrue(any(".generation" in error for error in errors))

    def test_generation_is_optional(self):
        ability = valid_ability()
        del ability["generation"]
        self.assertEqual(validate({"schema_version": 1, "abilities": [ability]}), [])

    def test_unknown_fields_are_rejected(self):
        errors = validate({"schema_version": 1, "abilities": [valid_ability(extra=True)]})
        self.assertTrue(any("unknown fields" in error for error in errors))


if __name__ == "__main__":
    unittest.main()
