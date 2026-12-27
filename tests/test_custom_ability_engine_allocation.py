import json,subprocess,sys,unittest
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
class CustomAbilityAllocationTests(unittest.TestCase):
 def test_allocation_is_contiguous_after_pinned_upstream(self):
  data=json.loads((ROOT/"data/project/custom-ability-engine-allocation.json").read_text())
  ids=[x["id"] for x in data["entries"]]
  self.assertEqual(ids,list(range(321,328)))
  self.assertEqual(data["upstream"]["last_upstream_ability_id"],320)
 def test_all_seven_contracts_have_real_holders_and_no_handlers_claimed(self):
  data=json.loads((ROOT/"data/project/custom-ability-engine-allocation.json").read_text())
  for row in data["entries"]:
   self.assertTrue(row["holders"],row["ability_id"])
   self.assertIsNone(row["handler_symbol"])
   self.assertEqual(row["handler_status"],"not_implemented")
 def test_rendered_fragments_are_current(self):
  p=subprocess.run([sys.executable,"tools/render_custom_ability_engine_proposals.py","--check"],cwd=ROOT,text=True,capture_output=True)
  self.assertEqual(p.returncode,0,p.stdout+p.stderr)
if __name__=="__main__": unittest.main()
