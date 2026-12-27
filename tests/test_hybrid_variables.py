import unittest

from tools.audit_hybrid_variables import audit_variable_sources, parse_emerald_definitions


class HybridVariableAuditTests(unittest.TestCase):
    def test_only_emerald_branch_is_parsed(self):
        source = """
#define VAR_COMMON 0x4001
#if IS_FRLG
#define VAR_FRLG_ONLY 0x4020
#else
#define VAR_EMERALD_ONLY 0x4020
#endif
"""
        parsed = parse_emerald_definitions(source)
        self.assertIn("VAR_COMMON", parsed)
        self.assertIn("VAR_EMERALD_ONLY", parsed)
        self.assertNotIn("VAR_FRLG_ONLY", parsed)

    def test_detects_missing_symbols_and_numeric_collisions(self):
        emerald = """
#define VARS_START 0x4000
#if IS_FRLG
#include "constants/vars_frlg.h"
#else
#define VAR_STARTER_MON 0x4023
#define VAR_SHARED 0x4024
#endif
"""
        frlg = """
#define VAR_STARTER_MON 0x4031
#define VAR_MAP_SCENE_PALLET 0x4050
#define VAR_SHARED 0x4024
"""
        report = audit_variable_sources(
            emerald,
            frlg,
            {"PalletTown_Frlg/scripts.inc": "setvar VAR_MAP_SCENE_PALLET, 1"},
        )
        self.assertEqual(report["frlg_symbols_missing_from_emerald"], ["VAR_MAP_SCENE_PALLET"])
        self.assertEqual(report["numeric_slot_collisions"][0]["id"], "0x4024")
        self.assertFalse(report["safe_to_compile_all_frlg_scripts"])

    def test_unknown_reference_is_reported(self):
        report = audit_variable_sources(
            "#if IS_FRLG\n#else\n#define VAR_KNOWN 0x4020\n#endif",
            "#define VAR_KNOWN 0x4021",
            {"map/scripts.inc": "setvar VAR_NOT_DEFINED, 1"},
        )
        self.assertEqual(report["frlg_symbols_missing_from_emerald"], ["VAR_NOT_DEFINED"])


if __name__ == "__main__":
    unittest.main()
