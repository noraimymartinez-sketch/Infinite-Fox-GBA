import tempfile
import unittest
from pathlib import Path

from tools.audit_upstream_source import EXPECTED_COMMIT, REQUIRED_FILES, REQUIRED_MARKERS, audit


class UpstreamSourceAuditTests(unittest.TestCase):
    def make_checkout(self, root: Path) -> None:
        for relative in REQUIRED_FILES:
            path = root / relative
            path.parent.mkdir(parents=True, exist_ok=True)
            path.write_text("placeholder\n", encoding="utf-8")
        for relative, markers in REQUIRED_MARKERS.items():
            (root / relative).write_text("\n".join(markers), encoding="utf-8")

    def test_accepts_expected_checkout_and_required_markers(self):
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            self.make_checkout(root)
            self.assertEqual(audit(root, EXPECTED_COMMIT), [])

    def test_rejects_wrong_commit(self):
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            self.make_checkout(root)
            errors = audit(root, "0" * 40)
            self.assertTrue(any("wrong upstream commit" in error for error in errors))

    def test_rejects_missing_integration_marker(self):
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            self.make_checkout(root)
            (root / "src/data/gimmicks.h").write_text("gGimmicksInfo", encoding="utf-8")
            errors = audit(root, EXPECTED_COMMIT)
            self.assertTrue(any("CanMegaEvolve" in error for error in errors))


if __name__ == "__main__":
    unittest.main()
