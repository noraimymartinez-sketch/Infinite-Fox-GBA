import importlib.util
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SPEC = importlib.util.spec_from_file_location("validate_route1_encounters", ROOT / "tools/validate_kanto_route1_encounters.py")
MODULE = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(MODULE)

class Route1EncounterTests(unittest.TestCase):
    def setUp(self):
        self.data = {
            "schema_version": 1, "region": "kanto", "location_id": "route_1",
            "implementation_status": "design_only", "encounter_method": "grass",
            "encounters": [
                {"species": "PIDGEY", "min_level": 2, "max_level": 4, "weight": 60},
                {"species": "RATTATA", "min_level": 2, "max_level": 4, "weight": 40}
            ],
            "design_rules": {"weights_total": 100}
        }

    def test_accepts_valid_table(self):
        self.assertEqual(MODULE.validate(self.data), [])

    def test_rejects_weights_not_totaling_100(self):
        self.data["encounters"][0]["weight"] = 50
        self.assertTrue(any("sum to 100" in e for e in MODULE.validate(self.data)))

    def test_rejects_duplicate_species(self):
        self.data["encounters"][1]["species"] = "PIDGEY"
        self.assertTrue(any("duplicate species" in e for e in MODULE.validate(self.data)))

    def test_rejects_invalid_level_range(self):
        self.data["encounters"][0]["min_level"] = 0
        self.assertTrue(any("invalid level range" in e for e in MODULE.validate(self.data)))

    def test_rejects_runtime_implementation_claim(self):
        self.data["implementation_status"] = "implemented"
        self.assertTrue(any("design_only" in e for e in MODULE.validate(self.data)))

if __name__ == "__main__":
    unittest.main()
