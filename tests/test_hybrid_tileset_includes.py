import unittest
from tools.prepare_hybrid_tileset_includes import REPLACEMENTS, patch_text

class HybridTilesetPatchTests(unittest.TestCase):
    def test_all_expected_anchors_are_unique_and_patchable(self):
        for _, old, new in REPLACEMENTS:
            self.assertEqual(patch_text(old, old, new), new)

    def test_patch_is_idempotent(self):
        for _, old, new in REPLACEMENTS:
            self.assertEqual(patch_text(new, old, new), new)

    def test_unexpected_anchor_fails_closed(self):
        with self.assertRaises(ValueError):
            patch_text("different upstream source", "expected", "patched")

if __name__ == "__main__":
    unittest.main()
