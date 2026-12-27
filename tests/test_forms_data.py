import importlib.util
import unittest
from pathlib import Path

MODULE_PATH = Path(__file__).resolve().parents[1] / "tools" / "validate_forms_data.py"
SPEC = importlib.util.spec_from_file_location("validate_forms_data", MODULE_PATH)
MODULE = importlib.util.module_from_spec(SPEC)
assert SPEC.loader is not None
SPEC.loader.exec_module(MODULE)

VALID = {
    "form_key": "example_regional",
    "species_key": "example_species",
    "form_kind": "regional",
    "region_key": "kanto",
    "name_es": "Ejemplo regional",
}

class FormCatalogTests(unittest.TestCase):
    def test_empty_catalog_is_valid(self):
        self.assertEqual(MODULE.validate_catalog({"schema_version": 1, "forms": []}), [])

    def test_valid_regional_form(self):
        self.assertEqual(MODULE.validate_catalog({"schema_version": 1, "forms": [VALID]}), [])

    def test_missing_required_field(self):
        item = dict(VALID)
        del item["species_key"]
        self.assertTrue(any("missing" in e for e in MODULE.validate_catalog({"schema_version": 1, "forms": [item]})))

    def test_duplicate_form_key(self):
        self.assertTrue(any("duplicates" in e for e in MODULE.validate_catalog({"schema_version": 1, "forms": [VALID, VALID]})))

    def test_invalid_identifier(self):
        item = dict(VALID, form_key="Invalid-Key")
        self.assertTrue(any("form_key" in e for e in MODULE.validate_catalog({"schema_version": 1, "forms": [item]})))

    def test_regional_form_requires_region(self):
        item = dict(VALID, region_key=None)
        self.assertTrue(any("region_key" in e for e in MODULE.validate_catalog({"schema_version": 1, "forms": [item]})))

    def test_non_regional_form_rejects_region(self):
        item = dict(VALID, form_kind="cosmetic", region_key="kanto")
        self.assertTrue(any("must be null" in e for e in MODULE.validate_catalog({"schema_version": 1, "forms": [item]})))

    def test_valid_convergent_form(self):
        item = dict(VALID, form_key="convergent_species", form_kind="convergent", region_key="alola", convergent_species_key="pokemon_example")
        self.assertEqual(MODULE.validate_catalog({"schema_version": 1, "forms": [item]}), [])

    def test_convergent_form_requires_its_own_species_key(self):
        item = dict(VALID, form_key="convergent_species", form_kind="convergent", region_key="alola")
        self.assertTrue(any("convergent_species_key" in e for e in MODULE.validate_catalog({"schema_version": 1, "forms": [item]})))

    def test_unknown_form_kind(self):
        item = dict(VALID, form_kind="unknown")
        self.assertTrue(any("form_kind" in e for e in MODULE.validate_catalog({"schema_version": 1, "forms": [item]})))

if __name__ == "__main__":
    unittest.main()
