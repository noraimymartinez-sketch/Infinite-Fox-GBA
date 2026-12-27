import importlib.util,json,unittest
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
S=importlib.util.spec_from_file_location("validate_trainer_strategy",ROOT/"tools/validate_trainer_strategy.py")
M=importlib.util.module_from_spec(S);S.loader.exec_module(M)
class TrainerStrategyTests(unittest.TestCase):
 def setUp(self):
  self.p=json.loads((ROOT/"data/trainers/trainer-moveset-strategy-policy.json").read_text())
  self.a=json.loads((ROOT/"data/trainers/trainer-archetypes.json").read_text())
  self.t=json.loads((ROOT/"data/trainers/trainer-team-presets.json").read_text())
 def test_all_roles_have_strategy_contract(self):self.assertEqual(M.validate(self.p,self.a,self.t),[])
 def test_missing_role_profile_fails(self):
  self.p["roles"].pop(next(iter(self.p["roles"])))
  self.assertTrue(M.validate(self.p,self.a,self.t))
 def test_duplicate_moves_fail(self):
  self.t["trainer_teams"][0]["difficulty_variants"]["normal"]["members"][0]["moves"][1]=self.t["trainer_teams"][0]["difficulty_variants"]["normal"]["members"][0]["moves"][0]
  self.assertTrue(M.validate(self.p,self.a,self.t))
if __name__=="__main__":unittest.main()
