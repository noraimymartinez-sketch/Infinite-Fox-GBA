import unittest

from tools.prepare_hybrid_mapjson import REPLACEMENTS, patch_source


class HybridMapjsonPatchTests(unittest.TestCase):
    def test_patch_changes_every_expected_anchor(self):
        source = "\n".join(old for old, _ in REPLACEMENTS)
        patched = patch_source(source)
        self.assertIn("HYBRID_MAPJSON_PATCH", patched)
        for _, replacement in REPLACEMENTS:
            self.assertIn(replacement, patched)
        self.assertIn('map_name.find("_Frlg")', patched)

    def test_patch_is_idempotent(self):
        source = "\n".join(old for old, _ in REPLACEMENTS)
        patched = patch_source(source)
        self.assertEqual(patch_source(patched), patched)

    def test_patch_rejects_unexpected_upstream_source(self):
        with self.assertRaises(ValueError):
            patch_source("unrecognized upstream source")


if __name__ == "__main__":
    unittest.main()
