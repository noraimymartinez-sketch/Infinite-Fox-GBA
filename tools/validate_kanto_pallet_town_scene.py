#!/usr/bin/env python3
"""Validate the original Spanish content specification for Kanto's first scene."""
from __future__ import annotations
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
PATH = ROOT / "data/regions/kanto-pallet-town-scene.json"
KEY_CHARS = set("abcdefghijklmnopqrstuvwxyz0123456789_")


def valid_key(value: object) -> bool:
    return isinstance(value, str) and bool(value) and all(c in KEY_CHARS for c in value)


def validate(data):
    errors=[]
    if not isinstance(data,dict):
        return ["scene must be a JSON object"]
    if data.get("schema_version") != 1 or data.get("region") != "kanto" or data.get("locality_id") != "pallet_town":
        errors.append("scene identity or schema version is invalid")
    if data.get("implementation_status") != "design_only":
        errors.append("scene must remain design_only until engine integration is proven")
    characters=data.get("characters")
    if not isinstance(characters,list) or not characters:
        errors.append("characters must be a non-empty list")
        characters=[]
    char_ids=[x.get("id") for x in characters if isinstance(x,dict)]
    if len(char_ids)!=len(set(char_ids)) or any(not valid_key(x) for x in char_ids):
        errors.append("character IDs must be unique lowercase keys")
    dialogue=data.get("dialogue")
    if not isinstance(dialogue,list) or not dialogue:
        errors.append("dialogue must be a non-empty list")
        dialogue=[]
    dialogue_ids=[]
    known_speakers={"narrator",*char_ids}
    for item in dialogue:
        if not isinstance(item,dict):
            errors.append("dialogue entries must be objects")
            continue
        dialogue_ids.append(item.get("id"))
        if not valid_key(item.get("id")):
            errors.append("dialogue IDs must be lowercase keys")
        if item.get("speaker") not in known_speakers:
            errors.append(f"unknown dialogue speaker: {item.get('speaker')}")
        if not isinstance(item.get("text"),str) or not item["text"].strip():
            errors.append("dialogue text must not be empty")
    if len(dialogue_ids)!=len(set(dialogue_ids)):
        errors.append("dialogue IDs must be unique")
    starters=data.get("starter_choices")
    expected={"BULBASAUR","CHARMANDER","SQUIRTLE"}
    if not isinstance(starters,list) or {x.get("species") for x in starters if isinstance(x,dict)} != expected:
        errors.append("starter choices must contain exactly Bulbasaur, Charmander and Squirtle")
    elif any(type(x.get("level")) is not int or x["level"] != 5 for x in starters):
        errors.append("starter levels must all be 5")
    battle=data.get("battle")
    if not isinstance(battle,dict) or battle.get("opponent") not in char_ids:
        errors.append("battle must reference a declared rival character")
    if not isinstance(battle,dict) or battle.get("opponent_party_rule") != "one_level_5_starter_with_type_advantage_over_player_choice":
        errors.append("rival party rule is not the supported first-battle rule")
    requirements=data.get("map_requirements")
    if not isinstance(requirements,dict) or requirements.get("map_key")!="kanto_pallet_town":
        errors.append("map requirements must target kanto_pallet_town")
    return errors


def main():
    try:
        data=json.loads(PATH.read_text(encoding="utf-8"))
    except (OSError,json.JSONDecodeError) as exc:
        print(f"ERROR: cannot read scene: {exc}",file=sys.stderr); return 1
    errors=validate(data)
    if errors:
        for error in errors: print(f"ERROR: {error}",file=sys.stderr)
        return 1
    print("Kanto Pallet Town scene content: OK (original Spanish content; design only)")
    return 0

if __name__=="__main__":
    raise SystemExit(main())
