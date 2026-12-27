import importlib.util
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SPEC = importlib.util.spec_from_file_location("dexnav_rules", ROOT / "tools/dexnav_rules.py")
RULES = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(RULES)


class DexNavRulesTests(unittest.TestCase):
    def test_builds_route_index_with_forms_and_time(self):
        route = {"location_id": "route_1", "encounters": [{"species": "VULPIX", "generation": 1, "rarity": "rare", "min_level": 3, "max_level": 4, "weight": 5, "form_id": "alolan_vulpix"}]}
        result = RULES.build_route_index([route])
        self.assertEqual(result["route_1"][0]["form_id"], "alolan_vulpix")
        self.assertEqual(result["route_1"][0]["time"], "any")

    def test_rejects_duplicate_route_ids(self):
        with self.assertRaises(ValueError):
            RULES.build_route_index([{ "location_id": "r1" }, { "location_id": "r1" }])

    def test_search_rank_increases_to_cap(self):
        self.assertEqual(RULES.search_rank_after_success(9), 10)
        self.assertEqual(RULES.search_rank_after_success(10), 10)

    def test_search_rank_rejects_invalid_values(self):
        with self.assertRaises(ValueError):
            RULES.search_rank_after_success(11)

    def test_capture_chance_base_and_rank_bonus(self):
        self.assertEqual(RULES.capture_chance(0, 0), 30)
        self.assertEqual(RULES.capture_chance(4, 0), 50)

    def test_capture_chance_adds_limited_chain_bonus(self):
        self.assertEqual(RULES.capture_chance(4, 10), 52)
        self.assertEqual(RULES.capture_chance(10, 100), 85)

    def test_no_item_does_not_attempt_capture(self):
        result = RULES.attempt_direct_capture(0, 0, 0, 0, 0)
        self.assertEqual(result["status"], "no_item")

    def test_success_consumes_one_item_without_battle(self):
        result = RULES.attempt_direct_capture(0, 0, 2, 0, 99)
        self.assertEqual(result["status"], "captured")
        self.assertEqual(result["items_remaining"], 1)

    def test_failure_consumes_item_and_preserves_chain_if_target_stays(self):
        result = RULES.attempt_direct_capture(0, 8, 2, 99, 99)
        self.assertEqual(result["status"], "failed")
        self.assertEqual(result["items_remaining"], 1)
        self.assertEqual(result["chain_length"], 8)

    def test_escape_breaks_chain(self):
        result = RULES.attempt_direct_capture(0, 8, 1, 99, 0)
        self.assertEqual(result["status"], "escaped")
        self.assertEqual(result["chain_length"], 0)

    def test_rejects_invalid_roll(self):
        with self.assertRaises(ValueError):
            RULES.attempt_direct_capture(0, 0, 1, 100, 0)

if __name__ == "__main__":
    unittest.main()
