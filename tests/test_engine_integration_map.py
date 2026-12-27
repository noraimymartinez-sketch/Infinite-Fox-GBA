import unittest
from tools.validate_engine_integration_map import load, validate

class EngineIntegrationMapTests(unittest.TestCase):
    def test_all_design_forms_are_tracked_and_not_mislabeled(self):
        root = __import__("pathlib").Path(__file__).resolve().parents[1]
        plan = load("data/project/engine-integration-map.json")
        battle = load("data/systems/battle_mechanics.json")
        forms = load("data/forms/forms.json")
        self.assertEqual(validate(plan, battle, forms), [])

if __name__ == "__main__":
    unittest.main()
