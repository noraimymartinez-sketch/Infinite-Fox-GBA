import importlib.util
import unittest
from pathlib import Path

MODULE_PATH = Path(__file__).resolve().parents[1] / "tools" / "validate_catalog_links.py"
SPEC = importlib.util.spec_from_file_location("validate_catalog_links", MODULE_PATH)
MODULE = importlib.util.module_from_spec(SPEC)
assert SPEC.loader is not None
SPEC.loader.exec_module(MODULE)

SPECIES = {"species": [{"species_key": "pikachu", "abilities": ["static"]}]}
FORMS = {"forms": [{"species_key": "pikachu", "form_kind": "regional", "region_key": "kanto"}]}
ABILITIES = {"abilities": [{"ability_key": "static"}]}
REGIONS = {"regions": [{"region_key": "kanto"}]}

class CatalogLinkTests(unittest.TestCase):
    def test_empty_draft_catalogs_are_valid(self):
        empty = {"species": []}
        self.assertEqual(MODULE.validate_links(empty, {"forms": []}, {"abilities": []}, {"regions": []}), [])

    def test_valid_references(self):
        self.assertEqual(MODULE.validate_links(SPECIES, FORMS, ABILITIES, REGIONS), [])

    def test_unknown_species_reference(self):
        bad = {"forms": [dict(FORMS["forms"][0], species_key="missingno")]}
        self.assertTrue(any("unknown species" in e for e in MODULE.validate_links(SPECIES, bad, ABILITIES, REGIONS)))

    def test_unknown_region_reference(self):
        bad = {"forms": [dict(FORMS["forms"][0], region_key="sinnoh")]}
        self.assertTrue(any("unknown region" in e for e in MODULE.validate_links(SPECIES, bad, ABILITIES, REGIONS)))

    def test_unknown_ability_reference(self):
        bad = {"species": [dict(SPECIES["species"][0], abilities=["missing_ability"])]}
        self.assertTrue(any("unknown ability" in e for e in MODULE.validate_links(bad, FORMS, ABILITIES, REGIONS)))

if __name__ == "__main__":
    unittest.main()
