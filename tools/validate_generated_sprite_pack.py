#!/usr/bin/env python3
"""Validate generated GBA concept sprites, palettes, previews, and review metadata."""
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
    expected_pngs, expected_palettes = set(), set()
    for asset in assets:
        key = asset.get("key")
        if not key or key in seen:
            raise SystemExit(f"Missing or duplicate asset key: {key!r}")
        seen.add(key)
        for side in ("front", "back"):
            rel = asset.get(side)
            if not rel:
                raise SystemExit(f"Missing {side} path for {key}")
            expected_pngs.add(str(rel))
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
                if image.info.get("transparency") != 0:
                    raise SystemExit(f"PNG transparency must explicitly use index 0 in {path}")
        palette = asset.get("palette")
        if not palette:
            raise SystemExit(f"Missing palette path for {key}")
        expected_palettes.add(str(palette))
        palette_path = root / str(palette)
        if not palette_path.is_file() or palette_path.stat().st_size != 32:
            raise SystemExit(f"RGB555 palette must exist and be 32 bytes: {palette_path}")
    actual_pngs = {p.relative_to(root).as_posix() for p in root.rglob("*.png")}
    actual_palettes = {p.relative_to(root).as_posix() for p in root.rglob("*.pal")}
    if actual_pngs != expected_pngs | {"sprite-contact-sheet.png"}:
        raise SystemExit("PNG file set differs from the indexed sprites plus contact sheet")
    if actual_palettes != expected_palettes:
        raise SystemExit("Palette file set differs from the asset index")
    preview = root / "sprite-contact-sheet.png"
    if not preview.is_file():
        raise SystemExit("Missing sprite-contact-sheet.png")
    with Image.open(preview) as image:
        if image.format != "PNG" or image.width < 400 or image.height < 100:
            raise SystemExit("Contact sheet is missing or has invalid dimensions")
    review_json = root / "sprite-art-review.json"
    review_md = root / "SPRITE-ART-REVIEW.md"
    if not review_json.is_file() or not review_md.is_file():
        raise SystemExit("Missing generated sprite art review files")
    review = json.loads(review_json.read_text(encoding="utf-8"))
    review_assets = review.get("assets", [])
    if review.get("asset_count") != 80 or len(review_assets) != 80:
        raise SystemExit("Art review must describe all 80 assets")
    review_keys = [item.get("key") for item in review_assets]
    if len(set(review_keys)) != 80 or set(review_keys) != seen:
        raise SystemExit("Art review keys do not match the sprite asset index")
    for item in review_assets:
        if not item.get("art_brief_es") or not item.get("review_gates"):
            raise SystemExit(f"Incomplete art review entry: {item.get('key')}")
        if item.get("technical_flags"):
            raise SystemExit(f"Technical flags in review entry {item.get('key')}: {item['technical_flags']}")
    print(f"PASS: {len(assets)} assets, {len(assets)*2} indexed sprites, "
          f"{len(assets)} RGB555 palettes, contact sheet, and art review validated.")

if __name__ == "__main__":
    main()
