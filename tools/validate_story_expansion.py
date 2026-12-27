#!/usr/bin/env python3
"""Cross-check the ten expansion story arcs against all gameplay data catalogs.

This validates data consistency only; it does not imply engine integration.
"""
from __future__ import annotations
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]

def load(path: str):
    return json.loads((ROOT / path).read_text(encoding="utf-8"))

def validate(arcs, journal, relics, species, forms, abilities, moves):
    errors = []
    species_keys = {x.get("species_key") for x in species.get("species", [])}
    form_map = {x.get("form_key"): x for x in forms.get("forms", [])}
    ability_ids = {x.get("ability_id") for x in abilities.get("abilities", [])}
    move_ids = {x.get("move_id") for x in moves.get("moves", [])}
    journal_map = {x.get("id"): x for x in journal.get("side_quests", [])}
    relic_map = {x.get("quest_id"): x for x in relics.get("relics", [])}
    story_quests = arcs.get("quests", [])
    if len(story_quests) != 10:
        errors.append(f"Expected 10 expansion story arcs, found {len(story_quests)}")
    seen = set()
    for story in story_quests:
        qid = story.get("quest_id")
        if qid in seen:
            errors.append(f"Duplicate story quest {qid}")
        seen.add(qid)
        sid = story.get("species_id")
        fid = story.get("awakening_form_id")
        rid = story.get("relic_id")
        if sid not in species_keys:
            errors.append(f"{qid}: unknown species {sid}")
        form = form_map.get(fid)
        if not form:
            errors.append(f"{qid}: unknown form {fid}")
        else:
            if form.get("species_key") != sid:
                errors.append(f"{qid}: form {fid} belongs to {form.get('species_key')}, not {sid}")
            if form.get("awakening_item_id") != rid:
                errors.append(f"{qid}: form {fid} uses a different relic than {rid}")
            if form.get("ability_id") not in ability_ids:
                errors.append(f"{qid}: unknown ability {form.get('ability_id')}")
            if form.get("signature_move_id") not in move_ids:
                errors.append(f"{qid}: unknown signature move {form.get('signature_move_id')}")
        quest = journal_map.get(qid)
        if not quest:
            errors.append(f"{qid}: missing from quest journal")
        else:
            reward = next((r for r in quest.get("rewards", []) if r.get("kind") == "pokemon"), None)
            if not reward:
                errors.append(f"{qid}: missing Pokémon reward")
            else:
                if reward.get("project_species_id") != sid:
                    errors.append(f"{qid}: journal reward species does not match story catalog")
                if reward.get("awakening_form_id") != fid:
                    errors.append(f"{qid}: journal reward form does not match story catalog")
                if reward.get("held_item_id") != rid:
                    errors.append(f"{qid}: journal reward relic does not match story catalog")
        relic = relic_map.get(qid)
        if not relic:
            errors.append(f"{qid}: missing special-story relic")
        elif relic.get("item_id") != rid or relic.get("awakening_form_id") != fid:
            errors.append(f"{qid}: special-story relic catalog mismatch")
    return errors

def main():
    errors = validate(
        load("data/systems/legendary-story-arcs-expansion.json"),
        load("data/systems/quest-journal.json"),
        load("data/systems/special-story-relics.json"),
        load("data/pokedex/species.json"),
        load("data/forms/forms.json"),
        load("data/abilities/abilities.json"),
        load("data/moves/moves.json"),
    )
    if errors:
        raise SystemExit("\n".join("ERROR: " + e for e in errors))
    print("Expansion story cross-catalog references: OK (10 story arcs)")

if __name__ == "__main__":
    main()
