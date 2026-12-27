#!/usr/bin/env python3
"""Validate the move catalog without third-party dependencies."""
import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
CATALOG = ROOT / "data" / "moves" / "moves.json"
TYPES = {"normal", "fire", "water", "electric", "grass", "ice", "fighting", "poison", "ground", "flying", "psychic", "bug", "rock", "ghost", "dragon", "dark", "steel", "fairy"}
CATEGORIES = {"physical", "special", "status"}
TARGETS = {"single_opponent", "all_opponents", "all_adjacent", "self", "ally", "all_adjacent_except_user", "field"}
KEY = re.compile(r"^[a-z0-9_]+$")
REQUIRED = {"move_id", "name_es", "type", "category", "power", "accuracy", "pp", "priority", "target", "effect_key"}


def validate(data):
    errors = []
    if not isinstance(data, dict) or set(data) != {"schema_version", "moves"}:
        return ["root must contain only schema_version and moves"]
    if data["schema_version"] != 1:
        errors.append("schema_version must be 1")
    if not isinstance(data["moves"], list):
        return errors + ["moves must be an array"]
    seen = set()
    for index, move in enumerate(data["moves"]):
        prefix = f"moves[{index}]"
        if not isinstance(move, dict):
            errors.append(f"{prefix} must be an object")
            continue
        missing = REQUIRED - move.keys()
        extra = move.keys() - REQUIRED
        if missing:
            errors.append(f"{prefix} missing fields: {', '.join(sorted(missing))}")
        if extra:
            errors.append(f"{prefix} has unknown fields: {', '.join(sorted(extra))}")
        if missing:
            continue
        for field in ("move_id", "effect_key"):
            if not isinstance(move[field], str) or not KEY.fullmatch(move[field]):
                errors.append(f"{prefix}.{field} must use lowercase letters, digits and underscores")
        if isinstance(move["move_id"], str):
            if move["move_id"] in seen:
                errors.append(f"{prefix}.move_id is duplicated: {move['move_id']}")
            seen.add(move["move_id"])
        if not isinstance(move["name_es"], str) or not move["name_es"].strip():
            errors.append(f"{prefix}.name_es must be a non-empty string")
        if move["type"] not in TYPES:
            errors.append(f"{prefix}.type is invalid")
        if move["category"] not in CATEGORIES:
            errors.append(f"{prefix}.category is invalid")
        power = move["power"]
        if type(power) is not int or not 0 <= power <= 250:
            errors.append(f"{prefix}.power must be an integer from 0 to 250")
        accuracy = move["accuracy"]
        if accuracy is not None and (type(accuracy) is not int or not 0 <= accuracy <= 100):
            errors.append(f"{prefix}.accuracy must be null or an integer from 0 to 100")
        if type(move["pp"]) is not int or not 1 <= move["pp"] <= 64:
            errors.append(f"{prefix}.pp must be an integer from 1 to 64")
        if type(move["priority"]) is not int or not -7 <= move["priority"] <= 7:
            errors.append(f"{prefix}.priority must be an integer from -7 to 7")
        if move["target"] not in TARGETS:
            errors.append(f"{prefix}.target is invalid")
    return errors


def main():
    try:
        data = json.loads(CATALOG.read_text(encoding="utf-8"))
    except (OSError, json.JSONDecodeError) as exc:
        print(f"Cannot read {CATALOG}: {exc}", file=sys.stderr)
        return 1
    errors = validate(data)
    if errors:
        print("\n".join(errors), file=sys.stderr)
        return 1
    print(f"Move catalog valid: {len(data['moves'])} move(s)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
