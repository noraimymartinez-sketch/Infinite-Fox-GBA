import json
import subprocess
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

from tools.prepare_frgl_hidden_items import PINNED_COMMIT, prepare


class FrlgHiddenItemPreparationTests(unittest.TestCase):
    def make_checkout(self, root: Path) -> None:
        subprocess.run(["git", "init", "-q", str(root)], check=True)
        subprocess.run(["git", "-C", str(root), "config", "user.email", "test@example.invalid"], check=True)
        subprocess.run(["git", "-C", str(root), "config", "user.name", "Test"], check=True)
        (root / "data/maps/PalletTown_Frlg").mkdir(parents=True)
        payload = {"name": "PalletTown_Frlg", "bg_events": [
            {"type": "sign", "script": "Sign"},
            {"type": "hidden_item", "item": "ITEM_POTION", "flag": "0"}
        ]}
        (root / "data/maps/PalletTown_Frlg/map.json").write_text(json.dumps(payload), encoding="utf-8")
        subprocess.run(["git", "-C", str(root), "add", "."], check=True)
        subprocess.run(["git", "-C", str(root), "commit", "-qm", "fixture"], check=True)

    def prepare_as_pinned(self, root: Path, apply: bool = False):
        with patch("tools.prepare_frgl_hidden_items.subprocess.check_output", return_value=PINNED_COMMIT + "\n"):
            return prepare(root, apply=apply)

    def test_preview_does_not_modify_source(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            self.make_checkout(root)
            path = root / "data/maps/PalletTown_Frlg/map.json"
            before = path.read_text(encoding="utf-8")
            report = self.prepare_as_pinned(root)
            self.assertEqual(report["hidden_items_omitted"], 1)
            self.assertEqual(path.read_text(encoding="utf-8"), before)

    def test_apply_removes_only_hidden_item_events(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            self.make_checkout(root)
            report = self.prepare_as_pinned(root, apply=True)
            path = root / "data/maps/PalletTown_Frlg/map.json"
            data = json.loads(path.read_text(encoding="utf-8"))
            self.assertEqual(report["files_changed"], 1)
            self.assertEqual([event["type"] for event in data["bg_events"]], ["sign"])

    def test_requires_pinned_revision(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            self.make_checkout(root)
            with patch("tools.prepare_frgl_hidden_items.subprocess.check_output", return_value="not-the-pinned-commit\n"):
                with self.assertRaises(ValueError):
                    prepare(root, apply=False)


if __name__ == "__main__":
    unittest.main()
