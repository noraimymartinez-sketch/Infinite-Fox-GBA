#!/usr/bin/env python3
"""Validate the design-only battle sprite animation specification."""
from __future__ import annotations
import json
from pathlib import Path

path = Path("data/visuals/battle-sprite-animation-spec.json")
data = json.loads(path.read_text(encoding="utf-8"))
profile = data["gba_profile"]
if profile["canvas_px"] != [64, 64]:
    raise SystemExit("Battle sprite canvas must remain 64x64")
if profile["color_depth"] != "4bpp_indexed" or profile["transparent_index"] != 0:
    raise SystemExit("Invalid GBA indexed color profile")
if data["target_asset_count"] != 80:
    raise SystemExit("Expected animation spec to cover the 80 planned creature assets")
sets = data["animation_sets"]
expected = {"entrada", "reposo", "ataque", "daño", "debilitamiento", "retorno"}
if {item["state"] for item in sets} != expected:
    raise SystemExit("Animation state list is incomplete or contains unexpected states")
for item in sets:
    if item["frames"] < 2 or len(item["frame_duration_ms"]) != item["frames"]:
        raise SystemExit(f"Invalid frame timing for {item['state']}")
    if any(duration <= 0 for duration in item["frame_duration_ms"]):
        raise SystemExit(f"Non-positive frame duration for {item['state']}")
if data["production_status_by_asset"] != "not_created":
    raise SystemExit("Do not mark animation frames as created from a specification alone")
print("PASS: six required battle animation sets and GBA sprite constraints validated (specification only).")
