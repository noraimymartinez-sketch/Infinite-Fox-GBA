import importlib.util
import unittest
from pathlib import Path

MODULE_PATH = Path(__file__).resolve().parents[1] / "tools" / "validate_regions_data.py"
SPEC = importlib.util.spec_from_file_location("validate_regions_data", MODULE_PATH)
MODULE = importlib.util.module_from_spec(SPEC)
assert SPEC.loader is not None
SPEC.loader.exec_module(MODULE)

REGIONS = [
    {"region_key":"kanto","name_es":"Kanto","role":"main","gameplay_order":1,"unlock":"start"},
    {"region_key":"johto","name_es":"Johto","role":"postgame","gameplay_order":2,"unlock":"postgame"},
]

class RegionCatalogTests(unittest.TestCase):
    def test_valid_catalog(self):
        self.assertEqual(MODULE.validate_catalog({"schema_version":1,"regions":REGIONS}), [])

    def test_empty_catalog_allowed_for_draft(self):
        self.assertEqual(MODULE.validate_catalog({"schema_version":1,"regions":[]}), [])

    def test_requires_one_main_region_when_populated(self):
        self.assertTrue(any("exactly one main" in e for e in MODULE.validate_catalog({"schema_version":1,"regions":REGIONS[1:]})))

    def test_duplicate_keys(self):
        self.assertTrue(any("duplicates" in e for e in MODULE.validate_catalog({"schema_version":1,"regions":REGIONS+[REGIONS[0]]})))

    def test_duplicate_order(self):
        bad = [dict(REGIONS[0]), dict(REGIONS[1], gameplay_order=1)]
        self.assertTrue(any("gameplay_order duplicates" in e for e in MODULE.validate_catalog({"schema_version":1,"regions":bad})))

    def test_main_region_must_start_unlocked(self):
        bad = [dict(REGIONS[0], unlock="postgame")]
        self.assertTrue(any("main region" in e for e in MODULE.validate_catalog({"schema_version":1,"regions":bad})))

    def test_postgame_region_unlock(self):
        bad = [dict(REGIONS[1], unlock="start")]
        self.assertTrue(any("postgame region" in e for e in MODULE.validate_catalog({"schema_version":1,"regions":bad})))

    def test_malformed_role_type_is_reported_not_crash(self):
        bad = [dict(REGIONS[0], role=[])]
        self.assertTrue(any(".role is invalid" in e for e in MODULE.validate_catalog({"schema_version":1,"regions":bad})))

    def test_boolean_is_not_valid_order(self):
        bad = [dict(REGIONS[0], gameplay_order=True)]
        self.assertTrue(any("positive integer" in e for e in MODULE.validate_catalog({"schema_version":1,"regions":bad})))

if __name__ == "__main__":
    unittest.main()
