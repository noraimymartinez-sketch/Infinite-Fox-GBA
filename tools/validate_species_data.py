#!/usr/bin/env python3
"""Validate the project-owned species catalog without third-party packages."""
from __future__ import annotations

import json
import re
import sys
from pathlib import Path
from typing import Any

ROOT = Path(__file__).resolve().parents[1]
DATA_FILE = ROOT / "data" / "pokedex" / "species.json"
TYPES = {
    "normal", "fire", "water", "electric", "grass", "ice", "fighting",
    "poison", "ground", "flying", "psychic", "bug", "rock", "ghost",
    "dragon", "dark", "steel", "fairy",
}
STATS = {"hp", "attack", "defense", "sp_attack", "sp_defense", "speed"}
IDENTIFIER = re.compile(r"^[a-z0-9_]+$")


def validate_catalog(data: Any) -> list[str]:
    errors: list[str] = []
    if not isinstance(data, dict):
        return ["Catalog root must be a JSON object"]
    if data.get("schema_version") != 1:
        errors.append("'schema_version' must be 1")
    entries = data.get("species")
    if not isinstance(entries, list):
        return errors + ["'species' must be a list"]

    seen_keys: set[str] = set()
    seen_ids: set[int] = set()
    for index, entry in enumerate(entries):
        prefix = f"species[{index}]"
        if not isinstance(entry, dict):
            errors.append(f"{prefix} must be an object")
            continue
        required = {"dex_id", "species_key", "name_es", "description_es", "types", "base_stats", "abilities"}
        missing = sorted(required - entry.keys())
        if missing:
            errors.append(f"{prefix} missing: {', '.join(missing)}")
            continue

        dex_id = entry["dex_id"]
        if type(dex_id) is not int or dex_id < 1:
            errors.append(f"{prefix}.dex_id must be a positive integer")
        elif dex_id in seen_ids:
            errors.append(f"{prefix}.dex_id duplicates {dex_id}")
        else:
            seen_ids.add(dex_id)

        key = entry["species_key"]
        if not isinstance(key, str) or not IDENTIFIER.fullmatch(key):
            errors.append(f"{prefix}.species_key must match [a-z0-9_]+")
        elif key in seen_keys:
            errors.append(f"{prefix}.species_key duplicates '{key}'")
        else:
            seen_keys.add(key)

        if not isinstance(entry["name_es"], str) or not entry["name_es"].strip():
            errors.append(f"{prefix}.name_es must be a non-empty string")

        description = entry["description_es"]
        if not isinstance(description, str) or len(description.strip()) < 20:
            errors.append(f"{prefix}.description_es must contain at least 20 characters")

        types = entry["types"]
        if (not isinstance(types, list) or not 1 <= len(types) <= 2
                or any(not isinstance(t, str) or t not in TYPES for t in types)
                or len(set(types)) != len(types)):
            errors.append(f"{prefix}.types must contain one or two distinct valid types")

        stats = entry["base_stats"]
        if not isinstance(stats, dict) or set(stats) != STATS:
            errors.append(f"{prefix}.base_stats must contain exactly: {', '.join(sorted(STATS))}")
        else:
            for stat, value in stats.items():
                if type(value) is not int or not 1 <= value <= 255:
                    errors.append(f"{prefix}.base_stats.{stat} must be an integer from 1 to 255")

        abilities = entry["abilities"]
        if (not isinstance(abilities, list) or not abilities
                or any(not isinstance(a, str) or not IDENTIFIER.fullmatch(a) for a in abilities)):
            errors.append(f"{prefix}.abilities must be a non-empty list of identifiers")

        if "generation" in entry and (
            type(entry["generation"]) is not int or not 1 <= entry["generation"] <= 99
        ):
            errors.append(f"{prefix}.generation must be an integer from 1 to 99")
        if "is_regional_form" in entry and type(entry["is_regional_form"]) is not bool:
            errors.append(f"{prefix}.is_regional_form must be boolean")
        if "form_key" in entry and (
            not isinstance(entry["form_key"], str)
            or not IDENTIFIER.fullmatch(entry["form_key"])
        ):
            errors.append(f"{prefix}.form_key must match [a-z0-9_]+")

    return errors


def main() -> None:
    try:
        catalog = json.loads(DATA_FILE.read_text(encoding="utf-8"))
    except FileNotFoundError:
        print("ERROR: Missing data/pokedex/species.json", file=sys.stderr)
        raise SystemExit(1)
    except json.JSONDecodeError as exc:
        print(f"ERROR: Invalid JSON at line {exc.lineno}, column {exc.colno}: {exc.msg}", file=sys.stderr)
        raise SystemExit(1)

    errors = validate_catalog(catalog)
    if errors:
        for error in errors:
            print(f"ERROR: {error}", file=sys.stderr)
        raise SystemExit(1)
    print(f"Species catalog: OK ({len(catalog['species'])} entries)")


if __name__ == "__main__":
    main()
