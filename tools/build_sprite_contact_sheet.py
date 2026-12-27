#!/usr/bin/env python3
"""Build a browsable contact sheet for the generated sprite concept pack."""
from __future__ import annotations
import json
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont

def main() -> None:
    root = Path("build/concept-sprites")
    index = json.loads((root / "asset-index.json").read_text(encoding="utf-8"))
    assets = index["assets"]
    columns, cell_w, cell_h = 4, 224, 112
    rows = (len(assets) + columns - 1) // columns
    sheet = Image.new("RGB", (columns * cell_w, rows * cell_h), (28, 30, 38))
    draw = ImageDraw.Draw(sheet)
    font = ImageFont.load_default()
    for i, item in enumerate(assets):
        x, y = (i % columns) * cell_w, (i // columns) * cell_h
        draw.rounded_rectangle((x + 4, y + 4, x + cell_w - 4, y + cell_h - 4),
                               radius=7, fill=(45, 48, 59), outline=(92, 96, 112))
        for offset, key in ((12, "front"), (76, "back")):
            sprite = Image.open(root / item[key]).convert("RGBA").resize((56, 56), Image.Resampling.NEAREST)
            sheet.paste(sprite, (x + offset, y + 12), sprite)
        name = str(item.get("name", item["key"]))[:27]
        kind = "MEGA" if item["kind"] == "mega" else "FORMA"
        types = "/".join(item.get("types", []))[:22]
        draw.text((x + 142, y + 13), name, font=font, fill=(255, 255, 255))
        draw.text((x + 142, y + 34), kind, font=font, fill=(245, 197, 95))
        draw.text((x + 142, y + 53), types, font=font, fill=(190, 199, 214))
        draw.text((x + 142, y + 76), "BORRADOR", font=font, fill=(255, 145, 125))
    target = root / "sprite-contact-sheet.png"
    sheet.save(target, optimize=True)
    print(f"Created {target} with {len(assets)} front/back concept pairs.")
if __name__ == "__main__":
    main()
