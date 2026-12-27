#!/usr/bin/env python3
"""Validate the ability catalog without third-party dependencies."""
import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
CATALOG = ROOT / "data" / "abilities" / "abilities.json"
KEY = re.compile(r"^[a-z0-9_]+$")
REQUIRED = {"ability_id", "name_es", "description_es", "effect_key"}
ALLOWED = REQUIRED | {"generation"}


def validate(data):
    errors = []
    if not isinstance(data, dict) or set(data) != {"schema_version", "abilities"}:
        return ["root must contain only schema_version and abilities"]
    if data["schema_version"] != 1:
        errors.append("schema_version must be 1")
    if not isinstance(data["abilities"], list):
        return errors + ["abilities must be an array"]
    seen = set()
    for index, ability in enumerate(data["abilities"]):
        prefix = f"abilities[{index}]"
        if not isinstance(ability, dict):
            errors.append(f"{prefix} must be an object")
            continue
        missing = REQUIRED - ability.keys()
        extra = ability.keys() - ALLOWED
        if missing:
            errors.append(f"{prefix} missing fields: {', '.join(sorted(missing))}")
        if extra:
            errors.append(f"{prefix} has unknown fields: {', '.join(sorted(extra))}")
        if missing:
            continue
        for field in ("ability_id", "effect_key"):
            if not isinstance(ability[field], str) or not KEY.fullmatch(ability[field]):
                errors.append(f"{prefix}.{field} must use lowercase letters, digits and underscores")
        if isinstance(ability["ability_id"], str):
            if ability["ability_id"] in seen:
                errors.append(f"{prefix}.ability_id is duplicated: {ability['ability_id']}")
            seen.add(ability["ability_id"])
        for field in ("name_es", "description_es"):
            if not isinstance(ability[field], str) or not ability[field].strip():
                errors.append(f"{prefix}.{field} must be a non-empty string")
        if "generation" in ability:
            generation = ability["generation"]
            if type(generation) is not int or not 1 <= generation <= 9:
                errors.append(f"{prefix}.generation must be an integer from 1 to 9")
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
    print(f"Ability catalog valid: {len(data['abilities'])} ability/abilities")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
