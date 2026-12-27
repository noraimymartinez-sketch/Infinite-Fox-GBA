#!/usr/bin/env python3
"""Safe, isolated Mega Evolution rules prototype; not linked to the GBA battle engine."""
from __future__ import annotations
import argparse
import json
from pathlib import Path
from typing import Any

ROOT = Path(__file__).resolve().parents[1]
DATA = ROOT / "data/systems/battle_mechanics.json"
STAT_KEYS = ("hp", "attack", "defense", "sp_attack", "sp_defense", "speed")

class MegaEvolutionError(ValueError):
    pass

def load_registry(path: Path = DATA) -> list[dict[str, Any]]:
    data = json.loads(path.read_text(encoding="utf-8"))
    return data["mega_form_registry"]

def find_mega(registry: list[dict[str, Any]], species_key: str, stone: str) -> dict[str, Any] | None:
    for form in registry:
        matches_species = (form.get("species_id") or "").lower() == species_key.lower()
        matches_project = form.get("project_species_id") == species_key
        if form.get("form_kind") == "mega" and (matches_species or matches_project) and form.get("mega_stone") == stone:
            return form
    return None

def apply_stat_delta(base_stats: dict[str, int], form: dict[str, Any]) -> dict[str, int]:
    if set(base_stats) != set(STAT_KEYS):
        raise MegaEvolutionError("Base stats must contain exactly six stats")
    delta = form.get("base_stat_delta")
    if not isinstance(delta, dict) or set(delta) != set(STAT_KEYS):
        raise MegaEvolutionError("Mega form has no complete stat delta")
    if any(type(base_stats[k]) is not int or base_stats[k] < 1 for k in STAT_KEYS):
        raise MegaEvolutionError("Base stats must be positive integers")
    if any(type(delta[k]) is not int or delta[k] < 0 for k in STAT_KEYS):
        raise MegaEvolutionError("Mega stat deltas must be non-negative integers")
    if sum(delta.values()) != form.get("stat_budget", 100):
        raise MegaEvolutionError("Mega stat delta does not match its declared budget")
    return {key: base_stats[key] + delta[key] for key in STAT_KEYS}

def activate_mega(
    registry: list[dict[str, Any]],
    *,
    species_key: str,
    held_item: str,
    base_stats: dict[str, int],
    battle_state: dict[str, Any],
    player_unlocked: bool,
) -> dict[str, Any]:
    if not player_unlocked:
        raise MegaEvolutionError("Mega Evolution has not been unlocked by the player")
    if battle_state.get("major_phenomenon_used"):
        raise MegaEvolutionError("A major battle phenomenon was already used")
    if battle_state.get("mega_evolution_used"):
        raise MegaEvolutionError("Mega Evolution can only be used once per battle")
    form = find_mega(registry, species_key, held_item)
    if form is None:
        raise MegaEvolutionError("No compatible Mega Stone exists for this species")
    if form.get("implementation_status") not in {"design_only", "prototype"}:
        raise MegaEvolutionError("Mega form is not available in this prototype")
    new_stats = apply_stat_delta(base_stats, form)
    battle_state["major_phenomenon_used"] = "mega_evolution"
    battle_state["mega_evolution_used"] = True
    battle_state["active_mega_form"] = form["form_id"]
    return {
        "form_id": form["form_id"],
        "display_name": form.get("display_name", form["form_id"]),
        "types": form.get("types", []),
        "ability_id": form.get("ability_id"),
        "stats": new_stats,
        "status": "prototype_result_not_applied_to_game",
    }

def self_test() -> None:
    registry = load_registry()
    form = next(x for x in registry if x.get("content_pack") == "original_mega_wave_3")
    species = form["species_id"].lower()
    base = dict(zip(STAT_KEYS, (80, 80, 80, 80, 80, 80)))
    state: dict[str, Any] = {}
    result = activate_mega(registry, species_key=species, held_item=form["mega_stone"], base_stats=base, battle_state=state, player_unlocked=True)
    assert result["form_id"] == form["form_id"]
    assert sum(result["stats"].values()) == sum(base.values()) + 100
    try:
        activate_mega(registry, species_key=species, held_item=form["mega_stone"], base_stats=base, battle_state=state, player_unlocked=True)
    except MegaEvolutionError:
        pass
    else:
        raise AssertionError("Second Mega activation must be rejected")
    print("Mega Evolution runtime prototype: OK (eligibility, stone, stat delta and once-per-battle gate)")

def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--self-test", action="store_true")
    args = parser.parse_args()
    if args.self_test:
        self_test()
    else:
        print("This module is an isolated design prototype; use --self-test. It does not modify a ROM.")

if __name__ == "__main__":
    main()
