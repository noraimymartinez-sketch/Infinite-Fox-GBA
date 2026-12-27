import copy
import unittest
from tools.validate_kanto_pallet_town_scene import validate
from pathlib import Path
import json

SCENE = json.loads((Path(__file__).resolve().parents[1] / "data/regions/kanto-pallet-town-scene.json").read_text(encoding="utf-8"))

class PalletTownSceneTests(unittest.TestCase):
    def test_scene_is_valid(self):
        self.assertEqual(validate(SCENE), [])

    def test_rejects_missing_starter(self):
        data=copy.deepcopy(SCENE)
        data["starter_choices"].pop()
        self.assertTrue(any("starter choices" in x for x in validate(data)))

    def test_rejects_unknown_speaker(self):
        data=copy.deepcopy(SCENE)
        data["dialogue"][0]["speaker"]="unknown_npc"
        self.assertTrue(any("speaker" in x for x in validate(data)))

    def test_rejects_duplicate_dialogue_id(self):
        data=copy.deepcopy(SCENE)
        data["dialogue"][1]["id"]=data["dialogue"][0]["id"]
        self.assertTrue(any("dialogue IDs" in x for x in validate(data)))

    def test_rejects_claim_of_engine_implementation(self):
        data=copy.deepcopy(SCENE)
        data["implementation_status"]="implemented"
        self.assertTrue(any("design_only" in x for x in validate(data)))

if __name__=="__main__":
    unittest.main()
