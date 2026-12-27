#!/usr/bin/env python3
"""Validate the project's region catalog."""
from __future__ import annotations
import json
import re
import sys
from pathlib import Path
from typing import Any

ROOT = Path(__file__).resolve().parents[1]
DATA_FILE = ROOT / "data" / "regions" / "regions.json"
KEY = re.compile(r"^[a-z0-9_]+$")
ROLES = {"main", "postgame"}
UNLOCKS = {"start", "postgame"}

def validate_catalog(data: Any) -> list[str]:
    if not isinstance(data, dict):
        return ["Catalog root must be an object"]
    errors: list[str] = []
    if data.get("schema_version") != 1:
        errors.append("'schema_version' must be 1")
    regions = data.get("regions")
    if not isinstance(regions, list):
        return errors + ["'regions' must be a list"]
    keys: set[str] = set()
    orders: set[int] = set()
    main_count = 0
    for i, region in enumerate(regions):
        p = f"regions[{i}]"
        if not isinstance(region, dict):
            errors.append(f"{p} must be an object")
            continue
        required = {"region_key", "name_es", "role", "gameplay_order", "unlock"}
        missing = sorted(required - region.keys())
        if missing:
            errors.append(f"{p} missing: {', '.join(missing)}")
            continue
        key = region["region_key"]
        if not isinstance(key, str) or not KEY.fullmatch(key):
            errors.append(f"{p}.region_key is invalid")
        elif key in keys:
            errors.append(f"{p}.region_key duplicates '{key}'")
        else:
            keys.add(key)
        name = region["name_es"]
        if not isinstance(name, str) or not name.strip():
            errors.append(f"{p}.name_es must be non-empty")
        role = region["role"]
        if not isinstance(role, str) or role not in ROLES:
            errors.append(f"{p}.role is invalid")
        elif role == "main":
            main_count += 1
        order = region["gameplay_order"]
        if isinstance(order, bool) or not isinstance(order, int) or order < 1:
            errors.append(f"{p}.gameplay_order must be a positive integer")
        elif order in orders:
            errors.append(f"{p}.gameplay_order duplicates {order}")
        else:
            orders.add(order)
        unlock = region["unlock"]
        if not isinstance(unlock, str) or unlock not in UNLOCKS:
            errors.append(f"{p}.unlock is invalid")
        if role == "main" and unlock != "start":
            errors.append(f"{p}: main region must unlock at start")
        if role == "postgame" and unlock != "postgame":
            errors.append(f"{p}: postgame region must unlock postgame")
    if regions and main_count != 1:
        errors.append("Catalog must contain exactly one main region")
    return errors

def main() -> None:
    try:
        data = json.loads(DATA_FILE.read_text(encoding="utf-8"))
    except (OSError, json.JSONDecodeError) as exc:
        print(f"ERROR: Cannot read region catalog: {exc}", file=sys.stderr)
        raise SystemExit(1)
    errors = validate_catalog(data)
    if errors:
        for error in errors:
            print(f"ERROR: {error}", file=sys.stderr)
        raise SystemExit(1)
    print(f"Region catalog: OK ({len(data['regions'])} entries)")

if __name__ == "__main__":
    main()
