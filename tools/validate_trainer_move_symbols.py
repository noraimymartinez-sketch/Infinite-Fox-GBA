#!/usr/bin/env python3
"""Validate trainer move keys against the pinned pokeemerald-expansion symbol snapshot."""
import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
TEAMS = ROOT / "data/trainers/trainer-team-presets.json"
REGISTRY = ROOT / "data/project/upstream-move-symbol-registry.json"

def normalize(value: str) -> str:
    return re.sub(r"^_|_$", "", re.sub(r"[^A-Z0-9]+", "_", value.upper())).lower()

def audit(team_data, registry_data):
    allowed = set(registry_data["move_keys"])
    unknown = set()
    variants = members = slots = 0
    for team in team_data.get("trainer_teams", []):
        for variant in team.get("difficulty_variants", {}).values():
            variants += 1
            for member in variant.get("members", []):
                members += 1
                for move in member.get("moves", []):
                    slots += 1
                    key = normalize(move)
                    if key not in allowed:
                        unknown.add(key)
    return {"archetypes": len(team_data.get("trainer_teams", [])),
            "difficulty_variants": variants, "team_members": members,
            "move_slots": slots, "unknown_move_keys": sorted(unknown)}

def main():
    team_data = json.loads(TEAMS.read_text(encoding="utf-8"))
    registry_data = json.loads(REGISTRY.read_text(encoding="utf-8"))
    result = audit(team_data, registry_data)
    if result["unknown_move_keys"]:
        print("Unknown upstream move symbols:", ", ".join(result["unknown_move_keys"]))
        return 1
    if result["archetypes"] != 96 or result["difficulty_variants"] != 288:
        print("Unexpected trainer catalog size:", result)
        return 1
    print("Trainer move-symbol audit passed:", result)
    print("NOTE: species learnset legality and story availability are not verified.")
    return 0

if __name__ == "__main__":
    sys.exit(main())
