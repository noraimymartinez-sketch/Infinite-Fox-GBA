#!/usr/bin/env python3
"""Validate generated battle UI icon concepts."""
import json
from pathlib import Path
from PIL import Image
root=Path("build/battle-ui-concepts");idx=json.loads((root/"battle-ui-index.json").read_text(encoding="utf-8"))
if idx["icon_count"]!=37 or len(idx["assets"])!=37:raise SystemExit("Expected 18 types, 8 statuses, 5 phenomena, and 6 effects")
for item in idx["assets"]:
 p=root/item["path"]
 if not p.is_file():raise SystemExit(f"Missing {p}")
 with Image.open(p) as im:
  if im.size!=(32,32) or im.mode!="P" or im.info.get("transparency")!=0:raise SystemExit(f"Invalid icon {p}")
if not (root/"battle-ui-contact-sheet.png").is_file():raise SystemExit("Missing battle UI contact sheet")
print("PASS: 37 indexed battle UI icon/effect concepts validated.")
