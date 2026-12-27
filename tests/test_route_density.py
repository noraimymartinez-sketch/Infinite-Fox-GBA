import importlib.util,json,unittest
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
S=importlib.util.spec_from_file_location("validate_route_density",ROOT/"tools/validate_route_density.py")
M=importlib.util.module_from_spec(S);S.loader.exec_module(M)
class RouteDensityTests(unittest.TestCase):
 def setUp(self):self.data=json.loads((ROOT/"data/trainers/route-trainer-coverage-policy.json").read_text())
 def test_valid_density(self):self.assertEqual(M.validate(self.data),[])
 def test_rejects_overcrowded_short_route(self):
  self.data["route_classes"]["normal"]["density_by_length"]["short"]["target"]=4
  self.assertTrue(M.validate(self.data))
if __name__=="__main__":unittest.main()
