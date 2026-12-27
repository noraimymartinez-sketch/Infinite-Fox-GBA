import subprocess,sys,unittest
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
class CustomAbilityContractsTests(unittest.TestCase):
 def test_contract_manifest_audit(self):
  p=subprocess.run([sys.executable,"tools/validate_custom_ability_contracts.py"],cwd=ROOT,text=True,capture_output=True)
  self.assertEqual(p.returncode,0,p.stdout+p.stderr)
  self.assertIn("7 custom ability contracts",p.stdout)
  self.assertIn("no battle handlers are implemented",p.stdout)
if __name__=="__main__": unittest.main()
