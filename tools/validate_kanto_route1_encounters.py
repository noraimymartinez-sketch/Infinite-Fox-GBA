#!/usr/bin/env python3
"""Validate the design-only Kanto Route 1 encounter table."""
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
PATH = ROOT / "data/regions/kanto-route1-encounters.json"

def validate(data):
    errors = []
    if not isinstance(data, dict):
        return ["root must be an object"]
    if data.get("schema_version") != 1:
        errors.append("schema_version must be 1")
    if data.get("region") != "kanto" or data.get("location_id") != "route_1":
        errors.append("region/location must identify Kanto Route 1")
    if data.get("implementation_status") != "design_only":
        errors.append("implementation_status must remain design_only")
    if data.get("encounter_method") != "grass":
        errors.append("encounter_method must be grass")
    encounters = data.get("encounters")
    if not isinstance(encounters, list) or not encounters:
        errors.append("encounters must be a non-empty list")
        return errors
    species_seen = set()
    total = 0
    for i, item in enumerate(encounters):
        if not isinstance(item, dict):
            errors.append(f"encounters[{i}] must be an object")
            continue
        species = item.get("species")
        if not isinstance(species, str) or not species.isidentifier() or species.upper() != species:
            errors.append(f"encounters[{i}].species must be an uppercase identifier")
        elif species in species_seen:
            errors.append(f"duplicate species: {species}")
        else:
            species_seen.add(species)
        low, high, weight = item.get("min_level"), item.get("max_level"), item.get("weight")
        if type(low) is not int or type(high) is not int or not (1 <= low <= high <= 100):
            errors.append(f"encounters[{i}] has invalid level range")
        if type(weight) is not int or weight <= 0:
            errors.append(f"encounters[{i}].weight must be a positive integer")
        else:
            total += weight
    rules = data.get("design_rules")
    if not isinstance(rules, dict):
        errors.append("design_rules must be an object")
    elif rules.get("weights_total") != total:
        errors.append(f"weights_total must equal encounter weight sum ({total})")
    if total != 100:
        errors.append(f"encounter weights must sum to 100, got {total}")
    return errors

def main():
    try:
        data = json.loads(PATH.read_text(encoding="utf-8"))
    except (OSError, json.JSONDecodeError) as exc:
        print(f"Route 1 encounter data: {exc}", file=sys.stderr)
        return 1
    errors = validate(data)
    if errors:
        print("\n".join(errors), file=sys.stderr)
        return 1
    print("Kanto Route 1 encounters: OK (design only; no engine integration)")
    return 0

if __name__ == "__main__":
    raise SystemExit(main())
