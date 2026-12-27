import json
import subprocess
import tempfile
import unittest
from pathlib import Path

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
        subprocess.run(["git", "-C", str(root), "tag", PINNED_COMMIT], check=True)
        subprocess.run(["git", "-C", str(root), "checkout", "-q", PINNED_COMMIT], check=True)

    def test_preview_does_not_modify_source(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            self.make_checkout(root)
            path = root / "data/maps/PalletTown_Frlg/map.json"
            before = path.read_text(encoding="utf-8")
            report = prepare(root, apply=False)
            self.assertEqual(report["hidden_items_omitted"], 1)
            self.assertEqual(path.read_text(encoding="utf-8"), before)

    def test_apply_removes_only_hidden_item_events(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            self.make_checkout(root)
            report = prepare(root, apply=True)
            path = root / "data/maps/PalletTown_Frlg/map.json"
            data = json.loads(path.read_text(encoding="utf-8"))
            self.assertEqual(report["files_changed"], 1)
            self.assertEqual([event["type"] for event in data["bg_events"]], ["sign"])

    def test_requires_pinned_revision(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            self.make_checkout(root)
            subprocess.run(["git", "-C", str(root), "checkout", "--detach", "HEAD^"], check=True, capture_output=True)
            with self.assertRaises(ValueError):
                prepare(root, apply=False)


if __name__ == "__main__":
    unittest.main()
