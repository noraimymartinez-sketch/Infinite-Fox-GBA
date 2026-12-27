#!/usr/bin/env python3
"""Validate the motion-study and character concept artifacts."""
import json
from pathlib import Path
from PIL import Image
a=Path("build/animation-concepts");idx=json.loads((a/"animation-index.json").read_text(encoding="utf-8"))
if idx["asset_count"]!=80 or len(idx["assets"])!=80: raise SystemExit("Expected 80 animation motion studies")
for item in idx["assets"]:
 for key in ("front_sheet","back_sheet"):
  p=a/item[key]
  if not p.is_file(): raise SystemExit(f"Missing {p}")
  with Image.open(p) as im:
   if im.size!=(256,320): raise SystemExit(f"Invalid motion sheet dimensions: {p} {im.size}")
c=Path("build/character-concepts");ci=json.loads((c/"character-index.json").read_text(encoding="utf-8"))
if ci["trainer_class_count"]!=96 or ci["player_concept_count"]!=2 or ci.get("npc_concept_count")!=16 or len(ci["assets"])!=114: raise SystemExit("Expected 96 trainer, 2 protagonist, and 16 NPC concept sets")
for item in ci["assets"]:
 for key in ("battle_front","battle_back","overworld"):
  p=c/item[key]
  if not p.is_file(): raise SystemExit(f"Missing character graphic {p}")
print("PASS: 80 motion-study sets and 114 trainer/player/NPC concept sets validated.")
