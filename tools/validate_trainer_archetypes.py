#!/usr/bin/env python3
"""Validate distinctive trainer archetypes and player-gated battle mechanics."""
from __future__ import annotations
import json
import sys
from pathlib import Path
from typing import Any

ROOT = Path(__file__).resolve().parents[1]
FILE = ROOT / "data" / "trainers" / "trainer-archetypes.json"
REGIONS = {"kanto", "johto", "hoenn", "sevii_islands", "sinnoh", "unova", "kalos", "alola"}

def validate(data: Any) -> list[str]:
    errors: list[str] = []
    if not isinstance(data, dict):
        return ["root must be an object"]
    if data.get("schema_version") != 1:
        errors.append("schema_version must be 1")
    if data.get("status") != "design_only_not_engine_integrated":
        errors.append("status must clearly identify design-only data")
    entries = data.get("archetypes")
    if not isinstance(entries, list) or not entries:
        return errors + ["archetypes must be a non-empty list"]
    ids: set[str] = set()
    names: set[str] = set()
    regions: set[str] = set()
    for i, item in enumerate(entries):
        p = f"archetypes[{i}]"
        if not isinstance(item, dict):
            errors.append(f"{p} must be an object")
            continue
        for key in ("id", "region", "name_es", "identity_es", "battle_role", "difficulty_tier", "unlock_gate", "signature_props", "ai_plan_es", "team_rules"):
            if key not in item:
                errors.append(f"{p} missing {key}")
        ident = item.get("id")
        if not isinstance(ident, str) or not ident or ident in ids:
            errors.append(f"{p}.id must be unique and non-empty")
        else:
            ids.add(ident)
        name = item.get("name_es")
        if not isinstance(name, str) or not name.strip() or name in names:
            errors.append(f"{p}.name_es must be unique and non-empty")
        else:
            names.add(name)
        region = item.get("region")
        if region not in REGIONS:
            errors.append(f"{p}.region is invalid")
        else:
            regions.add(region)
        if not isinstance(item.get("signature_props"), list) or not item["signature_props"]:
            errors.append(f"{p}.signature_props must be a non-empty list")
        if not isinstance(item.get("team_rules"), dict) or item.get("team_rules", {}).get("battle_phenomenon") != "only_if_unlocked_by_player_and_compatible":
            errors.append(f"{p} must enforce player-unlocked compatible battle phenomena")
    if not REGIONS.issubset(regions):
        errors.append("trainer archetypes must cover all eight regions")
    if len(entries) < 96:
        errors.append("at least 96 distinct archetypes are required")
    for region in sorted(REGIONS):
        count = sum(1 for item in entries if isinstance(item, dict) and item.get("region") == region)
        if count < 12:
            errors.append(f"{region} must have at least 12 distinct archetypes (found {count})")
    return errors

def main() -> None:
    try:
        data = json.loads(FILE.read_text(encoding="utf-8"))
    except (OSError, json.JSONDecodeError) as exc:
        print(f"ERROR: {exc}", file=sys.stderr)
        raise SystemExit(1)
    errors = validate(data)
    if errors:
        for error in errors:
            print(f"ERROR: {error}", file=sys.stderr)
        raise SystemExit(1)
    print(f"Trainer archetypes: OK ({len(data['archetypes'])} designs across eight regions; not engine-integrated)")

if __name__ == "__main__":
    main()
