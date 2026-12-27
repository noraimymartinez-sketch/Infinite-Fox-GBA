import importlib.util
import unittest
from pathlib import Path

MODULE_PATH = Path(__file__).resolve().parents[1] / "tools" / "validate_trainer_archetypes.py"
SPEC = importlib.util.spec_from_file_location("validate_trainer_archetypes", MODULE_PATH)
MODULE = importlib.util.module_from_spec(SPEC)
assert SPEC.loader is not None
SPEC.loader.exec_module(MODULE)

REGIONS = ["kanto","johto","hoenn","sevii_islands","sinnoh","unova","kalos","alola"]
VALID = {"schema_version":1,"status":"design_only_not_engine_integrated","archetypes":[
 {"id":f"trainer_{r}_{i}","region":r,"name_es":f"Especialista {r} {i}","identity_es":"Identidad propia","battle_role":"support","difficulty_tier":"mid_game","unlock_gate":"after_region_access","signature_props":["objeto_a"],"ai_plan_es":"Plan táctico","team_rules":{"battle_phenomenon":"only_if_unlocked_by_player_and_compatible"}}
 for r in REGIONS for i in range(12)
]}

class TrainerArchetypeTests(unittest.TestCase):
    def test_valid_eight_region_archetypes(self):
        self.assertEqual(MODULE.validate(VALID), [])
    def test_rejects_missing_region(self):
        bad = {"schema_version":1,"status":"design_only_not_engine_integrated","archetypes":[x for x in VALID["archetypes"] if x["region"]!="alola"]}
        self.assertTrue(any("all eight regions" in e for e in MODULE.validate(bad)))
    def test_rejects_region_below_twelve_archetypes(self):
        bad = {"schema_version":1,"status":"design_only_not_engine_integrated","archetypes":[x for x in VALID["archetypes"] if not (x["region"]=="alola" and x["id"].endswith("_11"))]}
        self.assertTrue(any("alola must have at least 12" in e for e in MODULE.validate(bad)))
    def test_rejects_catalog_below_96(self):
        bad = {"schema_version":1,"status":"design_only_not_engine_integrated","archetypes":VALID["archetypes"][:-1]}
        self.assertTrue(any("at least 96" in e for e in MODULE.validate(bad)))
    def test_rejects_duplicate_id(self):
        bad = {"schema_version":1,"status":"design_only_not_engine_integrated","archetypes":[dict(x) for x in VALID["archetypes"]]}
        bad["archetypes"][1]["id"] = bad["archetypes"][0]["id"]
        self.assertTrue(any("id must be unique" in e for e in MODULE.validate(bad)))
    def test_rejects_ungated_phenomena(self):
        bad = {"schema_version":1,"status":"design_only_not_engine_integrated","archetypes":[dict(x) for x in VALID["archetypes"]]}
        bad["archetypes"][0]["team_rules"] = {"battle_phenomenon":"always"}
        self.assertTrue(any("player-unlocked" in e for e in MODULE.validate(bad)))
    def test_rejects_missing_signature_props(self):
        bad = {"schema_version":1,"status":"design_only_not_engine_integrated","archetypes":[dict(x) for x in VALID["archetypes"]]}
        bad["archetypes"][0]["signature_props"] = []
        self.assertTrue(any("signature_props" in e for e in MODULE.validate(bad)))

if __name__ == "__main__":
    unittest.main()
