import unittest
from tools.validate_upstream_species_symbol_map import validate
class UpstreamSpeciesSymbolMapTests(unittest.TestCase):
    def test_current_registry_map_is_complete_and_consistent(self):
        summary,errors=validate()
        self.assertEqual(errors,[])
        self.assertEqual(summary["regional_forms"],30)
        self.assertEqual(summary["regional_base_symbols_resolved"],30)
        self.assertEqual(summary["convergent_forms"],20)
        self.assertEqual(summary["special_forms"],17)
        self.assertEqual(summary["mega_registry"],101)
        self.assertEqual(summary["mega_base_symbols_resolved"],99)
        self.assertEqual(summary["official_mega_targets_resolved"],48)
        self.assertEqual(summary["custom_mega_targets_required"],53)
        self.assertEqual(summary["special_species_resolved_in_project"],17)
        self.assertEqual(summary["mega_project_species_references_missing"],1)
if __name__=="__main__":unittest.main()
