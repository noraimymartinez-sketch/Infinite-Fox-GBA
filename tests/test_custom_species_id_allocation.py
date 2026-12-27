import json, unittest
from pathlib import Path
from tools.build_custom_species_id_allocation import build_expected, MAP_PATH, ALLOCATION_PATH

class CustomSpeciesIdAllocationTests(unittest.TestCase):
    def test_allocation_matches_current_registries(self):
        mapping=json.loads(MAP_PATH.read_text(encoding="utf-8"))
        actual=json.loads(ALLOCATION_PATH.read_text(encoding="utf-8"))
        expected=build_expected(mapping)
        self.assertEqual(actual,expected)
        self.assertEqual(actual["counts"]["custom_base_species"],31)
        self.assertEqual(actual["counts"]["regional_forms"],30)
        self.assertEqual(actual["counts"]["awakening_forms"],17)
        self.assertEqual(actual["counts"]["custom_mega_forms"],53)
        self.assertEqual(actual["counts"]["total_custom_species_ids"],131)
        self.assertEqual(actual["counts"]["first_proposed_id"],1573)
        self.assertEqual(actual["counts"]["last_proposed_id"],1703)
        self.assertEqual(actual["counts"]["proposed_custom_end_id"],1704)
        self.assertEqual(len({x["symbol"] for x in actual["entries"]}),131)
        self.assertEqual(len({x["id"] for x in actual["entries"]}),131)
if __name__=="__main__":unittest.main()
