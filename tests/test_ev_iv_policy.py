import unittest
from tools.validate_ev_iv_policy import validate_policy

VALID = {
    "schema_version": 1,
    "iv_policy": {
        "all_six_stats": 31,
        "applies_to": ["player", "opponent"],
        "creation_routes": ["wild", "trainer", "gift", "scripted", "egg", "runtime_generated"]
    },
    "ev_policy": {
        "max_per_stat": 252,
        "max_nonzero_stats": 3,
        "max_total": 756,
        "applies_to": ["player", "opponent"],
        "enforcement_points": ["creation", "vitamins", "battle_ev_gain", "trainer_data", "save_load", "editor"]
    },
    "implementation_status": "specification_only"
}


class EvIvPolicyTests(unittest.TestCase):
    def test_valid_policy(self):
        self.assertEqual(validate_policy(VALID), [])

    def test_rejects_wrong_per_stat_cap(self):
        data = {**VALID, "ev_policy": {**VALID["ev_policy"], "max_per_stat": 255}}
        self.assertTrue(any("max_per_stat" in error for error in validate_policy(data)))

    def test_requires_opponent_coverage(self):
        data = {**VALID, "iv_policy": {**VALID["iv_policy"], "applies_to": ["player"]}}
        self.assertTrue(any("applies_to" in error for error in validate_policy(data)))

    def test_requires_every_creation_route(self):
        data = {**VALID, "iv_policy": {**VALID["iv_policy"], "creation_routes": ["wild"]}}
        self.assertTrue(any("creation_routes" in error for error in validate_policy(data)))

    def test_status_cannot_claim_engine_implementation(self):
        data = {**VALID, "implementation_status": "implemented"}
        self.assertTrue(any("specification_only" in error for error in validate_policy(data)))

    def test_rejects_boolean_numeric_limit(self):
        data = {**VALID, "iv_policy": {**VALID["iv_policy"], "all_six_stats": True}}
        self.assertTrue(any("all_six_stats" in error for error in validate_policy(data)))


if __name__ == "__main__":
    unittest.main()
