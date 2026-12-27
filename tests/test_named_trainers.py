import importlib.util,json,unittest
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
S=importlib.util.spec_from_file_location("validate_named_trainers",ROOT/"tools/validate_named_trainers.py")
M=importlib.util.module_from_spec(S);S.loader.exec_module(M)
class NamedTrainerTests(unittest.TestCase):
 def setUp(self):self.data=json.loads((ROOT/"data/trainers/trainer-named-instances-policy.json").read_text())
 def test_valid_policy(self):self.assertEqual(M.validate(self.data),[])
 def test_requires_unique_instance_ids(self):
  self.data["examples"][1]["trainer_id"]=self.data["examples"][0]["trainer_id"]
  self.assertTrue(M.validate(self.data))
 def test_requires_two_distinct_character_names(self):
  self.data["examples"][1]["character_name_es"]="Miguel"
  self.assertTrue(M.validate(self.data))
if __name__=="__main__":unittest.main()
