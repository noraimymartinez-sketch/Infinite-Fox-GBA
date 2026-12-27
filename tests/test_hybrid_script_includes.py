import tempfile
import unittest
from pathlib import Path

from tools.prepare_hybrid_script_includes import REPLACEMENTS, patch_text, apply_to_checkout


class HybridScriptIncludePatchTests(unittest.TestCase):
    def test_each_anchor_is_patched(self):
        for _, old, new in REPLACEMENTS:
            self.assertEqual(patch_text(old, old, new), new)

    def test_patch_is_idempotent(self):
        for _, old, new in REPLACEMENTS:
            patched = patch_text(old, old, new)
            self.assertEqual(patch_text(patched, old, new), patched)

    def test_unexpected_source_is_rejected(self):
        with self.assertRaises(ValueError):
            patch_text("different upstream content", "expected", "patched")

    def test_external_checkout_files_are_patched(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            for relative, old, _ in REPLACEMENTS:
                path = root / relative
                path.parent.mkdir(parents=True, exist_ok=True)
                path.write_text(old, encoding="utf-8")
            changed = apply_to_checkout(root, verify_revision=False)
            self.assertEqual(len(changed), 2)
            for relative, _, new in REPLACEMENTS:
                self.assertIn(new, (root / relative).read_text(encoding="utf-8"))


if __name__ == "__main__":
    unittest.main()
