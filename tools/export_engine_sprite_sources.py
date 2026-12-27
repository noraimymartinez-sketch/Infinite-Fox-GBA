#!/usr/bin/env python3
"""Export provisional indexed concepts into pokeemerald-expansion-style source folders.

This creates reviewable source drafts only. It does not register species in C,
generate icons/footprints/shiny art, or prove compatibility with gbagfx.
"""
from __future__ import annotations

import argparse
import json
from pathlib import Path

from PIL import Image

ROOT = Path(__file__).resolve().parents[1]


def read_sprite(path: Path) -> Image.Image:
    with Image.open(path) as source:
        image = source.copy()
    if image.mode != "P" or image.size != (64, 64):
        raise ValueError(f"{path}: expected 64x64 indexed PNG")
    if image.info.get("transparency") != 0:
        raise ValueError(f"{path}: palette index 0 must be transparent")
    palette = image.getpalette()
    if palette is None or len(palette) < 48:
        raise ValueError(f"{path}: expected a 16-colour RGB palette")
    used = set(image.getdata())
    if 0 not in used or any(index > 15 for index in used):
        raise ValueError(f"{path}: invalid palette indices")
    return image


def write_palette(image: Image.Image, destination: Path) -> None:
    palette = image.getpalette()
    lines = []
    for index in range(1, 16):
        offset = index * 3
        r, g, b = palette[offset:offset + 3]
        lines.append(f"{r} {g} {b}")
    destination.write_text("\n".join(lines) + "\n", encoding="ascii")


def export(source: Path, output: Path) -> dict:
    index_path = source / "asset-index.json"
    index = json.loads(index_path.read_text(encoding="utf-8"))
    assets = index.get("assets", [])
    if len(assets) != 80:
        raise ValueError(f"expected 80 concepts, found {len(assets)}")

    output.mkdir(parents=True, exist_ok=True)
    records = []
    for item in assets:
        key = item["key"]
        folder = output / key
        folder.mkdir(parents=True, exist_ok=True)
        front = read_sprite(source / item["front"])
        back = read_sprite(source / item["back"])
        front.save(folder / "front.png", optimize=False, transparency=0)
        back.save(folder / "back.png", optimize=False, transparency=0)
        write_palette(front, folder / "normal.pal")
        records.append({
            "asset_key": key,
            "species_key": item.get("species_key"),
            "asset_kind": item.get("kind"),
            "engine_source_folder": key,
            "files": ["front.png", "back.png", "normal.pal"],
            "status": "provisional_source_draft_not_registered",
            "missing_for_complete_species": [
                "anim_front.png or reviewed front-frame animation",
                "shiny.pal",
                "icon.png",
                "footprint.png",
                "species/form C registration and animation-table entries"
            ]
        })

    report = {
        "format": "pokeemerald-expansion-style source draft",
        "asset_count": len(records),
        "status": "draft_only_not_engine_integrated",
        "palette_note": "normal.pal contains 15 visible RGB triplets; transparent index 0 is omitted.",
        "compatibility_note": "Validate this palette text format and graphics conversion against the exact pinned upstream checkout before importing.",
        "assets": records
    }
    (output / "engine-source-draft-index.json").write_text(
        json.dumps(report, ensure_ascii=False, indent=2) + "\n", encoding="utf-8"
    )
    pngs = list(output.rglob("*.png"))
    pals = list(output.rglob("*.pal"))
    if len(pngs) != 160 or len(pals) != 80:
        raise ValueError(f"unexpected export totals: {len(pngs)} PNG, {len(pals)} PAL")
    for path in pngs:
        read_sprite(path)
    for path in pals:
        lines = path.read_text(encoding="ascii").splitlines()
        if len(lines) != 15 or any(len(line.split()) != 3 for line in lines):
            raise ValueError(f"{path}: expected 15 RGB triplets")
    return report


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--source", type=Path, default=ROOT / "build/concept-sprites")
    parser.add_argument("--output", type=Path, default=ROOT / "build/engine-source-drafts")
    args = parser.parse_args()
    report = export(args.source, args.output)
    print(f"Exported {report['asset_count']} source drafts: 160 PNG, 80 normal.pal.")
    print("Drafts are not registered in C and are not ready for a ROM build.")


if __name__ == "__main__":
    main()
