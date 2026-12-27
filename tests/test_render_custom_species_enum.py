import json
import unittest
from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "tools"))
from render_custom_species_enum import render


class CustomSpeciesEnumRenderTests(unittest.TestCase):
    def setUp(self):
        self.allocation = json.loads(
            (ROOT / "data/project/custom-species-id-allocation.json").read_text(encoding="utf-8")
        )

    def test_proposal_has_contiguous_ids_and_end_marker(self):
        output = render(self.allocation)
        self.assertIn("SPECIES_SOLBLOOM = 1573", output)
        self.assertIn("SPECIES_CUSTOM_END = 1704", output)
        self.assertIn("GENERATED PROPOSAL ONLY", output)

    def test_form_symbols_do_not_repeat_ir_suffix(self):
        output = render(self.allocation)
        self.assertIn("SPECIES_RATTATA_KANTO_REGIONAL_IR =", output)
        self.assertNotIn("_IR_IR", output)

    def test_duplicate_ids_are_rejected(self):
        bad = dict(self.allocation)
        bad["entries"] = [dict(x) for x in self.allocation["entries"]]
        bad["entries"][1]["id"] = bad["entries"][0]["id"]
        with self.assertRaises(ValueError):
            render(bad)

    def test_noncontiguous_ids_are_rejected(self):
        bad = dict(self.allocation)
        bad["entries"] = [dict(x) for x in self.allocation["entries"]]
        bad["entries"][0]["id"] += 1
        with self.assertRaises(ValueError):
            render(bad)


if __name__ == "__main__":
    unittest.main()
