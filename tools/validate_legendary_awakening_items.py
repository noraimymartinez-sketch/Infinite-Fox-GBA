#!/usr/bin/env python3
"""Validate unique legendary awakening items, boss forms and held-item rewards."""
from __future__ import annotations
import json
from pathlib import Path
ROOT = Path(__file__).resolve().parents[1]
JOURNAL = ROOT / "data/systems/quest-journal.json"
CATALOG = ROOT / "data/systems/legendary-awakening-items.json"
# These already have Mega Evolution or Primal Reversion and must not receive a duplicate awakening item.
EXCLUDED = {"latias", "latios", "groudon", "kyogre", "rayquaza"}
EXPECTED = {
    "articuno", "zapdos", "moltres", "mew", "lugia", "ho_oh", "raikou",
    "entei", "suicune", "regirock", "regice", "registeel", "jirachi",
    "deoxys", "celebi"
}
def validate(journal, catalog):
    errors = []
    quests = {q.get("id"): q for q in journal.get("side_quests", [])}
    entries = catalog.get("items", [])
    species = {x.get("species", "").lower() for x in entries}
    if species != EXPECTED:
        errors.append(f"Awakening species mismatch: missing={sorted(EXPECTED-species)}, extra={sorted(species-EXPECTED)}")
    if species & EXCLUDED:
        errors.append("A species with an existing Mega/Primal form was assigned a duplicate awakening")
    item_ids = [x.get("item_id") for x in entries]
    if len(item_ids) != len(set(item_ids)):
        errors.append("Awakening item IDs must be unique")
    for entry in entries:
        qid = entry.get("quest_id")
        quest = quests.get(qid)
        if not quest:
            errors.append(f"Missing associated quest {qid}")
            continue
        item_id = entry.get("item_id")
        form_id = entry.get("awakening_form_id")
        reward = next((r for r in quest.get("rewards", []) if r.get("kind") == "pokemon"), None)
        if not reward or reward.get("held_item_id") != item_id:
            errors.append(f"{qid} must reward its legendary holding {item_id}")
        if not reward or reward.get("awakening_form_id") != form_id:
            errors.append(f"{qid} reward must reference {form_id}")
        if quest.get("boss_power_up", {}).get("awakening_item_id") != item_id:
            errors.append(f"{qid} boss encounter must activate {item_id}")
        if not any(r.get("item_id") == item_id for r in quest.get("rewards", [])):
            errors.append(f"{qid} must list {item_id} as a unique item reward")
    additional_targets = {"regigigas", "solgaleo", "lunala", "xerneas", "yveltal", "cresselia", "dracosmico", "uxie", "mesprit", "azelf", "arceus", "marshadow", "dragonite", "tyranitar", "gardevoir", "pikachu_legendary", "eevee"}
    for q in journal.get("side_quests", []):
        if q.get("id", "").startswith("side_legendary_") and q.get("legendary_target") not in EXPECTED | EXCLUDED | additional_targets:
            errors.append(f"Unexpected legendary side quest target: {q.get('id')}")
    return errors
def main():
    journal = json.loads(JOURNAL.read_text(encoding="utf-8"))
    catalog = json.loads(CATALOG.read_text(encoding="utf-8"))
    errors = validate(journal, catalog)
    if errors:
        raise SystemExit("\n".join("ERROR: " + e for e in errors))
    print("Legendary awakening items: OK (15 unique awakenings; 5 Mega/Primal exclusions)")
if __name__ == "__main__":
    main()
