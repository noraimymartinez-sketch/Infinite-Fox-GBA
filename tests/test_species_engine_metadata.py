import json
import subprocess
import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SCRIPT = ROOT / "tools/audit_species_engine_metadata.py"

class SpeciesEngineMetadataAuditTests(unittest.TestCase):
    def run_audit(self, *args):
        return subprocess.run([sys.executable, str(SCRIPT), *args], cwd=ROOT,
                              text=True, capture_output=True)

    def test_manifest_structure_and_catalog_consistency(self):
        result = self.run_audit()
        self.assertEqual(result.returncode, 0, result.stdout + result.stderr)
        self.assertIn("Structural audit: PASS", result.stdout)
        self.assertIn("Unresolved engine fields/status markers:", result.stdout)

    def test_manifest_is_not_claimed_complete(self):
        result = self.run_audit("--require-complete")
        self.assertNotEqual(result.returncode, 0)
        self.assertIn("Unresolved engine fields/status markers:", result.stdout)

    def test_all_31_custom_base_species_are_present(self):
        manifest = json.loads((ROOT / "data/project/species-engine-metadata.json").read_text())
        self.assertEqual(len(manifest["entries"]), 31)
        self.assertEqual(len({x["species_key"] for x in manifest["entries"]}), 31)

if __name__ == "__main__":
    unittest.main()
