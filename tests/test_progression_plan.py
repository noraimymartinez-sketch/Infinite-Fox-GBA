import importlib.util
import unittest
from pathlib import Path

MODULE_PATH = Path(__file__).resolve().parents[1] / "tools" / "validate_progression_plan.py"
SPEC = importlib.util.spec_from_file_location("validate_progression_plan", MODULE_PATH)
MODULE = importlib.util.module_from_spec(SPEC)
assert SPEC.loader is not None
SPEC.loader.exec_module(MODULE)

REGION_KEYS = ["kanto", "johto", "hoenn", "sevii_islands", "sinnoh", "unova", "kalos", "alola"]
VALID = {
    "schema_version": 1,
    "status": "design_draft_not_engine_implementation",
    "main_region": "kanto",
    "progression": [
        {"id":"start","region":"kanto","kind":"start","required":True,"description_es":"Inicio"},
        {"id":"league","region":"kanto","kind":"league","required":True,"description_es":"Liga"},
        {"id":"unlock_initial","region":"kanto","kind":"unlock","required":True,"unlocks":["johto","hoenn","sevii_islands"],"description_es":"Postgame inicial"},
        {"id":"johto","region":"johto","kind":"postgame","required":False,"description_es":"Johto"},
        {"id":"hoenn","region":"hoenn","kind":"postgame","required":False,"description_es":"Hoenn"},
        {"id":"sevii","region":"sevii_islands","kind":"postgame","required":False,"description_es":"Islas Sete"},
        {"id":"unlock_sinnoh","region":"hoenn","kind":"unlock","required":False,"unlocks":["sinnoh"],"description_es":"Sinnoh"},
        {"id":"sinnoh","region":"sinnoh","kind":"postgame","required":False,"description_es":"Sinnoh"},
        {"id":"unlock_unova","region":"sinnoh","kind":"unlock","required":False,"unlocks":["unova"],"description_es":"Teselia"},
        {"id":"unova","region":"unova","kind":"postgame","required":False,"description_es":"Teselia"},
        {"id":"unlock_kalos","region":"unova","kind":"unlock","required":False,"unlocks":["kalos"],"description_es":"Kalos"},
        {"id":"kalos","region":"kalos","kind":"postgame","required":False,"description_es":"Kalos"},
        {"id":"unlock_alola","region":"kalos","kind":"unlock","required":False,"unlocks":["alola"],"description_es":"Alola"},
        {"id":"alola","region":"alola","kind":"postgame","required":False,"description_es":"Alola"},
        {"id":"finale","region":"alola","kind":"finale","required":False,"description_es":"Final"}
    ]
}

class ProgressionPlanTests(unittest.TestCase):
    def test_valid_eight_region_plan(self):
        self.assertEqual(MODULE.validate_plan(VALID), [])

    def test_rejects_missing_region(self):
        bad = dict(VALID)
        bad["progression"] = [x for x in VALID["progression"] if x["region"] != "alola"]
        self.assertTrue(any("all eight regions" in e for e in MODULE.validate_plan(bad)))

    def test_rejects_missing_region_unlock(self):
        bad = {"schema_version":1,"status":"design_draft_not_engine_implementation","main_region":"kanto","progression":[dict(x) for x in VALID["progression"]]}
        bad["progression"][2]["unlocks"] = ["johto","hoenn"]
        self.assertTrue(any("every postgame region reachable" in e for e in MODULE.validate_plan(bad)))

    def test_rejects_duplicate_ids(self):
        bad = {"schema_version":1,"status":"design_draft_not_engine_implementation","main_region":"kanto","progression":[dict(x) for x in VALID["progression"]]+[dict(VALID["progression"][-1])]}
        self.assertTrue(any("duplicates" in e for e in MODULE.validate_plan(bad)))

    def test_rejects_unknown_region(self):
        bad = {"schema_version":1,"status":"design_draft_not_engine_implementation","main_region":"kanto","progression":[dict(x) for x in VALID["progression"]]}
        bad["progression"][0]["region"] = "paldea"
        self.assertTrue(any("eight campaign regions" in e for e in MODULE.validate_plan(bad)))

    def test_rejects_malformed_unlock_list(self):
        bad = {"schema_version":1,"status":"design_draft_not_engine_implementation","main_region":"kanto","progression":[dict(x) for x in VALID["progression"]]}
        bad["progression"][2]["unlocks"] = [[]]
        self.assertTrue(any("known region keys" in e for e in MODULE.validate_plan(bad)))

    def test_first_step_must_be_start(self):
        bad = {"schema_version":1,"status":"design_draft_not_engine_implementation","main_region":"kanto","progression":[dict(x) for x in VALID["progression"]]}
        bad["progression"] = bad["progression"][1:] + bad["progression"][:1]
        self.assertTrue(any("first progression step" in e for e in MODULE.validate_plan(bad)))

if __name__ == "__main__":
    unittest.main()
