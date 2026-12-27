import unittest
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "tools"))
from validate_kanto_beta_content import validate

class KantoBetaContentTests(unittest.TestCase):
    def test_first_kanto_beta_contract_is_complete(self):
        self.assertEqual(validate(), [])

if __name__ == "__main__":
    unittest.main()
