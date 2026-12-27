import importlib.util,json,unittest
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
S=importlib.util.spec_from_file_location("validate_move_teaching",ROOT/"tools/validate_move_teaching.py")
M=importlib.util.module_from_spec(S);S.loader.exec_module(M)
class MoveTeachingPolicyTests(unittest.TestCase):
 def setUp(self): self.data=json.loads((ROOT/"data/systems/move-teaching-menu.json").read_text())
 def test_valid_policy(self): self.assertEqual(M.validate(self.data),[])
 def test_requires_party_menu(self): self.data["access"]["entry_point"]="bag";self.assertTrue(M.validate(self.data))
 def test_requires_four_move_limit(self): self.data["rules"]["maximum_moves"]=5;self.assertTrue(M.validate(self.data))
 def test_hms_must_be_forgotten_without_deleter(self): self.data["hm_rules"]["forgetting"]["requires_move_deleter"]=True;self.assertTrue(M.validate(self.data))
 def test_hm_field_use_must_not_require_badge(self): self.data["hm_rules"]["field_use"]["requires_badge"]=True;self.assertTrue(M.validate(self.data))
 def test_hm_field_use_must_not_require_teaching_move(self): self.data["hm_rules"]["field_use"]["requires_teaching_move_to_pokemon"]=True;self.assertTrue(M.validate(self.data))
if __name__=="__main__":unittest.main()
