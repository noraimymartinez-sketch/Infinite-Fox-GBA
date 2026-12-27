import importlib.util
import unittest
from pathlib import Path

MODULE_PATH = Path(__file__).resolve().parents[1] / "tools" / "validate_progression_plan.py"
SPEC = importlib.util.spec_from_file_location("validate_progression_plan", MODULE_PATH)
MODULE = importlib.util.module_from_spec(SPEC)
assert SPEC.loader is not None
SPEC.loader.exec_module(MODULE)

VALID = {
    "schema_version": 1,
    "status": "design_draft_not_engine_implementation",
    "main_region": "kanto",
    "progression": [
        {"id":"start","region":"kanto","kind":"start","required":True,"description_es":"Inicio"},
        {"id":"league","region":"kanto","kind":"league","required":True,"description_es":"Liga"},
        {"id":"unlock","region":"kanto","kind":"unlock","required":True,"unlocks":["johto","hoenn"],"description_es":"Desbloqueo"},
        {"id":"johto","region":"johto","kind":"postgame","required":False,"description_es":"Johto"},
        {"id":"hoenn","region":"hoenn","kind":"postgame","required":False,"description_es":"Hoenn"}
    ]
}

class ProgressionPlanTests(unittest.TestCase):
    def test_valid_plan(self):
        self.assertEqual(MODULE.validate_plan(VALID), [])

    def test_rejects_postgame_before_unlock(self):
        bad = dict(VALID)
        bad["progression"] = [VALID["progression"][0], VALID["progression"][1], VALID["progression"][3], VALID["progression"][2], VALID["progression"][4]]
        self.assertTrue(any("before the unlock" in e for e in MODULE.validate_plan(bad)))

    def test_requires_both_postgame_regions(self):
        bad = dict(VALID)
        bad["progression"] = VALID["progression"][:-1]
        self.assertTrue(any("Hoenn" in e or "hoenn" in e for e in MODULE.validate_plan(bad)))

    def test_rejects_duplicate_ids(self):
        bad = dict(VALID)
        bad["progression"] = VALID["progression"] + [dict(VALID["progression"][-1])]
        self.assertTrue(any("duplicates" in e for e in MODULE.validate_plan(bad)))

    def test_unlock_must_include_both_regions(self):
        bad = dict(VALID)
        bad["progression"] = [dict(x) for x in VALID["progression"]]
        bad["progression"][2]["unlocks"] = ["johto"]
        self.assertTrue(any("unlocks must contain" in e for e in MODULE.validate_plan(bad)))

    def test_malformed_region_type_is_reported_not_crash(self):
        bad = dict(VALID)
        bad["progression"] = [dict(x) for x in VALID["progression"]]
        bad["progression"][0]["region"] = []
        self.assertTrue(any("region must be" in e for e in MODULE.validate_plan(bad)))

    def test_malformed_unlock_list_is_reported_not_crash(self):
        bad = dict(VALID)
        bad["progression"] = [dict(x) for x in VALID["progression"]]
        bad["progression"][2]["unlocks"] = [[]]
        self.assertTrue(any("unlocks must contain" in e for e in MODULE.validate_plan(bad)))

    def test_first_step_must_be_start(self):
        bad = dict(VALID)
        bad["progression"] = VALID["progression"][1:] + VALID["progression"][:1]
        self.assertTrue(any("first progression step" in e for e in MODULE.validate_plan(bad)))

if __name__ == "__main__":
    unittest.main()
