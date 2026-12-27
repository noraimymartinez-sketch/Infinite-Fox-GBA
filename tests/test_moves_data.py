import unittest

from tools.validate_moves_data import validate


def valid_move(**overrides):
    move = {
        "move_id": "ember",
        "name_es": "Ascuas",
        "type": "fire",
        "category": "special",
        "power": 40,
        "accuracy": 100,
        "pp": 25,
        "priority": 0,
        "target": "single_opponent",
        "effect_key": "standard_damage",
    }
    move.update(overrides)
    return move


class MoveCatalogTests(unittest.TestCase):
    def test_empty_catalog_is_valid(self):
        self.assertEqual(validate({"schema_version": 1, "moves": []}), [])

    def test_valid_move_is_accepted(self):
        self.assertEqual(validate({"schema_version": 1, "moves": [valid_move()]}), [])

    def test_duplicate_ids_are_rejected(self):
        errors = validate({"schema_version": 1, "moves": [valid_move(), valid_move()]})
        self.assertTrue(any("duplicated" in error for error in errors))

    def test_unknown_type_is_rejected(self):
        errors = validate({"schema_version": 1, "moves": [valid_move(type="cosmic")]})
        self.assertTrue(any(".type is invalid" in error for error in errors))

    def test_out_of_range_power_is_rejected(self):
        errors = validate({"schema_version": 1, "moves": [valid_move(power=251)]})
        self.assertTrue(any(".power" in error for error in errors))

    def test_accuracy_can_be_null(self):
        self.assertEqual(validate({"schema_version": 1, "moves": [valid_move(accuracy=None)]}), [])

    def test_invalid_priority_is_rejected(self):
        errors = validate({"schema_version": 1, "moves": [valid_move(priority=8)]})
        self.assertTrue(any(".priority" in error for error in errors))

    def test_extra_fields_are_rejected(self):
        move = valid_move(unreviewed_field=True)
        errors = validate({"schema_version": 1, "moves": [move]})
        self.assertTrue(any("unknown fields" in error for error in errors))


if __name__ == "__main__":
    unittest.main()
