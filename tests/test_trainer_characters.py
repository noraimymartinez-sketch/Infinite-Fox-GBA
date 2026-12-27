import importlib.util,json,unittest
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
S=importlib.util.spec_from_file_location("validate_trainer_characters",ROOT/"tools/validate_trainer_characters.py")
M=importlib.util.module_from_spec(S);S.loader.exec_module(M)
class TrainerCharacterTests(unittest.TestCase):
 def setUp(self):
  self.d=json.loads((ROOT/"data/trainers/trainer-character-instances.json").read_text())
  self.a=json.loads((ROOT/"data/trainers/trainer-archetypes.json").read_text())
 def test_all_archetypes_have_two_named_instances(self):self.assertEqual(M.validate(self.d,self.a),[])
 def test_ids_are_unique(self):
  self.d["characters"][1]["trainer_id"]=self.d["characters"][0]["trainer_id"]
  self.assertTrue(M.validate(self.d,self.a))
 def test_character_names_differ_within_archetype(self):
  self.d["characters"][1]["character_name_es"]=self.d["characters"][0]["character_name_es"]
  self.assertTrue(M.validate(self.d,self.a))
if __name__=="__main__":unittest.main()
