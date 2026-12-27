import importlib.util,json,unittest
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
S=importlib.util.spec_from_file_location("validate_move_teaching",ROOT/"tools/validate_move_teaching.py")
M=importlib.util.module_from_spec(S);S.loader.exec_module(M)
class MoveTeachingPolicyTests(unittest.TestCase):
 def setUp(self): self.data=json.loads((ROOT/"data/systems/move-teaching-menu.json").read_text())
 def test_valid_policy(self): self.assertEqual(M.validate(self.data),[])
 def test_requires_party_menu(self):
  self.data["access"]["entry_point"]="bag"
  self.assertTrue(M.validate(self.data))
 def test_requires_four_move_limit(self):
  self.data["rules"]["maximum_moves"]=5
  self.assertTrue(M.validate(self.data))
if __name__=="__main__":unittest.main()
