#!/usr/bin/env python3
"""Validate the design contract for multi-generation battle phenomena."""
from __future__ import annotations
import json
import sys
from pathlib import Path
from typing import Any

ROOT = Path(__file__).resolve().parents[1]
FILE = ROOT / "data" / "systems" / "battle_mechanics.json"
REQUIRED = {"mega_evolution", "z_moves", "dynamax", "gigantamax", "terastallization"}

def validate(data: Any) -> list[str]:
    errors: list[str] = []
    if not isinstance(data, dict):
        return ["Root must be an object"]
    if data.get("schema_version") != 1 or data.get("implementation_status") != "design_only":
        errors.append("Expected schema_version 1 and design_only status")
    mechanics = data.get("mechanics")
    if not isinstance(mechanics, list):
        return errors + ["mechanics must be a list"]
    ids = [m.get("id") for m in mechanics if isinstance(m, dict)]
    if set(ids) != REQUIRED or len(ids) != len(REQUIRED):
        errors.append("All five battle phenomena must appear exactly once")
    for m in mechanics:
        if not isinstance(m, dict):
            errors.append("Each mechanic must be an object")
            continue
        if m.get("enabled_in_design") is not True:
            errors.append(f"{m.get('id')}: must be enabled in design")
        if m.get("once_per_battle") is not True:
            errors.append(f"{m.get('id')}: must be limited to once per battle")
        if not isinstance(m.get("duration"), str) or not m["duration"]:
            errors.append(f"{m.get('id')}: duration is required")
        if m.get("supports_existing_species") is not True or m.get("supports_project_species") is not True:
            errors.append(f"{m.get('id')}: support for existing and project species must be explicit")
    rules = data.get("global_rules", {})
    for key in ("one_major_battle_phenomenon_per_trainer_battle", "cannot_stack_mechanics_on_same_pokemon", "player_and_boss_trainers_follow_same_action_limit", "arena_or_story_unlocks_must_be_explicit"):
        if rules.get(key) is not True:
            errors.append(f"global rule {key} must be true")
    forms = data.get("mega_form_registry")
    if not isinstance(forms, list) or not forms:
        errors.append("mega_form_registry must be a non-empty list")
    else:
        form_ids = [f.get("form_id") for f in forms if isinstance(f, dict)]
        if len(form_ids) != len(set(form_ids)) or len(form_ids) != len(forms):
            errors.append("Mega form IDs must be unique")
        for form in forms:
            if not isinstance(form, dict) or form.get("form_kind") != "mega":
                errors.append("Every registry entry must be a mega form")
            elif bool(form.get("species_id")) == bool(form.get("project_species_id")):
                errors.append(f"{form.get('form_id')}: set exactly one species reference")
    project_originals = [f for f in forms if isinstance(f, dict) and f.get("canon_status") == "project_original"]
    wave3 = [f for f in project_originals if f.get("content_pack") == "original_mega_wave_3"]
    if len(wave3) != 30:
        errors.append("Third original Mega wave must contain exactly 30 forms")
    for form in wave3:
        delta = form.get("base_stat_delta")
        if not isinstance(delta, dict) or set(delta) != {"hp", "attack", "defense", "sp_attack", "sp_defense", "speed"} or any(type(v) is not int or v < 0 for v in delta.values()) or sum(delta.values()) != 100:
            errors.append(f"{form.get('form_id')}: base_stat_delta must distribute exactly 100 points")
        if not form.get("ability_id") or not form.get("mega_stone") or not form.get("types"):
            errors.append(f"{form.get('form_id')}: original Mega needs types, ability and stone")
    metadata = data.get("mega_registry_metadata", {})
    if metadata.get("official_legends_za_base_forms") != 26:
        errors.append("Expected all 26 official base-game Legends: Z-A Mega Evolutions")
    if metadata.get("official_mega_dimension_forms") != 21:
        errors.append("Expected all 21 registered Mega Dimension additions")
    official = [f for f in forms if isinstance(f, dict) and f.get("canon_status") == "official"]
    if len(official) != 47:
        errors.append("Official Legends: Z-A registry must contain 47 distinct base and Mega Dimension forms")
    for form in official:
        if form.get("source_game") != "Pokemon Legends: Z-A" or not form.get("mega_stone"):
            errors.append(f"{form.get('form_id')}: official form needs source and Mega Stone")
    unlocks = data.get("regional_unlocks")
    if not isinstance(unlocks, list) or {x.get("mechanic") for x in unlocks if isinstance(x, dict)} != REQUIRED:
        errors.append("Regional unlocks must cover all five mechanics")
    return errors

def main() -> None:
    try:
        data = json.loads(FILE.read_text(encoding="utf-8"))
    except (OSError, json.JSONDecodeError) as exc:
        print(f"ERROR: {exc}", file=sys.stderr)
        raise SystemExit(1)
    errors = validate(data)
    if errors:
        print("\n".join(f"ERROR: {e}" for e in errors), file=sys.stderr)
        raise SystemExit(1)
    print(f"Battle mechanics design: OK ({len(data['mechanics'])} mechanics, {len(data['mega_form_registry'])} proposed mega forms; not engine-integrated)")

if __name__ == "__main__":
    main()
