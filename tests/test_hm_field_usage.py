import importlib.util,json,unittest
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
S=importlib.util.spec_from_file_location("validate_hm_field_usage",ROOT/"tools/validate_hm_field_usage.py")
M=importlib.util.module_from_spec(S);S.loader.exec_module(M)
class HMFieldUsagePolicyTests(unittest.TestCase):
 def setUp(self):self.data=json.loads((ROOT/"data/systems/hm-field-usage.json").read_text())
 def test_valid_policy(self):self.assertEqual(M.validate(self.data),[])
 def test_no_move_deleter_required(self):self.data["core_rules"]["forgetting_requires_move_deleter"]=True;self.assertTrue(M.validate(self.data))
 def test_no_badge_required(self):self.data["core_rules"]["field_action_requires_badge"]=True;self.assertTrue(M.validate(self.data))
 def test_no_teaching_required(self):self.data["core_rules"]["field_action_requires_teaching_to_party_pokemon"]=True;self.assertTrue(M.validate(self.data))
 def test_hm_flags_must_be_unique(self):self.data["field_actions"][1]["hm_flag"]=self.data["field_actions"][0]["hm_flag"];self.assertTrue(M.validate(self.data))
if __name__=="__main__":unittest.main()
