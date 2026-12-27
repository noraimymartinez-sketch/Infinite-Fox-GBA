#!/usr/bin/env python3
"""Validate the main-story Mewtwo arc and optional legendary postgame quests."""
from __future__ import annotations
import json
from pathlib import Path
ROOT = Path(__file__).resolve().parents[1]
JOURNAL = ROOT / "data/systems/quest-journal.json"
PLAN = ROOT / "data/regions/legendary-expeditions-plan.json"
EXPECTED = {
    "articuno", "zapdos", "moltres", "mew", "lugia", "ho_oh", "raikou",
    "entei", "suicune", "celebi", "regirock", "regice", "registeel",
    "latias", "latios", "jirachi", "deoxys", "groudon", "kyogre", "rayquaza",
    "regigigas", "solgaleo", "lunala", "xerneas", "yveltal", "cresselia"
}
def validate(journal, plan):
    errors = []
    main = {x.get("id"): x for x in journal.get("main_story_objectives", [])}
    quests = {x.get("id"): x for x in journal.get("side_quests", [])}
    mewtwo = main.get("main_kanto_mewtwo_project")
    if not mewtwo or mewtwo.get("story_feature", {}).get("legendary_species") != "MEWTWO":
        errors.append("Mewtwo must be explicitly part of the main story")
    if "main_kanto_mewtwo_project" not in (main.get("main_kanto_league", {}).get("prerequisites") or []):
        errors.append("Kanto League must follow the Mewtwo main-story arc")
    if any("mewtwo" in str(q.get("id", "")).lower() or "mewtwo" in str(q.get("legendary_target", "")).lower() for q in journal.get("side_quests", [])):
        errors.append("Mewtwo must not be placed in a side quest")
    if "main_postgame_legendary_atlas" not in main:
        errors.append("Legendary atlas postgame objective is missing")
    listed = {x.get("id") for x in plan.get("postgame_expeditions", [])}
    if listed != EXPECTED:
        errors.append(f"Legendary expedition roster mismatch: missing={sorted(EXPECTED-listed)}, extra={sorted(listed-EXPECTED)}")
    for key in EXPECTED:
        qid = f"side_legendary_{key}"
        quest = quests.get(qid)
        if not quest:
            errors.append(f"Missing legendary side quest: {qid}")
            continue
        if "main_postgame_legendary_atlas" not in (quest.get("prerequisites") or []):
            errors.append(f"{qid} must unlock after the postgame legendary atlas")
        if not any(r.get("kind") == "pokemon" and r.get("project_species_id") == f"pokemon_{key}" for r in quest.get("rewards", [])):
            errors.append(f"{qid} must reward its specific legendary Pokémon")
        if not quest.get("objectives") or len(quest["objectives"]) < 2:
            errors.append(f"{qid} needs at least two objectives")
        activation=quest.get("activation", {})
        for field in ("unlock_objective","discovery_interaction","accept_event","boss_start_event","reward_event"):
            if not activation.get(field): errors.append(f"{qid} activation.{field} is required")
        if activation.get("unlock_objective")!="main_postgame_legendary_atlas":
            errors.append(f"{qid} must remain locked until the legendary atlas")
        if activation.get("capture_required") is not False:
            errors.append(f"{qid} must not require capture to complete")
    return errors
def main():
    journal = json.loads(JOURNAL.read_text(encoding="utf-8"))
    plan = json.loads(PLAN.read_text(encoding="utf-8"))
    errors = validate(journal, plan)
    if errors:
        raise SystemExit("\n".join("ERROR: " + e for e in errors))
    print("Legendary expeditions: OK (Mewtwo main story; 20 optional postgame targets; design only)")
if __name__ == "__main__":
    main()
