#!/usr/bin/env python3
"""Validate balanced adventure acquisition for battle-phenomenon items."""
from __future__ import annotations
import json
import sys
from pathlib import Path
ROOT = Path(__file__).resolve().parents[1]
FILE = ROOT / "data" / "systems" / "battle-item-progression.json"
REQUIRED = {"z_moves", "mega_evolution", "dynamax", "gigantamax", "terastallization"}
TYPES = {"NORMAL","FIRE","WATER","ELECTRIC","GRASS","ICE","FIGHTING","POISON","GROUND","FLYING","PSYCHIC","BUG","ROCK","GHOST","DRAGON","DARK","STEEL","FAIRY"}

def validate(data):
    errors = []
    if not isinstance(data, dict) or data.get("schema_version") != 1 or data.get("implementation_status") != "design_only":
        return ["Expected schema version 1 and design_only status"]
    rules = data.get("global_rules", {})
    for key in ("no_major_mechanic_before_story_tutorial","key_items_are_story_unlocks_not_consumables","rare_items_are_never_required_for_main_story","unique_key_items_once_per_save","guaranteed_first_access_before_first_mandatory_battle_using_mechanic","no_unlimited_early_farming","rewards_are_claimed_once_and_persisted"):
        if rules.get(key) is not True: errors.append(f"global rule {key} must be true")
    mechanics = data.get("mechanics", [])
    ids = [x.get("id") for x in mechanics if isinstance(x, dict)]
    if set(ids) != REQUIRED or len(ids) != len(REQUIRED): errors.append("All five mechanics must appear exactly once")
    for m in mechanics:
        if not isinstance(m, dict): errors.append("Mechanic entries must be objects"); continue
        if not m.get("key_item", {}).get("item_id") or not m.get("key_item", {}).get("story_gate"):
            errors.append(f"{m.get('id')}: key item and story gate are required")
        if not m.get("battle_resource", {}).get("item_family"):
            errors.append(f"{m.get('id')}: battle resource family is required")
    stages = data.get("progression", [])
    stage_ids = [x.get("stage") for x in stages if isinstance(x, dict)]
    if len(stage_ids) != len(set(stage_ids)) or not stage_ids: errors.append("Progression stages must be non-empty and unique")
    if not all(isinstance(x, dict) and x.get("story_gate") and x.get("mechanics") for x in stages):
        errors.append("Every progression stage needs a story gate and mechanics")
    if set(data.get("z_crystal_types", [])) != TYPES or len(data.get("z_crystal_types", [])) != 18:
        errors.append("Z Crystal type catalog must contain the 18 types exactly once")
    if set(data.get("tera_shard_types", [])) != TYPES or len(data.get("tera_shard_types", [])) != 18:
        errors.append("Tera Shard type catalog must contain the 18 types exactly once")
    if data.get("mechanics") and next((m for m in mechanics if m.get("id") == "terastallization"), {}).get("battle_resource", {}).get("type_change_cost") != 50:
        errors.append("Tera type-change cost must remain 50 shards")
    if data.get("mechanics") and next((m for m in mechanics if m.get("id") == "dynamax"), {}).get("battle_resource", {}).get("first_grant") != 5:
        errors.append("Initial Dynamax Candy grant must remain modest (5)")
    mega = next((m for m in mechanics if m.get("id") == "mega_evolution"), {})
    if "47" not in mega.get("battle_resource", {}).get("full_registry_access", "") or not mega.get("battle_resource", {}).get("endgame_completion"):
        errors.append("All 47 official Mega forms need a defined endgame acquisition path")
    z_moves = next((m for m in mechanics if m.get("id") == "z_moves"), {})
    if "18" not in z_moves.get("battle_resource", {}).get("full_type_access", ""):
        errors.append("All 18 type Z-Crystals need a defined adventure acquisition path")
    return errors

def main():
    try: data = json.loads(FILE.read_text(encoding="utf-8"))
    except (OSError, json.JSONDecodeError) as exc:
        print(f"ERROR: {exc}", file=sys.stderr); raise SystemExit(1)
    errors = validate(data)
    if errors:
        print("\\n".join(f"ERROR: {e}" for e in errors), file=sys.stderr); raise SystemExit(1)
    print("Battle item progression: OK (5 mechanics, 18 Z Crystal types, 18 Tera Shard types; design only)")
if __name__ == "__main__": main()
