import tempfile
import unittest
from pathlib import Path

from tools.audit_iv_ev_writers import inventory


class IvEvWriterAuditTests(unittest.TestCase):
    def test_finds_iv_and_ev_writes_and_creation_helpers(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            (root / "src").mkdir()
            (root / "include").mkdir()
            (root / "src" / "sample.c").write_text(
                "SetMonData(mon, MON_DATA_IVS, &ivs);\n"
                "SetBoxMonData(box, MON_DATA_HP_EV, &ev);\n"
                "CreateMonWithIVs(mon, species, level, pid, ot, iv);\n"
                "mon->attackIV = 31;\n"
                "mon->defenseEV = 252;\n",
                encoding="utf-8",
            )
            rows = inventory(root)
            categories = [row[0] for row in rows]
            self.assertIn("iv_setter", categories)
            self.assertIn("ev_setter", categories)
            self.assertIn("iv_creation", categories)
            self.assertIn("iv_direct_field", categories)
            self.assertIn("ev_direct_field", categories)

    def test_ignores_non_source_files(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            (root / "src").mkdir()
            (root / "include").mkdir()
            (root / "src" / "notes.txt").write_text(
                "SetMonData(mon, MON_DATA_IVS, &ivs);", encoding="utf-8"
            )
            self.assertEqual(inventory(root), [])


