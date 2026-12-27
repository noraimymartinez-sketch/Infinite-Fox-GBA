#!/usr/bin/env python3
"""Validate original Spanish Route 1 content without claiming engine integration."""
from __future__ import annotations
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
PATH = ROOT / "data/regions/kanto-route-1-scene.json"
KEY_CHARS = set("abcdefghijklmnopqrstuvwxyz0123456789_")


def valid_key(value):
    return isinstance(value, str) and bool(value) and all(c in KEY_CHARS for c in value)


def validate(data):
    errors = []
    if not isinstance(data, dict):
        return ["scene must be a JSON object"]
    if data.get("schema_version") != 1 or data.get("region") != "kanto" or data.get("locality_id") != "route_1":
        errors.append("scene identity or schema version is invalid")
    if data.get("implementation_status") != "design_only":
        errors.append("scene must remain design_only until engine integration is proven")
    if data.get("entry_requirements") != ["route1_access"] or data.get("exit_target") != "viridian_city":
        errors.append("Route 1 must require the Pallet Town unlock and lead to Viridian City")
    characters = data.get("characters")
    if not isinstance(characters, list) or not characters:
        errors.append("characters must be a non-empty list")
        characters = []
    ids = [x.get("id") for x in characters if isinstance(x, dict)]
    if len(ids) != len(set(ids)) or any(not valid_key(x) for x in ids):
        errors.append("character IDs must be unique lowercase keys")
    dialogue = data.get("dialogue")
    if not isinstance(dialogue, list) or not dialogue:
        errors.append("dialogue must be a non-empty list")
        dialogue = []
    known = {"narrator", *ids}
    dialogue_ids = []
    for line in dialogue:
        if not isinstance(line, dict):
            errors.append("dialogue entries must be objects")
            continue
        dialogue_ids.append(line.get("id"))
        if not valid_key(line.get("id")):
            errors.append("dialogue IDs must be lowercase keys")
        if line.get("speaker") not in known:
            errors.append(f"unknown dialogue speaker: {line.get('speaker')}")
        if not isinstance(line.get("text"), str) or not line["text"].strip():
            errors.append("dialogue text must not be empty")
    if len(dialogue_ids) != len(set(dialogue_ids)):
        errors.append("dialogue IDs must be unique")
    encounter = data.get("encounter_design")
    if not isinstance(encounter, dict) or encounter.get("species_pool_status") != "pending_catalog":
        errors.append("encounter species must remain pending until catalog validation")
    level_range = encounter.get("level_range", {}) if isinstance(encounter, dict) else {}
    if level_range != {"min": 2, "max": 4}:
        errors.append("Route 1 level range must be the declared design range 2-4")
    battle = data.get("trainer_battle")
    if not isinstance(battle, dict) or battle.get("opponent") not in ids:
        errors.append("trainer battle must reference a declared character")
    if not isinstance(battle, dict) or battle.get("party_status") != "pending_catalog":
        errors.append("trainer party must remain pending catalog validation")
    additional = data.get("additional_trainer_battles", [])
    if not isinstance(additional, list):
        errors.append("additional_trainer_battles must be a list")
        additional = []
    all_battles = ([battle] if isinstance(battle, dict) else []) + additional
    trainer_ids = {x.get("id") for x in characters if isinstance(x, dict) and x.get("role") == "trainer"}
    opponents = [x.get("opponent") for x in all_battles if isinstance(x, dict)]
    if len(trainer_ids) < 2:
        errors.append("short Route 1 must contain two trainers in separate sectors")
    if set(opponents) != trainer_ids or len(opponents) != len(set(opponents)):
        errors.append("each route trainer must have exactly one distinct battle record")
    for extra in additional:
        if not isinstance(extra, dict) or extra.get("party_status") != "pending_catalog":
            errors.append("additional trainer parties must remain pending catalog validation")
    requirements = data.get("map_requirements")
    if not isinstance(requirements, dict) or requirements.get("map_key") != "kanto_route_1":
        errors.append("map requirements must target kanto_route_1")
    if not isinstance(requirements, dict) or set(requirements.get("required_connections", [])) != {"pallet_town", "viridian_city"}:
        errors.append("Route 1 must connect Pallet Town and Viridian City")
    return errors


def main():
    try:
        data = json.loads(PATH.read_text(encoding="utf-8"))
    except (OSError, json.JSONDecodeError) as exc:
        print(f"ERROR: cannot read Route 1 scene: {exc}", file=sys.stderr)
        return 1
    errors = validate(data)
    if errors:
        for error in errors:
            print(f"ERROR: {error}", file=sys.stderr)
        return 1
    print("Kanto Route 1 scene content: OK (original Spanish content; design only)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
