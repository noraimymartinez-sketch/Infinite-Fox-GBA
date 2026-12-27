#!/usr/bin/env python3
"""Validate the design-only DexNav contract and route encounter metadata."""
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
DEXNAV = ROOT / "data/systems/dexnav.json"
ROUTE = ROOT / "data/regions/kanto-route1-encounters.json"

def validate(dexnav, route):
    errors = []
    if not isinstance(dexnav, dict) or dexnav.get("schema_version") != 1:
        return ["DexNav schema_version must be 1"]
    if dexnav.get("implementation_status") != "design_only":
        errors.append("DexNav must remain design_only until engine integration")
    index = dexnav.get("route_index", {})
    for key in ("shows_species_by_route", "shows_generation", "shows_forms", "shows_rarity", "shows_seen_and_caught"):
        if index.get(key) is not True:
            errors.append(f"route_index.{key} must be true")
    capture = dexnav.get("direct_capture", {})
    if capture.get("enabled") is not True or capture.get("starts_battle") is not False:
        errors.append("direct capture must be enabled and must not start a battle")
    if capture.get("requires_capture_item") is not True or capture.get("consumes_item_on_attempt") is not True:
        errors.append("direct capture must require and consume a capture item")
    chance = capture.get("success_chance", {})
    minimum, base, maximum = chance.get("minimum_percent"), chance.get("base_percent"), chance.get("maximum_percent")
    if not all(type(x) is int for x in (minimum, base, maximum)) or not (0 <= minimum <= base <= maximum <= 100):
        errors.append("capture chance bounds are invalid")
    elif maximum == 100:
        errors.append("direct capture must not become guaranteed")
    search = dexnav.get("search", {})
    if search.get("search_rank_max") != 10:
        errors.append("search_rank_max must be 10")
    if type(chance.get("per_search_rank_percent")) is not int or chance.get("per_search_rank_percent") < 0:
        errors.append("per_search_rank_percent must be a non-negative integer")
    failed = capture.get("failed_attempt", {})
    if failed.get("base_escape_percent") != 20 or failed.get("chain_breaks_on_escape") is not True:
        errors.append("failed-attempt escape and chain rules are invalid")
    if not isinstance(route, dict) or route.get("implementation_status") != "design_only":
        errors.append("route encounter data must remain design_only")
        return errors
    encounters = route.get("encounters", [])
    generations = {e.get("generation") for e in encounters if isinstance(e, dict)}
    if not set(range(1, 10)).issubset(generations):
        errors.append("Route 1 must represent generations 1 through 9")
    if sum(e.get("weight", 0) for e in encounters if isinstance(e, dict)) != 100:
        errors.append("Route 1 encounter weights must total 100")
    for i, entry in enumerate(encounters):
        if not isinstance(entry, dict):
            errors.append(f"route encounter {i} must be an object")
            continue
        if type(entry.get("generation")) is not int or not 1 <= entry["generation"] <= 9:
            errors.append(f"route encounter {i} has invalid generation")
        if entry.get("rarity") not in ("common", "uncommon", "rare", "very_rare"):
            errors.append(f"route encounter {i} has invalid rarity")
    return errors

def main():
    try:
        dexnav = json.loads(DEXNAV.read_text(encoding="utf-8"))
        route = json.loads(ROUTE.read_text(encoding="utf-8"))
    except (OSError, json.JSONDecodeError) as exc:
        print(f"DexNav data: {exc}", file=sys.stderr)
        return 1
    errors = validate(dexnav, route)
    if errors:
        print("\\n".join(errors), file=sys.stderr)
        return 1
    print("DexNav contract and mixed-generation route data: OK (design only)")
    return 0

if __name__ == "__main__":
    raise SystemExit(main())
