import importlib.util,json,unittest
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
SPEC=importlib.util.spec_from_file_location("validate_trainer_teams",ROOT/"tools/validate_trainer_teams.py")
MOD=importlib.util.module_from_spec(SPEC);SPEC.loader.exec_module(MOD)
ARCH=json.loads((ROOT/"data/trainers/trainer-archetypes.json").read_text(encoding="utf-8"))["archetypes"]
TEAMS=json.loads((ROOT/"data/trainers/trainer-team-presets.json").read_text(encoding="utf-8"))
class TrainerTeamTests(unittest.TestCase):
 def test_every_archetype_has_three_difficulty_teams(self):self.assertEqual(MOD.validate(TEAMS,ARCH),[])
 def test_rejects_missing_difficulty(self):
  bad=json.loads(json.dumps(TEAMS));bad["trainer_teams"][0]["difficulty_variants"].pop("experto")
  self.assertTrue(any("normal, dificil and experto" in x for x in MOD.validate(bad,ARCH)))
 def test_rejects_duplicate_species(self):
  bad=json.loads(json.dumps(TEAMS));m=bad["trainer_teams"][0]["difficulty_variants"]["normal"]["members"];m[1]["species_key"]=m[0]["species_key"]
  self.assertTrue(any("duplicate species" in x for x in MOD.validate(bad,ARCH)))
 def test_rejects_mismatched_mega_stone(self):
  bad=json.loads(json.dumps(TEAMS))
  found=next(m for t in bad["trainer_teams"] for v in t["difficulty_variants"].values() for m in v["members"] if m.get("battle_form"))
  found["held_item"]="leftovers"
  self.assertTrue(any("Mega form and Mega Stone" in x for x in MOD.validate(bad,ARCH)))
 def test_rejects_invalid_ev_budget(self):
  bad=json.loads(json.dumps(TEAMS));m=bad["trainer_teams"][0]["difficulty_variants"]["experto"]["members"][0];m["ev_spread"]={"hp":252,"attack":252,"defense":252,"sp_attack":252,"sp_defense":0,"speed":0}
  self.assertTrue(any("EV" in x for x in MOD.validate(bad,ARCH)))
if __name__=="__main__":unittest.main()
