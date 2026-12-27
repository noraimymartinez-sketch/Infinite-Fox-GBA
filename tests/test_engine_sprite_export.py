import json
import tempfile
import unittest
from pathlib import Path

from PIL import Image

from tools.export_engine_sprite_sources import export


class EngineSpriteExportTests(unittest.TestCase):
    def test_exports_indexed_front_back_and_palette_for_each_asset(self):
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            source = root / "source"
            source.mkdir()
            palette = []
            for i in range(16):
                palette.extend((i * 10, i * 8, i * 6))
            assets = []
            for i in range(80):
                front = Image.new("P", (64, 64), 0)
                front.putpalette(palette + [0] * (768 - len(palette)))
                front.info["transparency"] = 0
                back = front.copy()
                front_path = f"front/{i}.png"
                back_path = f"back/{i}.png"
                (source / "front").mkdir(exist_ok=True)
                (source / "back").mkdir(exist_ok=True)
                front.save(source / front_path, transparency=0)
                back.save(source / back_path, transparency=0)
                assets.append({
                    "key": f"asset_{i}", "front": front_path, "back": back_path,
                    "species_key": "testmon", "kind": "regional"
                })
            (source / "asset-index.json").write_text(
                json.dumps({"assets": assets}), encoding="utf-8"
            )
            output = root / "output"
            report = export(source, output)
            self.assertEqual(report["asset_count"], 80)
            self.assertEqual(len(list(output.rglob("*.png"))), 160)
            self.assertEqual(len(list(output.rglob("*.pal"))), 80)
            self.assertEqual(len((output / "asset_0/normal.pal").read_text().splitlines()), 15)


if __name__ == "__main__":
    unittest.main()
