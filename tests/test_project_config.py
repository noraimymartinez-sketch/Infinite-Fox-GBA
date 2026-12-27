"""Unit tests for project configuration validation."""
import unittest

from tools.validate_project_data import validate_config


def valid_config():
    return {
        "project": "Pokemon Infinite Regions",
        "version": "0.1.0-dev",
        "base_game": "Pokemon Emerald",
        "target_revision": "USA Rev 1",
        "language": "es",
        "regions": {"main": ["Kanto"], "postgame": ["Johto", "Hoenn"]},
        "gameplay_rules": {
            "perfect_ivs": True,
            "ev_cap_per_stat": 252,
            "ev_max_nonzero_stats": 3,
            "ev_total_cap": 756,
        },
        "status": "design-and-tooling",
    }


class ProjectConfigTests(unittest.TestCase):
    def test_current_project_configuration_is_valid(self):
        self.assertEqual(validate_config(valid_config()), [])

    def test_non_object_root_is_rejected(self):
        self.assertTrue(validate_config([]))

    def test_missing_required_key_is_reported(self):
        data = valid_config()
        del data["version"]
        self.assertTrue(any("version" in error for error in validate_config(data)))

    def test_wrong_main_region_is_rejected(self):
        data = valid_config()
        data["regions"]["main"] = ["Hoenn"]
        self.assertTrue(validate_config(data))

    def test_missing_postgame_region_is_rejected(self):
        data = valid_config()
        data["regions"]["postgame"] = ["Johto"]
        self.assertTrue(validate_config(data))

    def test_boolean_cannot_be_replaced_by_integer_one(self):
        data = valid_config()
        data["gameplay_rules"]["perfect_ivs"] = 1
        self.assertTrue(validate_config(data))

    def test_wrong_ev_cap_is_rejected(self):
        data = valid_config()
        data["gameplay_rules"]["ev_cap_per_stat"] = 255
        self.assertTrue(validate_config(data))

    def test_empty_project_name_is_rejected(self):
        data = valid_config()
        data["project"] = " "
        self.assertTrue(validate_config(data))


if __name__ == "__main__":
    unittest.main()
