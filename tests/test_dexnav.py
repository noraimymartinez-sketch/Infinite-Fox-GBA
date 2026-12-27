import importlib.util
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SPEC = importlib.util.spec_from_file_location("validate_dexnav", ROOT / "tools/validate_dexnav.py")
MODULE = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(MODULE)

class DexNavTests(unittest.TestCase):
    def setUp(self):
        self.dexnav = {
            "schema_version": 1, "implementation_status": "design_only",
            "search": {"search_rank_max": 10},
            "route_index": {k: True for k in ("shows_species_by_route", "shows_generation", "shows_forms", "shows_rarity", "shows_seen_and_caught")},
            "direct_capture": {"enabled": True, "starts_battle": False, "requires_capture_item": True,
                "consumes_item_on_attempt": True, "success_chance": {"minimum_percent": 10, "base_percent": 30, "maximum_percent": 85, "per_search_rank_percent": 5},
                "failed_attempt": {"base_escape_percent": 20, "chain_breaks_on_escape": True}}
        }
        self.route = {"implementation_status": "design_only", "encounters": [
            {"species": f"MON_{g}", "generation": g, "weight": w, "rarity": "common"}
            for g, w in zip(range(1, 10), [20, 15, 15, 10, 10, 10, 8, 6, 6])
        ]}

    def test_accepts_valid_contract(self):
        self.assertEqual(MODULE.validate(self.dexnav, self.route), [])

    def test_requires_capture_without_battle(self):
        self.dexnav["direct_capture"]["starts_battle"] = True
        self.assertTrue(any("must not start a battle" in e for e in MODULE.validate(self.dexnav, self.route)))

    def test_rejects_guaranteed_capture(self):
        self.dexnav["direct_capture"]["success_chance"]["maximum_percent"] = 100
        self.assertTrue(any("must not become guaranteed" in e for e in MODULE.validate(self.dexnav, self.route)))

    def test_requires_all_generations_in_initial_route(self):
        self.route["encounters"].pop()
        self.assertTrue(any("generations 1 through 9" in e for e in MODULE.validate(self.dexnav, self.route)))

    def test_rejects_missing_generation(self):
        self.route["encounters"][0]["generation"] = 10
        self.assertTrue(any("invalid generation" in e for e in MODULE.validate(self.dexnav, self.route)))

    def test_requires_design_only(self):
        self.dexnav["implementation_status"] = "implemented"
        self.assertTrue(any("design_only" in e for e in MODULE.validate(self.dexnav, self.route)))

if __name__ == "__main__":
    unittest.main()
