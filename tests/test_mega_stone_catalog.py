import unittest
from tools.validate_mega_stone_catalog import validate

class MegaStoneCatalogTests(unittest.TestCase):
    def test_catalog_matches_wave_three_registry(self):
        validate()

if __name__ == "__main__":
    unittest.main()
