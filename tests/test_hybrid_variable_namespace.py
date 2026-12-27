"""Tests for read-only FRLG variable namespace audit."""
import tempfile
import unittest
from pathlib import Path

from tools.audit_hybrid_variable_namespace import analyze, parse_defines


class HybridVariableAuditTests(unittest.TestCase):
    def test_parse_emerald_branch_skips_frlg_branch(self):
        source = """#define VAR_COMMON 0x4020
#if IS_FRLG
#define VAR_ONLY_FRLG 0x4021
#else
#define VAR_ONLY_EMERALD 0x4022
#endif
"""
        parsed = parse_defines(source, emerald_active=True)
        self.assertIn("VAR_COMMON", parsed)
        self.assertIn("VAR_ONLY_EMERALD", parsed)
        self.assertNotIn("VAR_ONLY_FRLG", parsed)

    def test_analyze_reports_missing_and_conflicting_names(self):
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            (root / "data/maps/Test_Frlg").mkdir(parents=True)
            (root / "data/event_scripts.s").write_text(
                '.if IS_FRLG\n@ FRLG scripts\n.include "data/maps/Test_Frlg/scripts.inc"\n.endif\n',
                encoding="utf-8",
            )
            (root / "data/maps/Test_Frlg/scripts.inc").write_text(
                " setvar VAR_COMMON 1\n setvar VAR_ONLY_FRLG 2\n",
                encoding="utf-8",
            )
            (root / "include/constants").mkdir(parents=True)
            (root / "include/constants/vars.h").write_text(
                "#define VAR_COMMON 0x4020\n#if IS_FRLG\n#else\n#define VAR_ONLY_EMERALD 0x4021\n#endif\n",
                encoding="utf-8",
            )
            (root / "include/constants/vars_frlg.h").write_text(
                "#define VAR_COMMON 0x4030\n#define VAR_ONLY_FRLG 0x4031\n",
                encoding="utf-8",
            )
            report = analyze(root)
            self.assertEqual(report["used_var_count"], 2)
            self.assertEqual(report["missing_from_emerald_header"], ["VAR_ONLY_FRLG"])
            self.assertEqual(report["common_value_conflict_count"], 1)
            self.assertEqual(report["unknown_var_count"], 0)


if __name__ == "__main__":
    unittest.main()
