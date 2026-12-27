#!/usr/bin/env python3
"""Validate generated GBA concept sprites, palettes, and preview references."""
from __future__ import annotations
import argparse
import json
from pathlib import Path
from PIL import Image

def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--root", default="build/concept-sprites")
    args = parser.parse_args()
    root = Path(args.root)
    index_path = root / "asset-index.json"
    if not index_path.is_file():
        raise SystemExit("Missing asset-index.json")
    index = json.loads(index_path.read_text(encoding="utf-8"))
    assets = index.get("assets", [])
    if index.get("asset_count") != 80 or len(assets) != 80:
        raise SystemExit(f"Expected 80 indexed assets, found {len(assets)}")
    seen = set()
    for asset in assets:
        key = asset.get("key")
        if not key or key in seen:
            raise SystemExit(f"Missing or duplicate asset key: {key!r}")
        seen.add(key)
        for side in ("front", "back"):
            rel = asset.get(side)
            path = root / str(rel)
            if not path.is_file():
                raise SystemExit(f"Missing {side} sprite for {key}: {path}")
            with Image.open(path) as image:
                image.load()
                if image.mode != "P" or image.size != (64, 64):
                    raise SystemExit(f"Invalid {side} sprite for {key}: {image.mode} {image.size}")
                used = set(image.getdata())
                if not used.issubset(set(range(16))):
                    raise SystemExit(f"Palette index outside 0..15 in {path}")
                if 0 not in used:
                    raise SystemExit(f"Transparent index 0 is unused in {path}")
                alpha = image.info.get("transparency")
                if alpha is not None and alpha != 0:
                    raise SystemExit(f"Transparency must be palette index 0 in {path}")
        palette_path = root / str(asset.get("palette"))
        if not palette_path.is_file():
            raise SystemExit(f"Missing palette for {key}: {palette_path}")
        if palette_path.stat().st_size != 32:
            raise SystemExit(f"RGB555 palette must be 32 bytes (16 colors): {palette_path}")
    preview = root / "sprite-contact-sheet.png"
    if not preview.is_file():
        raise SystemExit("Missing sprite-contact-sheet.png")
    with Image.open(preview) as image:
        if image.format != "PNG" or image.width < 4 * 100 or image.height < 100:
            raise SystemExit("Contact sheet is missing or has invalid dimensions")
    print(f"PASS: {len(assets)} assets, {len(assets)*2} indexed sprites, "
          f"{len(assets)} RGB555 palettes, and contact sheet validated.")
if __name__ == "__main__":
    main()
