import copy
import json
import unittest
from pathlib import Path
from tools.validate_kanto_route1_scene import validate

SCENE = json.loads((Path(__file__).resolve().parents[1] / "data/regions/kanto-route-1-scene.json").read_text(encoding="utf-8"))


class Route1SceneTests(unittest.TestCase):
    def test_scene_is_valid(self):
        self.assertEqual(validate(SCENE), [])

    def test_requires_pallet_town_unlock(self):
        data = copy.deepcopy(SCENE)
        data["entry_requirements"] = []
        self.assertTrue(any("unlock" in error for error in validate(data)))

    def test_rejects_unknown_speaker(self):
        data = copy.deepcopy(SCENE)
        data["dialogue"][0]["speaker"] = "missing_character"
        self.assertTrue(any("speaker" in error for error in validate(data)))

    def test_species_pool_stays_pending(self):
        data = copy.deepcopy(SCENE)
        data["encounter_design"]["species_pool_status"] = "implemented"
        self.assertTrue(any("pending" in error for error in validate(data)))

    def test_trainer_party_stays_pending(self):
        data = copy.deepcopy(SCENE)
        data["trainer_battle"]["party_status"] = "implemented"
        self.assertTrue(any("pending" in error for error in validate(data)))

    def test_route_has_two_separated_trainer_battles(self):
        self.assertEqual(len([x for x in SCENE["characters"] if x.get("role") == "trainer"]), 2)
        self.assertEqual(len(SCENE["additional_trainer_battles"]), 1)

    def test_every_trainer_has_a_battle_record(self):
        data = copy.deepcopy(SCENE)
        data["additional_trainer_battles"] = []
        self.assertTrue(any("exactly one distinct battle" in error for error in validate(data)))

    def test_rejects_false_engine_claim(self):
        data = copy.deepcopy(SCENE)
        data["implementation_status"] = "implemented"
        self.assertTrue(any("design_only" in error for error in validate(data)))


if __name__ == "__main__":
    unittest.main()
