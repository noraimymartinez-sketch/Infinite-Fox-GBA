import tempfile
import unittest
from pathlib import Path
from tools.audit_hybrid_variables import audit, parse_variables

class HybridVariableAuditTests(unittest.TestCase):
    def test_detects_collision(self):
        result = audit({"VAR_E": 0x4020}, {"VAR_F": 0x4020})
        self.assertEqual(result["colliding_slots"], 1)
        self.assertFalse(result["safe_to_alias_wholesale"])

    def test_same_symbol_is_not_collision(self):
        result = audit({"VAR_SHARED": 0x4020}, {"VAR_SHARED": 0x4020})
        self.assertEqual(result["colliding_slots"], 0)
        self.assertTrue(result["safe_to_alias_wholesale"])

    def test_parser_filters_range(self):
        with tempfile.TemporaryDirectory() as directory:
            path = Path(directory) / "vars.h"
            path.write_text("#define VAR_A 0x4020\n#define VAR_B 0x401F\n#define VAR_C 12\n")
            self.assertEqual(parse_variables(path), {"VAR_A": 0x4020})

if __name__ == "__main__":
    unittest.main()
