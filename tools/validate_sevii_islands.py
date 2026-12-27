#!/usr/bin/env python3
"""Validate the Sevii Islands regional content plan."""
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
FILE = ROOT / "data" / "regions" / "sevii-islands-plan.json"
QUEST_FILE = ROOT / "data" / "systems" / "quest-journal.json"

def validate(data):
    errors = []
    if data.get("schema_version") != 1 or data.get("region_id") != "sevii_islands" or data.get("implementation_status") != "design_only":
        errors.append("Invalid Sevii region identity or status")
    islands = data.get("islands", [])
    island_ids = [item.get("id") for item in islands if isinstance(item, dict)]
    if len(islands) != 7 or len(island_ids) != 7 or len(set(island_ids)) != 7:
        errors.append("Exactly seven unique major islands are required")
    if not all(item.get("name_es") and item.get("areas") and item.get("habitats") and item.get("unlock") for item in islands if isinstance(item, dict)):
        errors.append("Every island needs name, areas, habitats and unlock")
    arcs = data.get("campaign_arcs", [])
    if len(arcs) < 2:
        errors.append("Exploration and Rocket-remnant arcs are required")
    if len(data.get("additional_locations", [])) < 4:
        errors.append("At least four additional island locations are required")
    try:
        journal = json.loads(QUEST_FILE.read_text(encoding="utf-8"))
        quest_ids = {item.get("id") for item in journal.get("side_quests", [])}
        sevii_ids = {item.get("id") for item in journal.get("side_quests", []) if item.get("region") == "sevii_islands"}
        assigned = {qid for arc in arcs for qid in arc.get("quest_ids", [])}
        if not assigned.issubset(quest_ids):
            errors.append("Region plan references missing quest IDs")
        if assigned != sevii_ids:
            errors.append("Every Sevii quest must be assigned to exactly one campaign arc")
        if data.get("total_side_quests") != len(sevii_ids):
            errors.append("total_side_quests does not match the journal")
        if sum(arc.get("quest_count", 0) for arc in arcs) != len(assigned):
            errors.append("Campaign arc quest counts do not match their quest IDs")
    except (OSError, json.JSONDecodeError) as exc:
        errors.append("Unable to validate quest references: " + str(exc))
    return errors

def main():
    try:
        data = json.loads(FILE.read_text(encoding="utf-8"))
    except (OSError, json.JSONDecodeError) as exc:
        print(f"ERROR: {exc}", file=sys.stderr)
        raise SystemExit(1)
    errors = validate(data)
    if errors:
        print("\\n".join("ERROR: " + item for item in errors), file=sys.stderr)
        raise SystemExit(1)
    print(f"Sevii Islands plan: OK ({data['total_side_quests']} quests; design only)")

if __name__ == "__main__":
    main()
