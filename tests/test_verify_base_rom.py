import importlib.util
import tempfile
import unittest
from pathlib import Path
import hashlib

MODULE_PATH = Path(__file__).resolve().parents[1] / "tools" / "verify_base_rom.py"
SPEC = importlib.util.spec_from_file_location("verify_base_rom", MODULE_PATH)
MODULE = importlib.util.module_from_spec(SPEC)
assert SPEC.loader is not None
SPEC.loader.exec_module(MODULE)

class BaseRomVerificationTests(unittest.TestCase):
    def test_accepts_matching_digest(self):
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / "base.gba"
            path.write_bytes(b"test-rom-content")
            digest = hashlib.sha256(b"test-rom-content").hexdigest()
            ok, message = MODULE.verify(path, digest)
            self.assertTrue(ok)
            self.assertIn("verified", message)

    def test_rejects_mismatching_digest(self):
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / "base.gba"
            path.write_bytes(b"test-rom-content")
            ok, message = MODULE.verify(path, "0" * 64)
            self.assertFalse(ok)
            self.assertIn("mismatch", message)

    def test_rejects_invalid_digest_format(self):
        ok, message = MODULE.verify(Path("unused.gba"), "not-a-hash")
        self.assertFalse(ok)
        self.assertIn("64 hexadecimal", message)

    def test_rejects_missing_file(self):
        ok, message = MODULE.verify(Path("definitely-missing-base.gba"), "a" * 64)
        self.assertFalse(ok)
        self.assertIn("does not exist", message)

if __name__ == "__main__":
    unittest.main()
