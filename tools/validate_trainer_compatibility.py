#!/usr/bin/env python3
"""Audit trainer ability/item compatibility against the project's species registry."""
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
TEAMS = ROOT / "data/trainers/trainer-team-presets.json"
SPECIES = ROOT / "data/pokedex/species.json"
STONE_SPECIES = {
    "metagrossite": "metagross",
    "gardevoirite": "gardevoir",
    "charizardite_x": "charizard",
    "charizardite_y": "charizard",
    "scizorite": "scizor",
}

def audit():
    teams = json.loads(TEAMS.read_text(encoding="utf-8"))
    registry = json.loads(SPECIES.read_text(encoding="utf-8"))
    species = {entry["species_key"]: entry for entry in registry["species"]}
    errors = []
    checked_abilities = 0
    pending_upstream = 0
    members = 0
    for archetype in teams["trainer_teams"]:
        for difficulty, variant in archetype["difficulty_variants"].items():
            for member in variant["members"]:
                members += 1
                key = member["species_key"]
                ability = member.get("native_ability_candidate")
                entry = species.get(key)
                if entry is None:
                    pending_upstream += 1
                elif ability:
                    checked_abilities += 1
                    if ability not in entry.get("abilities", []):
                        errors.append(f"{archetype['archetype_id']}/{difficulty}: {key} cannot use listed ability {ability}")
                item = member.get("held_item")
                if item in STONE_SPECIES and STONE_SPECIES[item] != key:
                    errors.append(f"{archetype['archetype_id']}/{difficulty}: {key} cannot hold {item}")
                if item == "black_sludge" and entry and "poison" not in entry.get("types", []):
                    errors.append(f"{archetype['archetype_id']}/{difficulty}: non-Poison {key} holds Black Sludge")
    return members, checked_abilities, pending_upstream, errors

def main():
    members, checked, pending, errors = audit()
    print(f"Trainer compatibility audit: {members} members; {checked} project-registry ability assignments checked; {pending} upstream species/form assignments pending.")
    if errors:
        print("\\n".join(errors))
        raise SystemExit(1)
    print("No known project-registry ability or held-item incompatibilities.")

if __name__ == "__main__":
    main()
